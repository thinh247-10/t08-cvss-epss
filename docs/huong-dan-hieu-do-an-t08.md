# Hiểu đồ án T08 từ đầu đến cuối

**Câu hỏi xuyên suốt:** Nếu hôm nay nhóm kỹ thuật chỉ có thể xử lý một số lỗ hổng, làm sao chọn việc cần làm trước và giải thích được lựa chọn đó?

Hãy đọc mục 1–4 để hiểu đề bài và dữ liệu. Mục 5–8 giải thích thí nghiệm và kết quả. Đến mục 9, hãy mở hai trang demo và tự kể lại một trường hợp. Cuối bài có câu hỏi để bạn tự kiểm tra.

## 1. Bắt đầu từ một tình huống dễ hình dung

Giả sử bạn phụ trách hệ thống cho một cửa hàng trực tuyến. Hệ thống có website bán hàng, dịch vụ xử lý dữ liệu, công cụ quản trị và ứng dụng điện thoại. Sáng nay bạn nhận hai thông báo bảo mật.

- Lỗi thứ nhất có điểm nghiêm trọng rất cao. Bạn chưa biết cửa hàng có dùng thư viện bị lỗi hay không.
- Lỗi thứ hai có điểm thấp hơn. Bạn biết website đang chạy đúng phiên bản bị ảnh hưởng và đã có bằng chứng lỗi này bị khai thác ngoài thực tế.

Bạn có hai việc làm được ngay: giao một người kiểm kê thư viện ở trường hợp thứ nhất và giao người phụ trách website chuẩn bị bản vá ở trường hợp thứ hai. Việc kiểm kê cũng cần ưu tiên, dù chưa thể lên lịch vá. Đây là ví dụ minh họa. Nhóm kiểm tra lập luận trên bằng dữ liệu CVE công khai và một danh sách tài sản giả định.

**Lỗ hổng** là điểm yếu có thể ảnh hưởng đến an toàn của hệ thống. **Khai thác** là tận dụng điểm yếu đó. **Bản vá** là thay đổi nhằm khắc phục lỗi, thường được phân phối qua một phiên bản cập nhật. **Tài sản** là đối tượng cụ thể mình quản lý, chẳng hạn ứng dụng iOS hay máy chủ quản trị. Một thư viện có lỗi có thể xuất hiện ở nhiều tài sản, với hậu quả khác nhau.

## 2. Đọc được bốn chữ viết tắt quan trọng nhất

| Thuật ngữ | Câu hỏi nó trả lời | Cách đọc |
|---|---|---|
| **CVE** | Ta đang nói đến lỗ hổng nào? | Ví dụ `CVE-2023-22626` là mã định danh. Nhóm dùng mã này để nối thông tin từ nhiều nguồn về cùng một lỗi. |
| **CVSS 3.1 Base** | Xét các điều kiện kỹ thuật và hậu quả nếu khai thác thành công, lỗ hổng nghiêm trọng đến đâu? | Điểm từ 0 đến 10. Điểm 9,0 thể hiện mức nghiêm trọng theo thang CVSS. Không thể đổi nó thành xác suất 90%. |
| **EPSS** | Vào ngày chấm điểm, khả năng lỗ hổng sẽ có hoạt động khai thác ngoài thực tế trong 30 ngày tới được ước lượng là bao nhiêu? | EPSS 0,10 nghĩa là ước lượng 10%. Nếu thấy thêm *percentile*, đó là vị trí tương đối so với những CVE khác. EPSS không cho ta xác suất riêng của máy chủ cửa hàng. |
| **KEV** | Tại thời điểm lấy danh mục, CISA đã ghi nhận CVE này thuộc danh sách lỗ hổng có bằng chứng khai thác thực tế chưa? | Có trong KEV là một tín hiệu cần chú ý. Vắng mặt trong danh mục vẫn để ngỏ khả năng lỗ hổng từng bị khai thác. |

Một cách tự nhớ: **CVE cho biết tên lỗi; CVSS cho biết mức nghiêm trọng; EPSS ước lượng khả năng; KEV cung cấp bằng chứng đã biết.** Muốn quyết định vá ở đâu, bạn cần thêm danh sách sản phẩm, phiên bản, mức phơi lộ và vai trò của từng tài sản.

## 3. Nhìn toàn bộ đồ án trước khi đi vào AI

```text
NVD: mô tả và nhãn CVSS      FIRST: EPSS theo ngày      CISA: danh mục KEV
            └──────────────────── nối bằng CVE ID ───────────────────┘
                                      │
                 ┌────────────────────┴────────────────────┐
                 │                                         │
       Mô tả tiếng Anh + nhãn để học           CVSS quan sát + EPSS + KEV
                 │                                         │
       Huấn luyện và kiểm tra AI                  So sánh ba bảng xếp hạng
                 │                                         │
       Mô tả → 8 nhãn dự đoán                  Đối chiếu một số CVE với
             → điểm Base dự đoán                tài sản, phiên bản, bối cảnh
                                                           │
                                               Đề xuất vá hoặc xác minh
```

Đồ án trả lời bốn câu hỏi nghiên cứu. **RQ1** hỏi AI đọc mô tả chính xác đến đâu. **RQ2** hỏi ba cách xếp hạng chọn trùng nhau những CVE nào. **RQ3** hỏi hậu quả thay đổi ra sao khi biết tài sản cụ thể. **RQ4** hỏi nên giao việc gì cho đội vận hành. Nếu bỏ AI ra, nhóm vẫn so sánh thứ tự vá được vì bảng xếp hạng chính dùng **CVSS quan sát** từ dữ liệu nguồn. Điều này cũng giúp nhóm đo riêng sai số của AI.

## 4. Nhóm lấy dữ liệu thế nào, và vì sao có nhiều con số?

Nhóm lấy CVE được công bố trong hai năm 2023–2024. NVD cung cấp mô tả và thông tin CVSS. Bộ thu thập đọc từng trang, lưu bản gốc rồi trích thành bảng. Một CVE có thể có nhiều phiên bản CVSS hoặc nhiều nguồn chấm. Nhóm chọn vector 3.1 theo chính sách nguồn, ghi lại nguồn được chọn và giữ dữ liệu gốc để đối chiếu. Ngày công bố quyết định CVE thuộc giai đoạn nào, nên mã bắt đầu bằng một năm cũ vẫn có thể xuất hiện trong tập.

Nhóm nối EPSS ngày **29/09/2026** và danh mục KEV phát hành **30/09/2026**, tải ngày **01/10/2026**. Một bộ dữ liệu gắn với các thời điểm cố định như vậy gọi là **snapshot**. Nếu điểm EPSS bị thiếu, nhóm giữ giá trị thiếu. Gán số 0 sẽ biến “chưa có điểm” thành “mô hình ước lượng xác suất bằng 0”. Vì tín hiệu khai thác lấy sau giai đoạn công bố CVE, kết quả mô tả ưu tiên ở snapshot năm 2026. Không thể dùng nó để nói nhóm đã dự báo đúng tình hình năm 2023.

| Tập | Quy mô | Dùng vào việc gì? |
|---|---:|---|
| Bảng tổng | 71.653 CVE | Lưu các bản ghi đã thu được, kể cả bản bị từ chối hoặc thiếu thông tin. |
| Tập học máy | 67.242 CVE | Đủ điều kiện học từ mô tả và nhãn, sau xử lý mô tả trùng hoặc gần trùng. Miền rộng giúp mô hình có thêm ví dụ cho các nhãn ít gặp. |
| Tập xếp hạng | 396 CVE | Cùng phạm vi và đủ tín hiệu để so sánh công bằng. Gồm 388 Web và 8 Mobile; có 3 CVE thuộc KEV. |
| Bảng bối cảnh | 15 **cặp CVE–tài sản** | Dùng để xem xét phiên bản, tính điểm môi trường và phân công xử lý. Cùng một CVE có thể xuất hiện ở hai dòng ứng với hai tài sản. |

**Ví dụ về cách lọc:** một lỗi truy cập được qua mạng có thể thuộc phần mềm hoàn toàn khác website. Nhóm kiểm tra sản phẩm bị ảnh hưởng và vai trò Web/Mobile. Một dịch vụ máy chủ phục vụ ứng dụng điện thoại cũng khác với thư viện chạy trực tiếp trên điện thoại. [Số liệu và điều kiện chọn tập](phase-1-completion.md) · [Cấu hình chia dữ liệu](../config/phase1.yaml)

## 5. AI học và dự đoán cái gì?

### 5.1. Hiểu vector trước

**Vector CVSS** ở đây là chuỗi ghi tám lựa chọn kỹ thuật. Ví dụ `CVSS:3.1/AV:N/AC:L/PR:N/UI:N/S:U/C:N/I:H/A:H` là vector **dự đoán** trong một mẫu demo. Tách chuỗi theo dấu gạch chéo để đọc từng cặp.

| Mã | Câu hỏi | Trong ví dụ |
|---|---|---|
| AV | Lỗ hổng có thể được tiếp cận qua đường nào? | N = qua mạng |
| AC | Khai thác cần vượt qua điều kiện kỹ thuật đặc biệt đến mức nào? | L = độ phức tạp thấp |
| PR | Trước đó người khai thác phải có quyền gì? | N = không cần đặc quyền |
| UI | Có cần người dùng khác thực hiện thao tác không? | N = không cần |
| S | Tác động có vượt ranh giới thẩm quyền bảo mật của thành phần lỗi không? | U = phạm vi không đổi |
| C | Bí mật dữ liệu bị ảnh hưởng đến đâu? | N = không có tác động được dự đoán |
| I | Tính toàn vẹn, tức khả năng giữ dữ liệu đúng và tránh sửa trái phép, bị ảnh hưởng đến đâu? | H = cao |
| A | Tính sẵn sàng, tức khả năng tiếp tục cung cấp dịch vụ, bị ảnh hưởng đến đâu? | H = cao |

Chữ N phụ thuộc vị trí của nó: trong `AV:N` là *Network*, trong `PR:N` là *None*. Khi có đủ tám lựa chọn, công thức chuẩn CVSS 3.1 cho một điểm Base. AI đoán các lựa chọn; bước tính điểm sau đó có quy tắc cố định.

### 5.2. Học từ những ví dụ có đáp án

Mỗi ví dụ huấn luyện có hai phần: **đầu vào** là mô tả tiếng Anh, **đáp án** là tám nhãn trong vector quan sát. Mô hình học mối liên hệ giữa văn bản và nhãn. Khi dự đoán cho một mô tả mới, chỉ phần mô tả được đưa vào. Nhóm che chuỗi vector và điểm CVSS ghi trực tiếp trong văn bản khi tiền xử lý baseline để tránh lộ đáp án. EPSS và KEV được dành cho bài toán xếp hạng.

| Mô hình | Hiểu từ con số 0 |
|---|---|
| Dummy | Với mỗi thành phần, luôn đoán nhãn phổ biến nhất trong tập học. Đây là mốc để biết việc đọc văn bản mang lại thêm giá trị bao nhiêu. |
| TF‑IDF + hồi quy logistic | TF‑IDF đổi từ và cụm từ thành các số, xét cả tần suất trong mô tả và mức phổ biến trong kho văn bản. Tám bộ phân loại dùng các số đó để chọn tám nhãn. Đây là mô hình bạn chạy trực tiếp trong web demo. |
| DistilBERT | Mô hình ngôn ngữ đọc các từ trong ngữ cảnh chung. Nhóm dùng một bộ mã hóa và tám đầu ra để dự đoán tám thành phần. Đây là mô hình đối chiếu trong thí nghiệm. |

### 5.3. Nhóm kiểm tra như thế nào?

Hãy hình dung **train** là bài học có đáp án, **validation** là bài luyện để chọn cấu hình, **test** là bài kiểm tra cuối. Nhóm chia theo ngày công bố: năm 2023 để học (**28.815** mẫu), nửa đầu năm 2024 để chọn cấu hình (**19.606**), nửa cuối năm 2024 để kiểm tra (**18.821**). Nhóm xử lý mô tả trùng giữa các giai đoạn. Một số sản phẩm vẫn xuất hiện qua nhiều giai đoạn, nên phép thử chưa trả lời mô hình hoạt động tốt thế nào trên một sản phẩm hoàn toàn mới.

**Ba cách đọc kết quả:** *macro-F1* kết hợp độ chính xác và khả năng tìm đủ từng lớp, cho mỗi lớp trọng số như nhau rồi ở đây lấy trung bình qua tám thành phần. *Exact vector* yêu cầu đúng cả tám, sai một thành phần là cả vector trượt. *MAE* là số điểm Base lệch tuyệt đối trung bình; càng nhỏ càng tốt.

| Mô hình | Macro-F1 trên 18.821 mẫu test | Đúng cả vector trên 108 mẫu test thuộc phạm vi | MAE trên cùng 108 mẫu |
|---|---:|---:|---:|
| Dummy | 0,298 | 8,3% | 3,26 điểm |
| TF‑IDF | 0,752 | 35,2% (38/108) | 1,75 điểm |
| DistilBERT | 0,732 | 27,8% (30/108) | 1,51 điểm |

TF‑IDF đúng trọn vector nhiều lần hơn trên 108 mẫu này. DistilBERT có sai số điểm trung bình nhỏ hơn trên cùng tập. Hai điều có thể cùng đúng vì hai vector khác nhau vẫn có thể cho điểm gần nhau. 108 mẫu đó đều là Web; cả 8 CVE Mobile nằm trong train. Nhóm có case Mobile để phân tích bảo mật nhưng chưa có phép đo chất lượng AI riêng trên Mobile chưa gặp. [Bảng kết quả theo tập và mô hình](../reports/p2_model_comparison.csv)

**Tự đọc một lỗi của AI:** với `CVE-2023-38709`, dữ liệu nguồn ghi tác động C/I/A là L/L/L. TF‑IDF dự đoán N/H/H. Năm thành phần đầu khớp nhưng điểm tăng từ **7,3 lên 9,1**, lệch **1,8 điểm**. Khi bảo vệ, chính ví dụ đoán sai này cho thấy vì sao chuyên viên cần kiểm tra lại tác động trước khi dùng kết quả.

## 6. Nếu chỉ có nguồn lực xử lý 50 lỗi, ba cách chọn khác nhau ra sao?

Nhóm đặt cùng **396 mã CVE** lên ba danh sách rồi lấy 50 vị trí đầu. CVSS-first ưu tiên điểm Base quan sát cao; EPSS-first ưu tiên xác suất cao; KEV-first đưa các CVE thuộc KEV lên trước, sau đó xét EPSS, CVSS và mã CVE để phá hòa. KEV-first là chính sách xếp hàng của nhóm. Danh mục KEV tự nó chỉ cho biết một CVE có được liệt kê hay chưa.

- **CVSS và EPSS có 10 CVE chung trong hai top‑50.** Nghĩa là nếu đổi cách chọn, bạn giữ lại 10 và thay 40 trong 50 vị trí xét theo thành viên. Có 90 mã khác nhau trong hợp hai danh sách, vì 50 + 50 − 10 = 90. Hệ số **Jaccard = 10/90 ≈ 0,111**. Tỉ lệ giữ lại 10/50 = 20% trả lời một câu hỏi khác.
- **Trong ba CVE đã biết thuộc KEV**, top‑50 CVSS chứa 1, top‑50 EPSS chứa cả 3. Ba CVE đó cũng đứng đầu theo EPSS ở snapshot này, nên top‑50 EPSS-first và KEV-first trùng cả thứ tự. Lấy chính KEV để đánh giá khả năng “tìm KEV” của KEV-first sẽ là lập luận vòng tròn.
- **Hòa điểm làm thay đổi cách diễn giải.** Có 28 CVE cùng CVSS 9,8. Khi chọn 10 hay 20 trong cụm này, quy tắc theo mã CVE quyết định ai lọt vào. Hạng 1 và hạng 11 có thể có cùng mức nghiêm trọng kỹ thuật.

**Kết luận được phép rút ra:** với tập và ngày lấy dữ liệu này, ưu tiên theo mức nghiêm trọng và theo khả năng khai thác dẫn đến hai danh sách khá khác nhau. Chỉ có ba CVE thuộc KEV trong tập nên chưa đủ căn cứ để tuyên bố chính sách nào luôn hiệu quả nhất. [Kết quả xếp hạng](../reports/p3_ranking_results.md)

## 7. Từ một dòng CVE đến một quyết định cho tài sản

**CVSS Environmental** cho phép điều chỉnh việc đánh giá theo môi trường của tài sản. Chẳng hạn, CR biểu thị yêu cầu bảo mật thông tin, IR biểu thị yêu cầu toàn vẹn, AR biểu thị yêu cầu sẵn sàng. Đặt CR cao có ý nghĩa khi lỗi thực sự tác động đến tính bí mật. Tổ chức, tài sản và các yêu cầu này trong đồ án là giả định được ghi rõ.

**Đi theo một CVE từ đầu đến cuối — PgHero.** Mã `CVE-2023-22626` có Base **7,5**. Trên tài sản quản trị **ADMIN-01**, nhóm giả định đang dùng PgHero **3.0.1**, nằm trong dải phiên bản bị ảnh hưởng. Dữ liệu nhạy cảm và yêu cầu giữ bí mật cao làm điểm Environmental lên **9,3**. Tài sản nằm trong mạng nội bộ. Khi chính sách ưu tiên mức phơi lộ trước, cặp này đứng **8/8** trong hàng vá; khi ưu tiên điểm Environmental trước mức phơi lộ, nó lên **2/8**. CVE, phiên bản và điểm đều giữ nguyên; điều thay đổi là mục tiêu ưu tiên của người ra quyết định.

Giờ lấy **cùng CVE** nhưng xét trên **API-02**. Nhóm chưa có bằng chứng tài sản cài PgHero. Hành động hợp lý là giao kiểm kê sản phẩm và phiên bản. Điểm môi trường và hạng được để trống. Gán 0 sẽ khiến người đọc lầm tưởng có bằng chứng an toàn. [Case Web](cases/p3-web-n1.md)

**Một tình huống Mobile:** `CVE-2023-41387` gắn với ứng dụng iOS giả định dùng `flutter_downloader` 1.11.1. Base **9,1**, Environmental **9,8**. Nhóm giao người phụ trách Mobile kiểm tra thư viện trong bản build và đường dữ liệu đi vào thành phần bị ảnh hưởng. Vì chính sách chưa có quy tắc xếp số phù hợp cho ứng dụng chạy trên thiết bị người dùng, cặp này thuộc diện **cần xem xét**. Điểm cao và trạng thái chờ xác minh có thể cùng tồn tại. [Case Mobile](cases/p3-mobile-n3.md)

**Tổng kết hàng đợi:** trong 15 cặp có 10 cặp đủ điều kiện tính Environmental. Có 8 cặp vào hàng vá và 7 cặp cần xem xét, gồm 5 cặp chưa đủ căn cứ xác định ảnh hưởng và 2 cặp phía thiết bị người dùng. Đó là lý do “10 cặp có điểm” và “8 cặp được xếp hạng vá” đều đúng. [Kết quả theo tài sản](../reports/p3_context_results.md)

## 8. Sau khi xếp hạng, con người còn làm gì?

1. **Xác minh** sản phẩm và phiên bản trong bản đang vận hành, điều kiện bị ảnh hưởng, mức phơi lộ và người phụ trách.
2. **Chuẩn bị thay đổi** bằng cách chọn bản sửa phù hợp, thử ở môi trường thử nghiệm và chuẩn bị phương án khôi phục.
3. **Triển khai và kiểm tra** phiên bản thực tế sau cập nhật, chức năng chính và kết quả xử lý. Ghi bằng chứng trước khi đóng việc.
4. **Nếu thiếu dữ kiện hoặc phải hoãn**, ghi rõ ai chịu trách nhiệm, cần thu thập gì, biện pháp tạm thời và thời điểm xem lại.

Đồ án minh họa quy trình này trên tổ chức giả định. Số liệu xếp hạng không đo được nhóm đã ngăn bao nhiêu cuộc tấn công hoặc tiết kiệm bao nhiêu giờ vá trong vận hành thật. [Quy trình xử lý bản vá](04-patch-playbook.md)

## 9. Tự chạy demo và giải thích những gì bạn thấy

| Thao tác | Điều nên quan sát | Câu có thể nói khi thuyết trình |
|---|---|---|
| Mở [trang dự đoán](../data/processed/p4_demo_n1/index.html), chọn `CVE-2023-38709`, chạy dự đoán. | Đọc tám nhãn, so 9,1 với 7,3. | “Đây là suy luận TF‑IDF thực hiện ngay trong trình duyệt. Điểm nguồn bên cạnh giúp mình nhìn thấy sai số.” |
| Chọn nhập mô tả riêng, nhập mô tả lỗ hổng bằng tiếng Anh rồi chạy. | Vẫn có vector và điểm dự đoán, nhưng không có đáp án quan sát để đối chiếu. | “Mô hình đưa ra ước lượng. Với văn bản tự nhập, mình chưa thể tuyên bố kết quả đúng.” |
| Mở [demo ưu tiên vá](../data/processed/p4_demo_n1/demo.html), chọn phần top‑50. | Tìm số CVE trùng, rồi đọc mẫu số của Jaccard. | “Hai chính sách cùng chọn 50 CVE từ một tập 396, nhưng chỉ giữ chung 10 CVE.” |
| Mở phần PgHero rồi đến phần Mobile. | Tìm tài sản, phiên bản, điểm môi trường, hạng và lý do cần xác minh. | “Bước cuối là giao một hành động có người chịu trách nhiệm. Điểm số một mình chưa cho biết phải làm gì trên tài sản nào.” |

Trang ưu tiên vá trình bày **kết quả đã lưu** của notebook. Trang dự đoán có nút chạy **TF‑IDF trực tiếp**; DistilBERT nằm trong phần đánh giá mô hình của đồ án. Hai trang HTML đặt cạnh nhau để dùng offline. Nếu cần tái chạy qua Python và kiểm tra phiên bản, dùng [runbook](runbook.md).

## 10. Gắn từng phần với repo và bộ slide

| Muốn hiểu phần nào | Tìm ở đâu | Slide trong bộ 38 trang |
|---|---|---|
| Đề bài, khái niệm, bốn câu hỏi | [Câu hỏi nghiên cứu](01-research-questions.md), [các thang điểm](02-scoring-systems.md) | 1–6 |
| Thu thập, chuẩn hóa, chia tập | `src/collect/`, [quy ước dữ liệu](data_contract.md), [cấu hình Phase 1](../config/phase1.yaml) | 7–10 |
| Học từ mô tả và đo sai số | `src/model/`, [bảng so sánh](../reports/p2_model_comparison.csv) | 11–15 |
| So sánh thứ hạng và các trường hợp bất đồng | `src/analysis/`, [kết quả xếp hạng](../reports/p3_ranking_results.md) | 16–20 |
| Tài sản, hàng đợi và cách xử lý | `src/environmental/`, [phân tích case](analysis-results.md) | 21–26 |
| Demo, tái lập, kết luận và phụ lục | [Runbook](runbook.md), [slide PowerPoint](../reports/T08-Bao-cao-38-slide-xanh-duong.pptx) | 27–38 |

**Các phase theo thứ tự công việc:** Phase 0 chốt phạm vi và quy ước; Phase 1 tạo bộ dữ liệu; Phase 2 huấn luyện và đánh giá mô hình; Phase 3 so sánh xếp hạng và xét tài sản; Phase 4 tích hợp demo; Phase 5 tổng hợp báo cáo và bảo vệ. *Tái lập* nghĩa là người khác dùng đúng phiên bản mã, dữ liệu và hướng dẫn để đối chiếu kết quả. SHA‑256 là dấu kiểm tra giúp xác nhận họ nhận đúng nội dung tệp.

## 11. Năm câu tự kiểm trước khi bảo vệ

1. **EPSS 0,10 và CVSS 9,0 có mâu thuẫn không?** Không. Một số ước lượng khả năng khai thác trong một khoảng thời gian; số kia đánh giá mức nghiêm trọng kỹ thuật.
2. **Vì sao tập học có 67.242 CVE mà bảng xếp hạng chỉ có 396?** Mô hình cần nhiều mô tả có nhãn để học. Phân tích xếp hạng chỉ so sánh các CVE thuộc phạm vi Web/Mobile đã chọn và đủ tín hiệu.
3. **Vì sao 10 mã chung lại ra cả 20% lẫn 0,111?** Chia cho 50 thì biết phần danh sách được giữ lại. Chia cho 90 mã trong hợp hai danh sách thì được Jaccard.
4. **CVE đang được xem xét có thể vẫn nguy hiểm không?** Có. Trạng thái này yêu cầu bổ sung chứng cứ hoặc quyết định của người phụ trách, ví dụ trường hợp Mobile có Environmental 9,8.
5. **Nếu chỉ được trình bày một kết quả, bạn chọn gì?** Hãy chọn PgHero: cùng một lỗi nhưng trên ADMIN-01 có đủ căn cứ đề xuất vá, còn API-02 phải kiểm kê trước. Rồi dùng số liệu top‑50 để cho thấy vấn đề cũng xuất hiện ở quy mô danh sách.

**Một đoạn để tự kể lại:** “Nhóm em nghiên cứu cách ưu tiên vá khi nhân lực có hạn. Trước hết, nhóm thử đọc mô tả CVE bằng AI để ước lượng tám thành phần CVSS và đo sai số so với nhãn nguồn. Sau đó, trên cùng 396 CVE Web/Mobile, nhóm so sánh thứ tự theo mức nghiêm trọng, xác suất khai thác và bằng chứng khai thác đã biết. Hai top‑50 CVSS và EPSS chỉ giao nhau 10 mã. Khi đưa vào tài sản giả định, nhóm còn kiểm tra phiên bản, mức phơi lộ và tầm quan trọng của tài sản để quyết định vá hay xác minh thêm.”
