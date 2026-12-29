# Đánh giá holdout 2025 — mô hình dự đoán vector CVSS

## Mục đích

Đây là phép thử ngoài thời gian (out-of-time): mô hình TF-IDF + Logistic Regression được huấn luyện từ release Phase 1/2 khóa ở giai đoạn 2023–2024, sau đó chạy nguyên trạng trên các CVE công bố trong năm 2025. Không huấn luyện lại, không chọn ngưỡng mới và không trộn các bản ghi 2025 vào ranking chính.

## Dữ liệu và lọc

- Nguồn: NVD API, cửa sổ công bố `2025-01-01` đến `2025-12-31`.
- Tổng bản ghi NVD tải được: **49.972 CVE**.
- Bản ghi đủ mô tả tiếng Anh, CVSS 3.1 và đủ tám nhãn AV/AC/PR/UI/S/C/I/A: **44.521 CVE**.
- Loại khỏi holdout: **5.451** bản ghi bị Rejected hoặc thiếu mô tả/vector/nhãn cần thiết.
- Bản holdout: `data/processed/nvd_20261214T045912_134509Z/nvd_cves.parquet`.
- SHA-256 bảng NVD: `8d44af09071b42c1f41c545f1c0f3a173c07bb3675efcee863ad86add2570295`.

## Kết quả trên toàn bộ 44.521 CVE

| Mô hình | Macro-F1 tám thành phần | Đúng đủ vector 8/8 | MAE điểm CVSS Base |
|---|---:|---:|---:|
| Dummy (mốc đối chứng) | 0.296 | 11,0% | 2,922 |
| TF-IDF + Logistic Regression | **0.725** | **31,8%** | **1,273** |

TF-IDF tốt hơn rõ rệt mốc Dummy, nhưng kết quả 8/8 chưa đủ cao để thay thế chuyên gia. Vì vậy demo phải trình bày đây là dự đoán hỗ trợ sàng lọc, không phải điểm CVSS chính thức. Điểm Base được tính lại bằng scorer CVSS 3.1 dùng chung trong repository, không lấy điểm do mô hình tự “đoán” trực tiếp.

## Ý nghĩa đối với đồ án

1. Mô hình có khả năng tổng quát hóa sang năm 2025, nhưng chất lượng giảm so với test trong release 2023–2024; đây là bằng chứng thực tế về khoảng cách thời gian và thay đổi từ vựng/kỹ thuật.
2. Mô hình phù hợp để đưa ra vector ứng viên, phát hiện các thành phần cần người phân tích kiểm tra và minh họa quy trình tái lập.
3. Khi ra quyết định vá, phải giữ CVSS quan sát từ NVD làm nguồn chính; dự đoán AI không được ghi đè CVSS, EPSS hay KEV.
4. Holdout này chỉ có NVD. Chưa ghép EPSS/KEV năm 2025 nên không dùng các số liệu này để kết luận về thứ tự ưu tiên vá.

## Artifact và cách tái chạy

```powershell
.\.venv\Scripts\python.exe -m src.model.evaluate_2025_holdout `
  --nvd data/processed/nvd_20261214T045912_134509Z/nvd_cves.parquet
```

Kết quả nằm tại `data/processed/holdout_2025/`:

- `predictions_tfidf.csv`, `metrics_tfidf.json`, `metadata_tfidf.json`;
- `predictions_dummy.csv`, `metrics_dummy.json`, `metadata_dummy.json` (mốc đối chứng).

Demo offline đã được build lại tại `data/processed/p4_demo_n1/index.html`; phần cuối trang có thẻ “Kiểm tra ngoài thời gian: dữ liệu NVD năm 2025”.

## Giới hạn cần nói trên slide

- Holdout 2025 được dùng để kiểm tra khả năng tổng quát hóa, không phải để cải thiện điểm bằng cách retrain.
- NVD có thể cập nhật trạng thái hoặc vector sau thời điểm tải; cần ghi snapshot và hash khi công bố kết quả.
- Không có nhãn khai thác thực tế trong holdout này; so sánh ưu tiên vá vẫn dùng bảng EPSS/KEV của release chính.
