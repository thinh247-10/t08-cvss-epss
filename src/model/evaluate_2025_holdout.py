"""Evaluate the frozen Phase 2 baseline on the 2025 out-of-time NVD holdout.

This command never fits a model and never changes the locked 2023--2024 release.
It extracts the trusted handoff artifact, predicts the eligible 2025 rows, and
writes a prediction table plus the shared evaluation report for the demo/report.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import zipfile
from io import BytesIO

import pandas as pd

from src.model.baseline import _validate_artifact
from src.model.data_validation import TARGET_METRICS
from src.model.evaluate import evaluate_predictions
from src.model.predict import predict_frame


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _eligible(frame: pd.DataFrame) -> pd.DataFrame:
    mask = frame["vuln_status"].ne("Rejected")
    mask &= frame["description"].map(lambda value: isinstance(value, str) and bool(value.strip()))
    mask &= frame["cvss_version"].eq("3.1")
    mask &= frame["cvss_vector"].map(lambda value: isinstance(value, str) and value.startswith("CVSS:3.1/"))
    mask &= frame["cvss_base_score"].notna()
    for metric in TARGET_METRICS:
        mask &= frame[metric].notna()
    result = frame.loc[mask].copy().reset_index(drop=True)
    # A holdout has no train/validation split; every row is an out-of-time test.
    result["split"] = "test"
    result["in_scope"] = False
    return result


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nvd", type=Path, required=True)
    parser.add_argument("--handoff", type=Path, default=Path("data/processed/phase2_handoff_20261017"))
    parser.add_argument("--output-dir", type=Path, default=Path("data/processed/holdout_2025"))
    parser.add_argument("--model-kind", choices=("dummy", "tfidf"), default="tfidf")
    args = parser.parse_args(argv)

    nvd = args.nvd.resolve()
    output = args.output_dir
    output.mkdir(parents=True, exist_ok=True)
    source = pd.read_parquet(nvd)
    truth = _eligible(source)
    if truth.empty:
        raise SystemExit("No eligible 2025 rows found")
    dataset_version = str(source["dataset_version"].dropna().iloc[0])

    archive = args.handoff / "baseline.zip"
    if not archive.exists():
        raise SystemExit(f"Missing trusted handoff artifact: {archive}")
    # Load directly from the archive. This avoids extracting a joblib into a
    # machine-specific temp directory (which may be locked down on Windows).
    with zipfile.ZipFile(archive) as bundle:
        member = next(name for name in bundle.namelist() if name.endswith("models/baseline.joblib"))
        import joblib
        artifact = joblib.load(BytesIO(bundle.read(member)))
        _validate_artifact(artifact)
        inference = truth[["cve_id", "description", "split"]].copy()
        inference["dataset_version"] = artifact["dataset_version"]
        predictions = predict_frame(artifact, inference,
                                    model_kind=args.model_kind, prediction_usage="evaluation")

    model_version = artifact["model_versions"][args.model_kind]
    predictions["dataset_version"] = dataset_version
    predictions_path = output / f"predictions_{args.model_kind}.csv"
    predictions.to_csv(predictions_path, index=False)
    report = evaluate_predictions(truth[["cve_id", "split", "dataset_version", "in_scope",
                                         "cvss_vector", *TARGET_METRICS]],
                                  predictions, model_version=model_version,
                                  dataset_version=dataset_version)
    metrics_path = output / f"metrics_{args.model_kind}.json"
    metrics_path.write_text(json.dumps(report, ensure_ascii=False, indent=2, allow_nan=False) + "\n",
                            encoding="utf-8")
    summary = {
        "schema_version": "1.0",
        "purpose": "out_of_time_holdout",
        "source_nvd": str(nvd),
        "source_nvd_sha256": _sha256(nvd),
        "source_dataset_version": dataset_version,
        "source_rows": int(len(source)),
        "eligible_rows": int(len(truth)),
        "rejected_or_incomplete_rows": int(len(source) - len(truth)),
        "model_kind": args.model_kind,
        "model_version": model_version,
        "training_release": artifact["dataset_version"],
        "predictions": str(predictions_path),
        "metrics": str(metrics_path),
        "note": "2025 is held out for testing only; no retraining, EPSS or KEV enrichment is applied.",
    }
    (output / f"metadata_{args.model_kind}.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    test = report["scopes"]["all_ml"]["test"]
    print(f"2025 holdout: {len(truth)} eligible / {len(source)} NVD rows")
    print(f"Model: {model_version} (trained on {artifact['dataset_version']})")
    print(f"Macro-F1: {test['macro_f1'] if 'macro_f1' in test else report['scopes']['all_ml']['test']['mean_macro_f1']}")
    print(f"Exact vector: {test['exact_vector_accuracy']}")
    print(f"Base-score MAE: {test['base_score_mae']}")
    print(f"Predictions: {predictions_path}")
    print(f"Metrics: {metrics_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
