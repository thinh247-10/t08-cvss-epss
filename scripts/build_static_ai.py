"""Build the offline browser demo from the verified team release."""
import base64
import itertools
import json
from pathlib import Path

import numpy as np
import yaml

from src.demo.data_loader import DATASET, METRICS, ROOT, TFIDF, file_info, load_release
from src.environmental.cvss_base import calculate_base_score
from src.model import baseline


def pack(values):
    return base64.b64encode(np.asarray(values, dtype="<f8").tobytes()).decode("ascii")


def main():
    config = yaml.safe_load((ROOT / "config/demo.yaml").read_text(encoding="utf-8"))
    release = load_release(*(ROOT / config[k] for k in ("phase1", "phase2", "phase3")))
    path = release.phase2 / "baseline/models/baseline.joblib"
    if not release.model_record or file_info(path) != release.model_record:
        raise ValueError("Missing verified baseline model")
    model = baseline.load_artifact(path)
    if model["dataset_version"] != DATASET or model["model_versions"]["tfidf"] != TFIDF:
        raise ValueError("Model version mismatch")
    vectorizer = model["vectorizer"]
    supported = dict(analyzer="word", binary=False, lowercase=True, norm="l2",
                     strip_accents=None, sublinear_tf=False, use_idf=True, stop_words=None,
                     tokenizer=None, preprocessor=None, ngram_range=(1, 2),
                     token_pattern=r"(?u)\b\w\w+\b")
    if any(vectorizer.get_params()[k] != v for k, v in supported.items()):
        raise ValueError("This browser tokenizer does not support the model configuration")
    heads = {}
    for metric in METRICS:
        clf = model["classifiers"][metric]
        head = {"classes": clf.classes_.tolist()}
        if len(head["classes"]) > 1:
            head.update(weights=pack(clf.coef_), intercepts=clf.intercept_.tolist())
        heads[metric] = head

    scores = {}
    for labels in itertools.product(*(model["label_order"][k] for k in METRICS)):
        vector = "CVSS:3.1/" + "/".join(f"{k}:{v}" for k, v in zip(METRICS, labels))
        scores["".join(labels)] = calculate_base_score(vector)
    saved = release.predictions.query("split == 'validation' and model_version == @TFIDF")
    rows = release.cves.query("split == 'validation'").sort_values("cve_id")
    rows = rows.merge(saved[["cve_id", "predicted_vector", "predicted_base_score"]],
                      on="cve_id", how="left", validate="one_to_one")
    cols = ["cve_id", "description", "cvss_vector", "cvss_base_score",
            "predicted_vector", "predicted_base_score"]
    if rows.empty or rows[cols].isna().any().any():
        raise ValueError("Incomplete validation examples or reference predictions")
    payload = dict(version=TFIDF, dataset=DATASET, metrics=list(METRICS), heads=heads,
                   words=vectorizer.get_feature_names_out().tolist(), idf=pack(vectorizer.idf_),
                   masks=[r.pattern for r in (baseline._VECTOR, baseline._LEGACY_VECTOR,
                                               baseline._BARE_VECTOR, baseline._SCORE)],
                   scores=scores, samples=rows[cols].to_dict("records"))
    holdout_metrics = ROOT / "data/processed/holdout_2025/metrics_tfidf.json"
    holdout_meta = ROOT / "data/processed/holdout_2025/metadata_tfidf.json"
    if not holdout_metrics.is_file() or not holdout_meta.is_file():
        raise FileNotFoundError("Run src.model.evaluate_2025_holdout for the TF-IDF holdout before building the demo")
    holdout_report = json.loads(holdout_metrics.read_text(encoding="utf-8"))
    holdout_info = json.loads(holdout_meta.read_text(encoding="utf-8"))
    test = holdout_report["scopes"]["all_ml"]["test"]
    holdout_payload = dict(eligible_rows=holdout_info["eligible_rows"],
                           macro_f1=test["mean_macro_f1"],
                           exact_vector_accuracy=test["exact_vector_accuracy"],
                           base_score_mae=test["base_score_mae"],
                           training_release=holdout_info["training_release"])
    assets = ROOT / "src/demo/static_ai"
    html = (assets / "page.html").read_text(encoding="utf-8")
    data = json.dumps(payload, ensure_ascii=True, separators=(",", ":"), allow_nan=False)
    html = html.replace("/*ENGINE*/", (assets / "engine.js").read_text(encoding="utf-8"))
    html = html.replace("<!--PAYLOAD-->", data.replace("<", r"\u003c"))
    html = html.replace("<!--HOLDOUT-->", json.dumps(holdout_payload, ensure_ascii=True, separators=(",", ":")))
    target_dir = ROOT / "data/processed/p4_demo_n1/"
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "index.html"
    if not (target_dir / "demo.html").is_file():
        raise FileNotFoundError("Build the Phase 4 demo.html fallback first")
    temporary = target.with_suffix(".tmp")
    temporary.write_text(html, encoding="utf-8")
    temporary.replace(target)
    print(f"{target} ({len(rows)} examples)")


if __name__ == "__main__":
    main()
