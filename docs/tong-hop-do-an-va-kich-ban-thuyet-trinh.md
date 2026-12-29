# T08 — Sổ tay hiểu đồ án và thuyết trình

> **Đề tài:** Dự đoán mức độ nghiêm trọng và ưu tiên vá lỗ hổng: CVSS vs EPSS.  
> **Mục đích của tài liệu:** đọc từ đầu để hiểu đồ án, sau đó dùng phần kịch bản để tập nói. Các con số dưới đây lấy từ kết quả đã lưu trong repo; nếu nhóm chạy lại dữ liệu, hãy đối chiếu artifact mới trước khi trình bày.  
> **Bộ slide đang dùng:** [PowerPoint 49 slide](../reports/T08_Thuyet_trinh_3_thanh_vien.pptx), [PDF xem trước](../reports/T08_Thuyet_trinh_3_thanh_vien.pdf), [lời dẫn chi tiết từng slide](../reports/T08_Thuyet_trinh_3_nguoi_Loi_dan.md).

## 1. Toàn bộ đồ án trong một phút

Khi có nhiều lỗ hổng mà chỉ đủ nguồn lực xử lý một phần, xếp theo **điểm CVSS cao nhất** chưa chắc chọn đúng việc cần làm trước. CVSS Base mô tả mức nghiêm trọng kỹ thuật theo một bộ giả định; **EPSS** ước lượng khả năng có hoạt động khai thác ngoài thực tế trong 30 ngày tới tại ngày chấm điểm; **KEV** cho biết CVE có nằm trong danh mục lỗ hổng đã được CISA ghi nhận khai thác hay không. Quyết định xử lý trên một hệ thống cụ thể còn cần biết sản phẩm, phiên bản, mức phơi lộ và tầm quan trọng của tài sản.

Nhóm thực hiện ba phần liên tiếp: **(1) dữ liệu:** lấy CVE, mô tả và CVSS từ NVD, ghép EPSS và KEV theo mã CVE; **(2) AI:** học cách dự đoán tám thành phần vector CVSS 3.1 từ mô tả tiếng Anh rồi tính điểm theo công thức; **(3) ưu tiên vá:** so sánh ba cách xếp hạng CVSS-first, EPSS-first, KEV-first trên cùng 396 CVE, sau đó đặt một số CVE vào bối cảnh tài sản giả định để đề xuất vá hoặc xác minh thêm. Đồ án **không khai thác CVE, không vá hệ thống thật và không đo số cuộc tấn công đã ngăn chặn**.

**Một câu chốt:** *AI giúp ước lượng mức nghiêm trọng khi đọc mô tả; CVSS, EPSS và KEV cho các tín hiệu khác nhau; chỉ khi gắn với tài sản và phiên bản cụ thể thì danh sách CVE mới trở thành việc cần giao cho người xử lý.*

## 2. Bài toán và bốn câu hỏi nghiên cứu

Ví dụ có 396 CVE nhưng hôm nay chỉ đủ nguồn lực xem xét 50 mục. Nếu chỉ nhìn CVSS, một lỗi có điểm rất cao trên sản phẩm mà tổ chức không dùng có thể đứng trước lỗi điểm thấp hơn nhưng đang có tín hiệu khai thác mạnh và ảnh hưởng đúng tài sản đang chạy. “Ưu tiên” vì thế là một **quyết định theo chính sách và bằng chứng**, không phải phép đổi đơn vị từ CVSS sang EPSS.

| Câu hỏi | Nhóm làm gì để trả lời? | Bằng chứng chính |
|---|---|---|
| **RQ1:** Mô tả CVE có đủ để dự đoán vector CVSS không? | Huấn luyện Dummy, TF-IDF và DistilBERT; đo trên tập test theo thời gian. | Macro-F1, độ đúng cả vector, sai số điểm Base. |
| **RQ2:** Chọn top-50 theo ba tín hiệu khác nhau ra sao? | Xếp cùng 396 CVE bằng ba quy tắc, tính phần giao và đối chiếu KEV. | Giao CVSS/EPSS là 10/50; ba CVE thuộc KEV có hạng khác nhau. |
| **RQ3:** Bối cảnh hệ thống làm đổi kết luận thế nào? | Gắn CVE với tài sản giả định, kiểm tra phiên bản và yêu cầu môi trường. | 15 cặp CVE–tài sản; case PgHero, JoomGallery, Mobile. |
| **RQ4:** Đội xử lý nhận được việc gì? | Tách hàng vá và hàng cần xác minh, ghi lý do và người phụ trách. | 8 cặp vào hàng vá, 7 cặp cần xem xét. |

Phạm vi học thuật của đồ án là đánh giá tác động, thang đo rủi ro và quyết định vá theo bối cảnh (Chương C3). Phần AI **dự đoán CVSS**, còn phần xếp hạng chính dùng **CVSS quan sát trong nguồn**, vì vậy có thể đo sai số AI riêng mà không biến sai số mô hình thành “sự thật” của bảng so sánh ba thang.

## 3. Những khái niệm phải phân biệt

| Thuật ngữ | Cách hiểu ngắn | Điều không được suy ra |
|---|---|---|
| **CVE** | Mã định danh một lỗ hổng, dùng để nối các nguồn dữ liệu. | Mã CVE không cho biết lỗ hổng thuộc Web hay Mobile chỉ bằng năm hoặc dãy số. |
| **NVD** | Nguồn mô tả CVE và các bản ghi CVSS mà nhóm thu thập. | Một CVE có thể có nhiều phiên bản/nguồn chấm; cần nêu chính sách chọn. |
| **CVSS 3.1 Base** | Điểm 0–10 từ đặc điểm kỹ thuật của lỗ hổng. | CVSS 9,0 không có nghĩa xác suất khai thác 90%, cũng không tự nói tổ chức có bị ảnh hưởng. |
| **CVSS Environmental** | Điều chỉnh điểm theo yêu cầu và bối cảnh của một tài sản. | Một điểm môi trường không thay thế bước xác nhận sản phẩm/phiên bản bị ảnh hưởng. |
| **EPSS** | Ước lượng xác suất có hoạt động khai thác ngoài thực tế trong 30 ngày tới, gắn với một ngày snapshot. | Không phải xác suất chính xác riêng cho máy chủ của nhóm; percentile là thứ hạng tương đối, khác giá trị EPSS. |
| **KEV** | Catalog của CISA về các CVE đã được ghi nhận có khai thác. | Không có tên trong KEV **không** đồng nghĩa an toàn hoặc chưa từng bị khai thác. |
| **Vector CVSS** | Tám lựa chọn AV/AC/PR/UI/S/C/I/A; từ đó tính điểm Base. | Tám ký tự dự đoán không phải tám điểm số độc lập. |
| **Snapshot** | Bản chụp dữ liệu tại thời điểm xác định. | Không dùng EPSS năm 2026 để tuyên bố đã dự đoán đúng tình hình năm 2023. |
| **Cặp CVE–tài sản** | Một lỗi được xét trên một tài sản cụ thể. | 15 cặp không có nghĩa 15 CVE khác nhau hoặc 15 lần vá. |

Ví dụ vector `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H`: `AV:N` nghĩa là qua mạng, nhưng `PR:N` nghĩa là không cần đặc quyền. Chữ cái chỉ có nghĩa khi đứng sau **tên thành phần**. AV là đường tấn công, AC là độ phức tạp, PR là quyền cần có, UI là tương tác người dùng, S là phạm vi tác động; C/I/A lần lượt là bí mật, toàn vẹn và sẵn sàng.

## 4. Luồng xử lý từ dữ liệu đến quyết định

```text
NVD: CVE + mô tả + CVSS 3.1      FIRST: EPSS theo ngày      CISA: KEV catalog
                 \                    |                    /
                  \_________ Ghép theo mã CVE __________/
                                 |
                  +--------------+--------------+
                  |                             |
         Tập học máy 67.242             Tập ranking 396 CVE
         Mô tả -> 8 nhãn CVSS           CVSS / EPSS / KEV-first
         -> điểm Base dự đoán           -> so sánh top-50
                  |                             |
         Đo với nhãn quan sát            15 cặp CVE-tài sản giả định
                                        -> vá hoặc xác minh thêm
```

Các nhánh giải quyết câu hỏi khác nhau. **Đừng nói “AI dùng EPSS để dự đoán CVSS”**: đầu vào mô hình là mô tả CVE. **Đừng nói “bảng top-50 là điểm AI dự đoán”**: ba bảng ranking chính dùng CVSS nguồn cùng EPSS/KEV. Nhóm có một phép phân tích riêng để xem sai số điểm AI có thể đổi thứ hạng, nhưng đó không phải bảng top-50 chính.

## 5. Phần 1 — Dữ liệu: nguồn, thời điểm, tập con

### 5.1. Thu thập và giữ nguyên nguồn

Nhóm thu thập CVE có **ngày công bố trong 2023–2024** từ NVD, lưu phản hồi gốc trước khi chuẩn hóa. Mô tả tiếng Anh và vector CVSS 3.1 là cặp đầu vào/nhãn cho AI. Một CVE có thể có nhiều metric CVSS, nên nhóm chọn theo quy tắc nguồn ưu tiên và lưu nguồn đã chọn. EPSS tham chiếu ngày **29/09/2026**; KEV catalog phát hành **30/09/2026**, lấy trong đợt xử lý **01/10/2026**. So sánh ranking ở đây là **phân tích hồi cứu tại snapshot 2026**.

| Tập/đơn vị | Số lượng | Dùng cho mục đích gì? |
|---|---:|---|
| Master NVD đã thu | **71.653 CVE duy nhất** | Giữ cả bản Rejected hoặc thiếu vector để biết nguồn có gì và vì sao bị loại. |
| Đủ mô tả + vector và không Rejected trước khử gần trùng | **67.912 CVE** | Ứng viên cho ML; không cộng số Rejected và số thiếu vector vì các nhóm có thể giao nhau. |
| Sau khử mô tả trùng/gần trùng | **67.242 CVE** | Tập ML cuối, chia train/validation/test. |
| Cùng phạm vi và đủ tín hiệu cho ranking | **396 CVE** | 388 Web, 8 Mobile, 3 CVE thuộc KEV; cùng mẫu số khi so ba top-50. |
| Bối cảnh tài sản | **15 cặp CVE–tài sản** | Nghiên cứu quyết định xử lý trên inventory giả định. |

Trong master có **2.884 Rejected** và **3.741 thiếu vector dùng được**; đây là các thống kê chất lượng **có thể chồng lấn**, không trừ tuần tự hai số đó để tính tập ML. Nếu EPSS bị thiếu, dữ liệu giữ `null`, không đổi thành 0. [Báo cáo hoàn tất Phase 1](phase-1-completion.md) · [Quy ước dữ liệu](data_contract.md) · [Cấu hình Phase 1](../config/phase1.yaml).

### 5.2. Vì sao chọn 2023–2024, không lấy ngay 2025–2026?

Nhóm cần một khoảng đủ lớn, đã có nhãn CVSS 3.1 ổn định hơn để chia **train trước, test sau** theo ngày công bố. Đây là thiết kế thí nghiệm cho phép tái lập cùng snapshot, **không có nghĩa dữ liệu mới không quan trọng**. Đổi sang năm 2025–2026 phải thu thập lại, chốt snapshot EPSS/KEV mới, kiểm tra độ đầy đủ của nhãn và chạy lại toàn bộ metric; không nên ghép số năm mới vào bảng đã khóa rồi giữ nguyên kết luận cũ.

### 5.3. Web/Mobile không được suy từ `AV:N`

`AV:N` chỉ cho biết đường tấn công qua mạng. Để xác nhận phạm vi Web hoặc Mobile, cần bằng chứng về **sản phẩm/thành phần bị ảnh hưởng**. Một lỗi thư viện chạy trên thiết bị người dùng khác với lỗi máy chủ phục vụ ứng dụng điện thoại. Tập ranking 396 gồm 388 Web và chỉ 8 Mobile; do đó phần Mobile được phân tích thận trọng, không tuyên bố kết quả đại diện cho mọi ứng dụng điện thoại.

## 6. Phần 2 — AI dự đoán vector CVSS

### 6.1. Mô hình học điều gì?

Mỗi mẫu huấn luyện có **mô tả CVE bằng tiếng Anh** và **tám nhãn CVSS 3.1 quan sát**. Khi đưa mô tả mới vào, mô hình dự đoán AV/AC/PR/UI/S/C/I/A; chương trình ghép chúng thành vector và áp dụng công thức CVSS 3.1 để tính Base score. **AI không trực tiếp đo xác suất khai thác và không tự quyết định vá.** Văn bản có ghi thẳng vector hoặc điểm CVSS được che trong tiền xử lý baseline để giảm nguy cơ mô hình chép đáp án.

| Mô hình | Vai trò | Cách hiểu |
|---|---|---|
| **Dummy** | Mốc tối thiểu | Với từng thành phần luôn đoán nhãn phổ biến nhất của train; không đọc ý nghĩa mô tả. |
| **TF-IDF + hồi quy logistic** | Baseline chính và mô hình web demo | Chuyển từ/cụm từ thành đặc trưng số rồi dùng tám bộ phân loại để dự đoán tám nhãn. |
| **DistilBERT** | Mô hình ngôn ngữ đối chiếu | Đọc từ trong ngữ cảnh qua bộ mã hóa và tám đầu ra; chi phí triển khai cao hơn. |

“DistilBERT phức tạp hơn” không bảo đảm thắng. Nhóm so sánh trên **cùng split và cùng metric** rồi báo kết quả quan sát, không chọn người thắng theo tên mô hình.

### 6.2. Chia tập và cách đọc metric

Split theo **ngày công bố CVE**: train năm 2023 (**28.815**), validation nửa đầu 2024 (**19.606**), test nửa cuối 2024 (**18.821**). Train dùng để học, validation để chọn thiết lập, test để báo kết quả cuối. Nhóm xử lý mô tả trùng/gần trùng qua các giai đoạn. Tuy nhiên, [kiểm toán dữ liệu](../reports/data_quality.md) còn ghi **5.944 nhóm sản phẩm CPE xuất hiện xuyên split**, nên đây chưa phải phép thử nghiêm ngặt với **sản phẩm hoàn toàn mới**.

- **Macro-F1:** cân bằng giữa dự đoán đúng và tìm đủ từng lớp, cho lớp hiếm tiếng nói rõ hơn; ở đây tổng hợp qua tám thành phần. **Càng cao càng tốt.**
- **Exact vector accuracy:** một mẫu chỉ được tính đúng nếu **cả tám** nhãn đúng. **Càng cao càng tốt.**
- **Base MAE:** sai lệch tuyệt đối trung bình giữa điểm Base dự đoán và điểm quan sát. **Càng thấp càng tốt.** Hai vector sai nhãn vẫn có thể có điểm gần nhau.

| Tập test | Mô hình | Macro-F1 | Đúng cả vector | Base MAE |
|---|---|---:|---:|---:|
| Toàn ML, n=18.821 | Dummy | 0,298 | 10,23% | 2,90 |
| Toàn ML, n=18.821 | TF-IDF | **0,752** | **38,65%** | **1,08** |
| Toàn ML, n=18.821 | DistilBERT | 0,732 | 33,05% | 1,13 |
| Đúng phạm vi, n=108 | Dummy | 0,290 | 8,33% | 3,26 |
| Đúng phạm vi, n=108 | TF-IDF | **0,655** | **35,19%** | 1,75 |
| Đúng phạm vi, n=108 | DistilBERT | 0,620 | 27,78% | **1,51** |

Nguồn: [bảng kết quả gốc](../reports/p2_model_comparison.csv). Trên **toàn test**, TF-IDF dẫn ở cả ba metric. Trên **108 mẫu đúng phạm vi**, TF-IDF dẫn Macro-F1 và exact vector, nhưng DistilBERT có MAE thấp hơn. 108 mẫu này **đều là Web**; cả 8 CVE Mobile của tập ranking nằm trong train, nên nhóm **chưa đo được khả năng tổng quát hóa AI trên Mobile chưa gặp**. Khi đọc số, luôn nêu đúng mẫu số.

### 6.3. Hai ví dụ để giải thích AI trung thực

- **Dự đoán đúng:** `CVE-2024-1439` khớp **8/8 thành phần**, Base **3,3**. Đây là một ví dụ trực quan, không thay cho tỷ lệ đúng toàn test.
- **Dự đoán sai:** `CVE-2023-38709` khớp **5/8**. Nhãn C/I/A quan sát là `L/L/L`, TF-IDF dự đoán `N/H/H`; điểm từ **7,3 quan sát** thành **9,1 dự đoán**, lệch **1,8**. Công thức tính điểm không sai; đầu vào là ba nhãn bị đoán sai. Nếu dùng điểm dự đoán như điểm chắc chắn, thứ tự ưu tiên có thể đổi.

Phân tích tác động thứ hạng của điểm AI là [một phép thử riêng](../reports/p3_prediction_rank_impact.md) trên **108 mẫu test Web**, không phải kết quả so ba top-50 trên 396 CVE. Trên mẫu riêng đó, top-50 dự đoán so với top-50 điểm quan sát có Jaccard **0,333** với TF-IDF và **0,449** với DistilBERT. Các số này không chứng minh mô hình nào giúp vá hiệu quả hơn trong thực tế.

## 7. Phần 3 — CVSS, EPSS, KEV và ưu tiên vá

### 7.1. Ba chính sách xếp cùng 396 CVE

| Chính sách | Quy tắc chính | Cách diễn giải đúng |
|---|---|---|
| **CVSS-first** | Điểm Base **quan sát** cao đứng trước; phá hòa theo mã CVE. | “Lỗi nghiêm trọng kỹ thuật nhất theo NVD là gì?” |
| **EPSS-first** | EPSS snapshot cao đứng trước; phá hòa nhất quán. | “Theo ước lượng tại ngày snapshot, lỗi nào có khả năng được khai thác cao hơn?” |
| **KEV-first** | CVE thuộc KEV lên trước, sau đó xét EPSS, CVSS và mã CVE. | Chính sách kết hợp do **nhóm định nghĩa**, không phải một điểm chuẩn do CISA cấp. |

Mọi top-50 đều lấy từ **cùng cohort 396**. Biểu đồ và các bảng top-50 phải dùng cùng phiên bản dữ liệu; không lấy top-50 từ 396 rồi so với top-50 từ toàn bộ 71.653. [Kết quả và artifact ranking](../reports/p3_ranking_results.md).

### 7.2. Kết quả chính và cách đọc

- Top-50 CVSS-first và EPSS-first chỉ có **10 CVE chung**. Giữ lại 10/50 = **20% số vị trí được chọn**; thay 40 mục khi đổi chính sách. Hợp có 50 + 50 − 10 = **90 CVE**, nên **Jaccard = 10/90 ≈ 0,111**. Hai tỷ lệ có mẫu số khác nhau, không mâu thuẫn.
- Trong **3 CVE thuộc KEV** của cohort, top-50 CVSS chứa **1/3**, top-50 EPSS chứa **3/3** ở snapshot này. KEV-first cũng chứa 3/3 theo thiết kế, nên **không dùng KEV để tự “chứng minh” KEV-first tốt**. EPSS-first và KEV-first có **cùng tập top-50** ở artifact này; cần tránh suy ra mọi snapshot đều giống vậy.
- Có **28 CVE cùng Base 9,8**. Ở các cutoff 10/20, việc ai lọt vào phụ thuộc quy tắc phá hòa theo mã CVE; hạng khác nhau không nhất thiết nghĩa độ nghiêm trọng khác nhau.
- Tương quan điểm gốc CVSS Base và EPSS theo Kendall tau-b khoảng **0,306** trên cohort. Đây không phải phép đo “tỉ lệ vá thành công”.
- Bảng minh họa ngưỡng CVSS Base ≥ 7 và EPSS ≥ 0,10 có **20 cao/cao, 139 CVSS cao/EPSS thấp, 8 CVSS thấp/EPSS cao, 229 thấp/thấp**. Đây là **cách chia minh họa**, không phải nhãn “đã khai thác” hay “cần vá”.

**Ba ví dụ đổi hạng thuộc KEV:** `CVE-2023-44487` Base **7,5**, EPSS **0,99999**, đi từ hạng CVSS **106** lên hạng EPSS **1**; `CVE-2024-38475` Base **9,1**, EPSS **0,99957**, từ **32** lên **2**; `CVE-2023-23752` Base **5,3**, EPSS **0,99827**, từ **296** lên **3**. Những trường hợp này cho thấy **thang đo khác nhau tạo danh sách khác nhau**, chứ không kết luận EPSS luôn thắng CVSS. Nhóm có quá ít KEV trong cohort để khái quát hiệu quả dài hạn của từng chính sách.

### 7.3. Từ CVE sang quyết định trên tài sản

Khi có tên tài sản, việc đầu tiên là xác định **đúng sản phẩm và phiên bản bị ảnh hưởng**. Sau đó xét mức phơi lộ, dữ liệu/vai trò của tài sản và CVSS Environmental. CR/IR/AR lần lượt là yêu cầu về **bí mật/toàn vẹn/sẵn sàng** của tài sản. Nếu chưa xác minh được phiên bản, nhóm giữ `null` cho điểm hoặc hạng chưa đủ căn cứ và giao việc kiểm kê. **Không gán 0 để giả vờ đã chứng minh an toàn.**

| Case | Bằng chứng và điều kiện | Kết luận minh họa |
|---|---|---|
| **Web: PgHero, `CVE-2023-22626` trên ADMIN-01** | Inventory giả định dùng PgHero **3.0.1** thuộc dải ảnh hưởng; Base **7,5**, Environmental **9,3** do yêu cầu bảo mật dữ liệu cao; tài sản nội bộ. | Thuộc hàng vá. Ưu tiên exposure-first hạng **8/8** nhưng Environmental-first hạng **2/8**: đổi chính sách là đổi thứ tự, dù CVE và tài sản giữ nguyên. |
| **Cùng CVE trên API-02** | Chưa có chứng cứ API-02 cài PgHero. | **Review:** kiểm kê sản phẩm/phiên bản; chưa tự cho điểm môi trường hoặc hạng vá. |
| **Web: JoomGallery, `CVE-2018-25067`** | WEB-01 giả định dùng bản **3.3.3** bị ảnh hưởng, bản sửa **3.3.4**; Environmental **7,2**. | Case đối chiếu Web để diễn giải đường đi từ vendor advisory đến hành động vá. Năm trong mã CVE không quyết định ngày công bố trong tập. |
| **Mobile: flutter_downloader, `CVE-2023-41387`** | Ứng dụng iOS giả định dùng bản **1.11.1**, bản sửa **1.11.2**; Base **9,1**, Environmental **9,8**. | **Review:** cần xác nhận thư viện trong bản build và đường dữ liệu vào; chính sách hiện chưa định nghĩa cách gán exposure cho client. Không tự gọi client là Internet hoặc gán 0. |

Context hiện có **15 cặp**, trong đó **10** có điều kiện tính Environmental, nhưng chỉ **8** vào hàng vá; **7** ở hàng cần xem xét (**5** thiếu căn cứ applicability, **2** phía client). Do đó “10 cặp có điểm” và “8 cặp được xếp hạng vá” đều đúng. Tài sản là **giả định có nguồn và điều kiện**, không phải hệ thống thật của trường hay công ty. [Báo cáo context-v2](../reports/p3_n2_independent_completion.md) · [case Web](cases/p3-web-n1.md) · [case Mobile](cases/p3-mobile-n3.md).

### 7.4. Quy trình mà người làm bảo mật thực sự phải theo

1. Xác nhận sản phẩm và phiên bản đang chạy có nằm trong dải ảnh hưởng; ghi nguồn vendor và thời điểm.
2. Kiểm tra đường phơi lộ, dữ liệu quan trọng, quyền cần có và biện pháp giảm thiểu hiện hữu.
3. Đối chiếu CVSS, EPSS snapshot và KEV; dùng chính sách xếp hạng **đã công bố**, không đổi tiêu chí sau khi thấy kết quả.
4. Giao chủ sở hữu tài sản và hành động: **vá**, **giảm thiểu**, hoặc **xác minh thêm**; nêu thời hạn theo chính sách tổ chức nếu có.
5. Lên kế hoạch thử bản vá, phương án quay lại, triển khai và kiểm tra sau vá. Đồ án mới **minh họa quyết định**, chưa thực hiện bước triển khai trên hệ thống thật.

## 8. Demo và cách trình diễn trên máy

| Demo | Mở gì? | Nói gì khi trình bày? | Giới hạn cần nói rõ |
|---|---|---|---|
| **AI dự đoán** | [index.html](../data/processed/p4_demo_n1/index.html) | Chọn `CVE-2024-1439` để chỉ 8/8, rồi `CVE-2023-38709` để chỉ 5/8 và 7,3 → 9,1. Giải thích AI dự đoán nhãn, công thức tính điểm. | Bản web chạy suy luận TF-IDF cục bộ; một ví dụ đúng/sai không thay metric toàn tập. |
| **Ưu tiên vá** | [demo.html](../data/processed/p4_demo_n1/demo.html) | Chỉ ba top-50, phần giao 10 và case PgHero/Mobile; cho thấy danh sách CVE trở thành hàng công việc. | Trang trình bày **artifact đã tính và lưu**, không vừa gọi API, không vừa vá hệ thống. |

Trước buổi thuyết trình: mở cả hai trang khi **không có mạng** trên đúng máy chiếu; kiểm tra font, cỡ chữ, zoom, đường dẫn và dữ liệu mẫu. Chuẩn bị [PDF slide](../reports/T08_Thuyet_trinh_3_thanh_vien.pdf) làm bản dự phòng nếu PowerPoint hoặc Canva gặp lỗi. Nếu giảng viên hỏi model nào đang chạy trong trang AI, trả lời **TF-IDF + hồi quy logistic**; DistilBERT chỉ nằm trong thí nghiệm đối chiếu.

## 9. Kịch bản thuyết trình theo ba người

Phân vai **nói** của bộ 49 slide: người 1 **slide 1–12** (dự kiến 8–10 phút), người 2 **13–26** (10–12 phút), người 3 **27–49** (13–16 phút). Tổng **31–38 phút chỉ là ước lượng**, cần diễn tập và chỉnh theo thời lượng giảng viên cho phép. Phân vai trình bày **không đồng nghĩa tác giả của từng phần code**. [Bảng bàn giao slide](../reports/T08_Ban_giao_thuyet_trinh_3_nguoi.md) và [lời dẫn đầy đủ cho cả 49 slide](../reports/T08_Thuyet_trinh_3_nguoi_Loi_dan.md) là tài liệu dùng khi tập từng trang.

### 9.1. Người 1 — Dẫn bài và dữ liệu, slide 1–12

**Mở đầu (slide 1–3):** “Nhóm em nghiên cứu một tình huống rất thực tế: danh sách lỗ hổng dài nhưng nguồn lực xử lý có hạn. Nếu chỉ nhìn điểm CVSS, ta thấy độ nghiêm trọng kỹ thuật, nhưng chưa biết lỗi đó có dễ bị khai thác ngoài thực tế hay có đúng trên tài sản mình đang dùng không. Đồ án có ba phần: dữ liệu, AI dự đoán CVSS và so sánh ưu tiên vá theo bối cảnh.”

**Nguồn dữ liệu (slide 4–9):** “NVD cho mô tả và nhãn CVSS. FIRST cho điểm EPSS theo ngày, còn CISA KEV là danh mục lỗ hổng đã được ghi nhận khai thác. Nhóm giữ dữ liệu gốc, sau đó mới chuẩn hóa và nối theo CVE ID. Tập master có 71.653 mã, nhưng mỗi câu hỏi cần một tập con riêng. Việc lọc Web/Mobile dựa trên sản phẩm và bằng chứng, không dựa vào chữ `AV:N`.”

**Chia tập và chuyển phần (slide 10–12):** “Tập ML có 67.242 mẫu, chia theo thời gian để train/validation/test. Bài ranking dùng 396 CVE đúng phạm vi và đủ tín hiệu, còn bảng tài sản có 15 cặp. Đây là ba mẫu số khác nhau nên không lấy kết quả tập này gắn sang tập kia. Tiếp theo là cách AI học từ mô tả để dự đoán tám nhãn CVSS.”

### 9.2. Người 2 — Mô hình AI, slide 13–26

**Bài toán mô hình (slide 13–16):** “Đầu vào AI là mô tả tiếng Anh, đầu ra là tám thành phần vector CVSS 3.1. Sau khi có tám nhãn, điểm Base được tính bằng công thức cố định. Nhóm đối chiếu ba mức: Dummy để có mốc thấp, TF-IDF + logistic làm baseline thực dụng, và DistilBERT làm mô hình ngôn ngữ.”

**Đánh giá (slide 17–22):** “Nhóm không chỉ báo một con số. Macro-F1 xem chất lượng từng lớp, exact vector buộc đúng cả tám, còn MAE đo điểm Base lệch trung bình. Trên 18.821 mẫu test, TF-IDF đạt Macro-F1 0,752, exact 38,65% và MAE 1,08, cao hơn Dummy rõ rệt và nhỉnh hơn DistilBERT trên cả ba metric. Nhưng ở 108 mẫu đúng phạm vi Web, DistilBERT có MAE 1,51 so với TF-IDF 1,75. Chúng em giữ nguyên cả hai quan sát.”

**Demo và chuyển phần (slide 23–26):** “Một mô tả có thể khớp cả tám nhãn, như CVE-2024-1439; nhưng CVE-2023-38709 chỉ khớp 5/8 và điểm tăng từ 7,3 lên 9,1 vì ba nhãn tác động bị đoán sai. Đó là lý do kết quả AI cần được chuyên gia kiểm tra. Ngay cả khi biết đúng điểm CVSS, quyết định vá còn phụ thuộc tín hiệu khai thác và tài sản. Phần tiếp theo so sánh các chính sách ưu tiên.”

### 9.3. Người 3 — Xếp hạng và bối cảnh, slide 27–49

**Top-50 (slide 27–39):** “Nhóm xếp cùng 396 CVE bằng CVSS-first, EPSS-first và KEV-first, rồi giả định chỉ xem được 50 mục. Hai top-50 CVSS và EPSS chỉ chung 10 mã, tức Jaccard 10/90 khoảng 0,111. Với ba CVE thuộc KEV, CVSS top-50 có một còn EPSS top-50 có cả ba ở snapshot này. Đây là quan sát trên một tập nhỏ, không chứng minh EPSS luôn tốt hơn. KEV-first dùng KEV ngay trong quy tắc nên không thể lấy chính KEV làm kiểm định độc lập cho nó.” **Slide 31–35 là bảng tra cứu:** chỉ trỏ một vài CVE đổi hạng, không đọc hết bảng.

**Tài sản (slide 40–45):** “CVE chỉ là tên lỗi. Đơn vị xử lý thật là cặp CVE và tài sản. PgHero trên ADMIN-01 có bản ảnh hưởng và yêu cầu bảo mật cao, nên điểm Environmental là 9,3; nhưng cùng CVE trên API-02 thiếu bằng chứng cài PgHero thì phải kiểm kê trước. Case Mobile có điểm cao nhưng vẫn vào hàng review vì quy tắc exposure cho client chưa đủ rõ. Nhóm giữ 8 cặp ở hàng vá và 7 cặp cần xem xét.” Mở demo ưu tiên để chỉ một hàng cụ thể.

**Kết thúc (slide 46–49):** “Đầu ra của nhóm là cách giải thích thứ tự, bằng chứng và hành động cần giao; chưa phải hệ thống tự vá. Điểm mạnh là dữ liệu có snapshot, mô hình có test và ranking có chính sách rõ. Giới hạn là dữ liệu hồi cứu, chỉ ba KEV trong cohort, Mobile rất ít, tài sản là giả định, chưa có đo lường triển khai thật. Kết luận của nhóm: CVSS cho mức nghiêm trọng, EPSS/KEV cho tín hiệu khai thác, còn tài sản quyết định liệu có việc cần làm và mức ưu tiên nào.”

## 10. Các câu hỏi dễ gặp khi bảo vệ

1. **CVSS 9,8 có nghĩa phải vá trước CVSS 7,5?** Không tự động. Cần xác nhận sản phẩm/phiên bản và xem EPSS, KEV, phơi lộ, tầm quan trọng tài sản, biện pháp hiện có.
2. **EPSS 0,10 nghĩa gì?** Ước lượng 10% khả năng có hoạt động khai thác ngoài thực tế trong 30 ngày tới ở snapshot đó, không phải “máy của em có 10% bị tấn công”.
3. **KEV khác EPSS thế nào?** KEV là bằng chứng được đưa vào danh mục; EPSS là ước lượng xác suất. Vắng mặt ở KEV không xác nhận an toàn.
4. **Vì sao lấy CVE 2023–2024 nhưng EPSS 2026?** Năm công bố được dùng để thiết kế split ML; EPSS/KEV là snapshot để phân tích ưu tiên hồi cứu tại 2026. Không diễn giải là dự báo lịch sử.
5. **Sao 71.653, 67.242, 396 và 15 đều đúng?** Chúng là master, tập ML, cohort ranking và số cặp CVE–tài sản, phục vụ bốn câu hỏi khác nhau.
6. **AI có lấy EPSS hoặc KEV làm đầu vào không?** Không. AI đọc mô tả để đoán tám nhãn CVSS; EPSS/KEV dùng cho xếp hạng.
7. **AI dự đoán điểm CVSS hay vector?** Dự đoán tám nhãn vector; điểm Base được tính từ vector bằng công thức CVSS 3.1.
8. **Vì sao dùng TF-IDF trong demo khi có DistilBERT?** TF-IDF là baseline có kết quả tốt trên toàn test và triển khai cục bộ gọn. DistilBERT là phép đối chiếu; ở 108 mẫu đúng phạm vi nó có MAE tốt hơn, nên không nói TF-IDF thắng mọi phép đo.
9. **Exact vector chỉ 38,65% có thấp không?** Đây là tiêu chí rất chặt: sai một trong tám thành phần là trượt cả vector. Vì vậy nhóm cũng báo Macro-F1 và sai số điểm, đồng thời không coi AI là chuyên gia thay thế.
10. **Vì sao Jaccard là 0,111 mà lại nói giữ 20%?** 10/90 là giao chia hợp; 10/50 là phần giữ lại của một danh sách 50. Hai mẫu số khác nhau.
11. **Top-50 EPSS chứa 3/3 KEV có chứng minh EPSS tốt nhất?** Không. Chỉ có ba KEV trong cohort và một snapshot; còn KEV-first đưa KEV vào quy tắc từ đầu.
12. **Vì sao chỉ 8 Mobile mà vẫn có case Mobile?** Case giúp kiểm tra lập luận vận hành, nhưng chưa đủ để chứng minh chất lượng AI trên Mobile chưa gặp hay chất lượng ranking cho mọi Mobile.
13. **Nếu tài sản không rõ phiên bản thì sao?** Đưa vào hàng review và giao xác minh inventory; không gán điểm 0 hay kết luận không ảnh hưởng.
14. **Demo có thật sự suy luận không?** Trang AI chạy TF-IDF cục bộ với mô tả được nhập. Trang ưu tiên hiển thị kết quả đã tạo từ trước; không gọi API mới hoặc vá máy thật.
15. **Đồ án đã đo giảm rủi ro thực tế chưa?** Chưa. Đồ án so chính sách và minh họa quyết định trên dữ liệu và tài sản giả định; đánh giá sau triển khai thật là hướng tiếp theo.

## 11. Điều đã có và điều còn phải xác nhận trước khi nộp

**Đã có trong repo:** mã thu thập/chuẩn hóa, tập dữ liệu theo snapshot, thí nghiệm AI với ba mô hình, bảng ranking và top-50, nghiên cứu context-v2, hai trang demo offline, bộ PowerPoint/PDF 49 slide và lời dẫn từng slide. Có [runbook](runbook.md) và [checklist](../reports/release-checklist.md).

**Nhóm cần tự xác nhận trước khi gọi là hoàn tất bài nộp:** thời lượng và quy cách nộp chính thức của môn; tên thành viên/giảng viên trên bìa; một thành viên khác chạy lại runbook và lưu bằng chứng; diễn tập thật và ghi thời gian; mở đúng file slide và demo trên máy trình chiếu; kiểm tra font và các bản Canva/PowerPoint/PDF có cùng nội dung cuối; trích nguồn các case và kiểm tra lại số trên slide so với artifact đã khóa. Những việc này là bước nghiệm thu/thuyết trình, **không phải kết luận rằng code hiện tại chắc chắn không còn lỗi**.

## 12. Đọc tiếp ở đâu khi muốn kiểm chứng một phát biểu?

| Muốn kiểm chứng | Tài liệu/artifact |
|---|---|
| Mục tiêu, dữ liệu, quy ước thiếu dữ liệu | [data contract](data_contract.md), [Phase 1](phase-1-completion.md), [cấu hình](../config/phase1.yaml) |
| Tập ML, metric từng mô hình và từng split | [CSV so sánh mô hình](../reports/p2_model_comparison.csv), [hướng dẫn hiểu A–Z trước đây](huong-dan-hieu-do-an-t08.md) |
| Ba chính sách, top-K, Jaccard, KEV | [kết quả ranking](../reports/p3_ranking_results.md), [artifact ranking](../data/processed/p3_n2/) |
| Sai số AI ảnh hưởng ranking như thế nào | [phân tích riêng trên test](../reports/p3_prediction_rank_impact.md) |
| 15 cặp tài sản và tình trạng hàng đợi | [context-v2](../reports/p3_n2_independent_completion.md), [case Web](cases/p3-web-n1.md), [case Mobile](cases/p3-mobile-n3.md) |
| Cách chạy lại và trình diễn | [runbook](runbook.md), [demo AI](../data/processed/p4_demo_n1/index.html), [demo ưu tiên](../data/processed/p4_demo_n1/demo.html) |
| Nói theo từng slide | [lời dẫn 49 slide](../reports/T08_Thuyet_trinh_3_nguoi_Loi_dan.md), [bàn giao trình bày](../reports/T08_Ban_giao_thuyet_trinh_3_nguoi.md) |

**Cách tự ôn hiệu quả:** kể được câu chuyện ở mục 1 mà không nhìn tài liệu; giải thích đúng bốn mẫu số ở mục 5; tự đọc một vector và một hàng top-50; mở demo chỉ ra một ví dụ AI sai và một cặp tài sản cần review; cuối cùng tập trả lời câu hỏi ở mục 10 bằng lời của mình.
