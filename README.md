# T08 — Dự đoán mức độ nghiêm trọng và ưu tiên vá lỗ hổng: CVSS vs EPSS

> Đồ án môn học — Chương C3 (Đánh giá tác động, thang đo rủi ro)

Phase 4 đã tích hợp demo: [runbook](docs/runbook.md),
[script trình bày](reports/demo-script.md), [kết quả chạy lại](reports/p4_reproduction.md).
[Checklist](reports/release-checklist.md) còn chờ xác nhận runbook máy nhận và diễn tập người thật.

Phase 5 — viết báo cáo và chuẩn bị bảo vệ: [Người 1](docs/phase-5-nguoi-1.md),
[Người 2](docs/phase-5-nguoi-2.md), [Người 3](docs/phase-5-nguoi-3.md).

Kế hoạch nhóm: [Lộ trình 30 ngày, 6 phase và phân công chi tiết cho 3 người](docs/05-ke-hoach-phan-cong.md).

> Bắt đầu từ [Phase 0 — Phạm vi Web/mobile và thiết kế](docs/phases/phase-0-pham-vi-va-thiet-ke.md).
> Phase 1 đã có bản dữ liệu `t08-v1.0-20261010`: xem [nghiệm thu và bàn giao](docs/phase-1-completion.md).
> Bắt đầu Phase 2: [hướng dẫn Người 1](docs/phase-2-nguoi-1.md) · [hướng dẫn Người 2](docs/phase-2-nguoi-2.md) · [hướng dẫn Người 3](docs/phase-2-nguoi-3.md).
> Phase 2: code baseline/evaluation của N3 và ranking của N2 đã tích hợp. N1 đã chạy lại baseline, đối chiếu metric và kiểm gói model: [kết quả](reports/p2_reproduction_n1.md) · [nhận và chạy gói model](docs/phase-2-n1-chay-thay-n3.md).
> Phase 2 đã hoàn tất thí nghiệm Dummy, TF-IDF và DistilBERT: [nghiệm thu và bàn giao](docs/phase-2-completion.md). Phân tích Environmental và demo tiếp tục ở các phase sau. Schema bàn giao: [data contract](docs/data_contract.md).
> Bắt đầu Phase 3: [việc Người 2 — ranking/bối cảnh](docs/phase-3-nguoi-2.md) · [việc Người 3 — biểu đồ/case mobile](docs/phase-3-nguoi-3.md). Hai hướng dẫn có branch, cài môi trường, đầu vào, prompt từng bước và checklist bàn giao.
> Phase 3 đã tích hợp context-v2 ngày 21/10: [nghiệm thu](docs/phase-3-completion.md). Tiếp theo Phase 4: [Người 1](docs/phase-4-nguoi-1.md) · [Người 2](docs/phase-4-nguoi-2.md) · [Người 3](docs/phase-4-nguoi-3.md).

Quy trình làm nhóm: [chia branch, commit, push và Pull Request](docs/06-git-workflow.md).

## Câu hỏi nghiên cứu

Đồ án này **không** nhằm xây dựng một mô hình học máy tốt nhất. Mô hình NLP ở đây là
một công cụ phục vụ câu hỏi bảo mật cốt lõi:

> **Tại sao "CVSS cao" không đồng nghĩa với "cần vá trước"?
> Và một tổ chức nên ưu tiên vá lỗ hổng như thế nào?**

Bốn câu hỏi con:

| # | Câu hỏi | Phương pháp |
|---|---------|-------------|
| RQ1 | Có thể ước lượng tám thành phần CVSS v3.1 từ mô tả CVE chính xác đến đâu? | Baseline NLP, mô hình đa nhiệm nếu đủ thời gian và phân tích lỗi |
| RQ2 | Các thang đo ưu tiên (CVSS / EPSS / KEV) bất đồng với nhau ở đâu trong thực tiễn? | Phân tích xếp hạng, vẽ biểu đồ tương quan và đánh giá sự sai lệch |
| RQ3 | Bối cảnh hệ thống (White/Gray-box) làm thay đổi mức rủi ro như thế nào so với CVSS tĩnh? | Áp dụng CVSS Environmental Metrics trên mô hình kiến trúc giả định |
| RQ4 | Quy trình ưu tiên vá nào phù hợp với hệ thống Web/mobile giả định? | Xây dựng báo cáo phân tích bảo mật và Patch Prioritization Playbook |

**Sản phẩm trọng tâm là RQ2–RQ4 ở góc độ bảo mật.** Mô hình AI trong RQ1 là phương pháp hỗ trợ ước lượng severity; kết quả dự đoán không tự quyết định CVE nào phải vá trước.

## Bối cảnh: tại sao đề tài này có ý nghĩa thực tế

- CVSS đo **mức nghiêm trọng nếu bị khai thác**, không đo **khả năng bị khai thác**.
- EPSS đo xác suất bị khai thác trong 30 ngày tới, nhưng không biết gì về hệ thống của bạn.
- KEV ghi nhận lỗ hổng đã bị khai thác theo tiêu chí của catalog; CVE không có trong KEV không phải nhãn âm chắc chắn.
- Không thang nào trong ba thang trên biết tài sản nào quan trọng với tổ chức của bạn.

Một tổ chức chỉ sắp thứ tự theo CVSS có thể ưu tiên một lỗ hổng rất nghiêm trọng nhưng
không áp dụng cho tài sản đang vận hành, đồng thời xếp thấp hơn một lỗ hổng điểm vừa phải
đang có tín hiệu khai thác và ảnh hưởng tới tài sản trọng yếu. Đồ án sẽ đo mức bất đồng
trên dataset thực tế thay vì giả định trước CVSS hoặc EPSS luôn tốt hơn.

## Ngoài phạm vi

- **Không** khai thác CVE, không viết/chạy exploit, không PoC.
- **Không** tái tạo mô hình EPSS (dữ liệu telemetry khai thác không công khai).
- Không đánh giá hệ thống thật của bất kỳ tổ chức nào; tổ chức trong RQ3 là giả định.

## Cấu trúc thư mục

```
src/collect/        Thu thập dữ liệu: NVD, EPSS, CISA KEV
src/model/          Mô hình TF-IDF + hồi quy logistic dự đoán 8 thành phần CVSS
src/environmental/  CVSS Environmental Metrics — RQ3
src/analysis/       So sánh xếp hạng, biểu đồ bất đồng — RQ2
docs/               Tài liệu phân tích — sản phẩm chính của đồ án
data/raw/           Dữ liệu thô (không commit)
data/processed/     Dataset đã làm sạch (không commit)
notebooks/          EDA
```

## Cài đặt

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # rồi điền NVD_API_KEY
```

Đăng ký NVD API key miễn phí tại https://nvd.nist.gov/developers/request-an-api-key
(không có key thì giới hạn còn 5 request/30 giây).

## Quy trình dự kiến sau khi triển khai

Các module dưới đây đang được xây theo [kế hoạch phase](docs/05-ke-hoach-phan-cong.md).
Chỉ đưa lệnh đã chạy được vào [runbook](docs/phases/phase-4-tich-hop-va-demo.md) ở Phase 4;
không dùng khối này như bằng chứng repo hiện đã hoàn thiện pipeline.

```bash
# 1. Khám phá schema API (chạy 1 lần để hiểu dữ liệu)
python src/collect/explore_apis.py CVE-2021-44228

# 2. Thu thập và chuẩn hóa dữ liệu công khai
python src/collect/nvd_collector.py --start 2023-01-01 --end 2024-12-31
python src/collect/epss_client.py
python src/collect/kev_client.py

# 3. Huấn luyện và đánh giá mô hình TF-IDF + hồi quy logistic
python -m src.model.baseline --help
python scripts/reproduce_n3_baseline.py

# 4. Tính CVSS theo bối cảnh tài sản giả định
python -m src.environmental.cvss_environmental

# 5. Phân tích và xuất hình báo cáo
python -m src.analysis.compare_rankings
python -m src.analysis.plots
```

## Hướng dẫn tái lập và demo

Mã nguồn chính thức của nhóm nằm ở [GitHub – branch develop](https://github.com/thinh247-10/t08-cvss-epss/tree/develop). Thầy có thể tải mã nguồn bằng **Code → Download ZIP**, sau đó giải nén và chạy từ thư mục gốc của dự án.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
pip install -r requirements-model.txt
```

Mô hình AI của bản nộp là TF-IDF kết hợp hồi quy logistic. Mô hình đọc mô tả CVE tiếng Anh và dự đoán tám thành phần AV, AC, PR, UI, S, C, I, A. Chạy script tái lập:

```powershell
python scripts/reproduce_n3_baseline.py
```

Demo AI tĩnh có tại `src/demo/static_ai/page.html`. Mở file này bằng trình duyệt để nhập mô tả CVE và xem vector CVSS dự đoán.

Demo ưu tiên vá đã tạo sẵn tại `data/processed/p4_demo_n1/index.html`. Thư mục `data/processed` không được Git theo dõi vì chứa artifact dữ liệu lớn. Nếu tải ZIP từ GitHub, nhóm cần gửi thêm thư mục `data/processed/p4_demo_n1` hoặc bản demo HTML riêng.

Kết quả và hướng dẫn chi tiết nằm trong `docs/runbook.md`, `docs/demo-commands.md` và `reports/p2_2025_holdout.md`. Quy trình tái lập gồm ba phần: chuẩn hóa dữ liệu NVD/EPSS/KEV, huấn luyện mô hình TF-IDF và chạy demo xếp hạng CVSS–EPSS–KEV.

## Lưu ý về dữ liệu (quan trọng)

Từ tháng 4/2026, NIST thay đổi cách vận hành NVD: các CVE đã có điểm CVSS do CNA
cung cấp sẽ không được NVD chấm lại, và phần lớn CVE tồn đọng chuyển sang trạng thái
`Not Scheduled`. Hệ quả cho đồ án:

- Nhãn CVSS trong dataset đến từ **nhiều nguồn khác nhau** (NVD vs CNA).
- Phải lưu trường `source` của từng metric và thống kê riêng.
- Sự không nhất quán giữa các nguồn chấm điểm chính là một phát hiện đáng bàn (xem Wunder et al. 2024).

## Nhóm thực hiện

| Vai trò | Phụ trách |
|---------|-----------|
| **Lê Hướng Tiến Thịnh — Dữ liệu** | Thu thập và chuẩn hóa NVD/EPSS/KEV, quản lý snapshot và provenance, làm sạch/ghép dữ liệu, tạo tập train/validation/test và tích hợp dữ liệu. |
| **Hoàng Thị Ngọc Ánh — Huấn luyện AI** | Huấn luyện và đánh giá mô hình TF-IDF kết hợp hồi quy logistic để dự đoán tám thành phần CVSS, theo dõi chỉ số và đóng gói mô hình. |
| **Liêu Đường Cảnh Lai — Phân tích** | So sánh xếp hạng CVSS–EPSS–KEV, phân tích bất đồng theo tài sản, xây dựng case study, playbook ưu tiên vá và giao diện demo. |

## Tài liệu tham khảo

Xem [docs/references.md](docs/references.md)

## Giấy phép

MIT — xem [LICENSE](LICENSE)
