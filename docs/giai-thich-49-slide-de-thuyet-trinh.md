# T08 — Giải thích dễ hiểu từng slide và lời nói gợi ý

Tài liệu này đi theo [bộ PowerPoint 49 slide](../reports/T08_Thuyet_trinh_3_thanh_vien.pptx) hiện có trong repo. Đây là **bản để hiểu và tập nói**, không phải văn bản bắt buộc phải đọc nguyên xi. Mỗi slide có ba phần: **hiểu slide**, **có thể nói**, và **nhớ khi trình bày**. Bạn có thể thay câu chữ cho hợp giọng mình, nhưng giữ đúng số liệu, phạm vi và giới hạn.

Nếu chưa quen các thuật ngữ, đọc [sổ tay tổng quan](tong-hop-do-an-va-kich-ban-thuyet-trinh.md) trước. Khi cần đối chiếu đúng nguồn của một slide, xem [lời dẫn và nguồn chi tiết](../reports/T08_Thuyet_trinh_3_nguoi_Loi_dan.md). Phân vai nói hiện tại: **người 1: slide 1–12**, **người 2: slide 13–26**, **người 3: slide 27–49**. Đây là phân vai thuyết trình, không phải khẳng định ai viết phần code nào.

## Phần 1 — Bài toán và dữ liệu (người 1, slide 1–12)

### Slide 1. CVSS vs EPSS

**Hiểu slide:** Đây là lời hứa của toàn bài: nhóm vừa thử dự đoán mức nghiêm trọng từ mô tả CVE, vừa hỏi liệu điểm nghiêm trọng có đủ để chọn thứ tự vá hay không. Hai việc liên quan nhưng không phải một. Mô hình AI dự đoán vector CVSS; phép so sánh ưu tiên dùng CVSS quan sát, EPSS, KEV và bối cảnh tài sản.

**Có thể nói:** “Chào thầy cô, nhóm em làm đề tài T08 về dự đoán CVSS và ưu tiên vá lỗ hổng. Một lỗ hổng điểm rất cao có thể gây hậu quả lớn, nhưng chưa chắc là việc đầu tiên đội vận hành phải làm. Hôm nay nhóm em đi từ dữ liệu, qua mô hình AI, rồi đến cách chọn việc vá trên tài sản cụ thể.”

**Nhớ khi trình bày:** Nêu rõ nhóm phân tích dữ liệu công khai và hệ thống **giả định**; không khai thác CVE hay thử tấn công.

### Slide 2. Nguồn lực vá có hạn: chọn lỗi nào trước?

**Hiểu slide:** Hãy hình dung một danh sách dài nhưng chỉ có nguồn lực xem 50 mục. CVSS cao nói về mức nghiêm trọng theo thang điểm, chưa trả lời tổ chức có dùng sản phẩm đó, lỗi có tín hiệu khai thác hay tài sản có đang phơi lộ. Con số 50 là **ngân sách giả định để so sánh**, không phải số bản vá nhóm đã làm.

**Có thể nói:** “Nếu em chỉ đủ thời gian xử lý 50 trong vài trăm CVE, em cần một cách chọn. Xếp CVSS từ cao xuống là bước đầu dễ hiểu. Nhưng nếu lỗi đứng đầu ảnh hưởng sản phẩm mình không dùng, còn lỗi đứng thấp hơn lại đang có tín hiệu khai thác trên hệ thống của mình, thứ tự đó cần xem lại. Đó là bài toán của đồ án.”

**Nhớ khi trình bày:** Đừng nói “CVSS sai”. CVSS trả lời một câu hỏi khác với câu hỏi ưu tiên vá.

### Slide 3. Ba phần của bài trình bày

**Hiểu slide:** Slide này là bản đồ để người nghe biết mình đang ở đâu. Phần 1 nói về **nguồn và chất lượng dữ liệu**. Phần 2 nói về **AI học từ mô tả và sai số dự đoán**. Phần 3 nói về **ba chính sách xếp hạng và quyết định theo tài sản**.

**Có thể nói:** “Bài của nhóm em có ba chặng. Đầu tiên em trình bày dữ liệu đến từ đâu và vì sao phải lọc. Sau đó bạn thứ hai giải thích mô hình đọc mô tả CVE như thế nào. Cuối cùng bạn thứ ba so sánh thứ tự vá theo CVSS, EPSS, KEV rồi đưa vào tình huống tài sản cụ thể. Như vậy mình đi từ một mã CVE đến một việc có thể giao cho người xử lý.”

**Nhớ khi trình bày:** Mục tiêu cuối không chỉ là có mô hình, mà là **giải thích được quyết định**.

### Slide 4. NVD, EPSS và KEV cung cấp ba loại tín hiệu

**Hiểu slide:** NVD là nơi nhóm lấy mô tả CVE và nhãn CVSS. EPSS là ước lượng xác suất có hoạt động khai thác trong 30 ngày tới tại một ngày snapshot. KEV là catalog CISA về lỗ hổng đã được ghi nhận khai thác. Mỗi nguồn cung cấp một loại thông tin; không thể quy đổi đơn giản ba loại thành một “điểm đúng duy nhất”.

**Có thể nói:** “CVE là mã để nhận diện cùng một lỗ hổng. Từ NVD, nhóm em lấy mô tả và điểm CVSS; từ FIRST, nhóm lấy EPSS theo ngày; từ CISA, nhóm kiểm tra CVE có thuộc KEV hay không. Nói ngắn gọn, CVSS giúp hiểu mức nghiêm trọng, EPSS ước lượng khả năng khai thác, còn KEV là bằng chứng đã được đưa vào danh mục.”

**Nhớ khi trình bày:** Vắng mặt trong KEV **không** chứng minh CVE an toàn.

### Slide 5. Một CVE có cả mô tả, nhãn và nguồn

**Hiểu slide:** Một dòng CVE chứa nhiều trường. Mô tả tiếng Anh là **đầu vào** của AI. Vector CVSS là **nhãn quan sát** để mô hình học và để kiểm tra dự đoán. Ngày công bố dùng chia tập theo thời gian. Nguồn chấm CVSS phải được lưu vì một CVE có thể có nhiều bản ghi/nguồn. Ví dụ Apache trong slide sẽ quay lại ở phần mô hình dự đoán sai.

**Có thể nói:** “Đây là cấu trúc một bản ghi cụ thể. Nếu chỉ giữ mỗi con số CVSS, nhóm sẽ không còn dữ liệu để huấn luyện hoặc truy nguồn. Vì vậy nhóm giữ mô tả, vector, ngày công bố và cả nguồn chấm. Lúc AI dự đoán, nó chỉ đọc phần mô tả; nhãn quan sát được để riêng làm đáp án kiểm tra.”

**Nhớ khi trình bày:** Không giới thiệu vector do AI sinh như thể nó là nhãn nguồn.

### Slide 6. Lưu dữ liệu gốc trước khi tạo tập phân tích

**Hiểu slide:** Pipeline có nhiều lớp: phản hồi JSON gốc, bảng chuẩn hóa, metadata ghi phiên bản/thời điểm/checksum. Lưu gốc giúp kiểm tra nếu một trường bị trích sai. Sau khi nối dữ liệu bằng CVE ID, nhóm mới tạo những tập con khác nhau cho ML và ranking. Một dòng thiếu EPSS vẫn được giữ trong master, chỉ có thể không đủ điều kiện vào một phép so sánh nhất định.

**Có thể nói:** “Nhóm em không tải dữ liệu rồi chỉ giữ một file CSV cuối. Trước tiên nhóm lưu phản hồi gốc, sau đó chuẩn hóa và lưu thông tin để biết lần chạy nào tạo ra bảng nào. Cách này giúp người khác lần ngược về dữ liệu nguồn. Từ bảng chung, nhóm mới lọc riêng tập học máy và tập xếp hạng, vì hai bài toán đòi hỏi điều kiện đầu vào khác nhau.”

**Nhớ khi trình bày:** Số lượng của tập ML và tập ranking không cần bằng nhau.

### Slide 7. Ngày công bố khác ngày snapshot

**Hiểu slide:** CVE được chọn theo ngày công bố trong **2023–2024**, còn EPSS dùng bản chụp **29/09/2026** và KEV dùng catalog phát hành **30/09/2026**. Vì vậy nhóm đang hỏi: “Tại snapshot 2026, các CVE cũ sẽ được xếp hạng khác nhau ra sao?” Nhóm **không** chứng minh đã dự đoán đúng việc khai thác vào năm 2023.

**Có thể nói:** “Đây là một điểm rất dễ hiểu nhầm. Một CVE công bố năm 2023 mà em gắn điểm EPSS của tháng 9/2026 thì điểm đó phản ánh góc nhìn năm 2026. Bài của nhóm là phân tích hồi cứu tại một snapshot cố định. Muốn đánh giá dự báo lịch sử, em phải dùng EPSS và thông tin khai thác đúng ở thời điểm lịch sử đó.”

**Nhớ khi trình bày:** Ngày trong **mã CVE** cũng không thay thế ngày **công bố** của bản ghi.

### Slide 8. Dữ liệu thu được chưa đầy đủ như nhau

**Hiểu slide:** Master có **71.653 CVE duy nhất**. Có **2.884 Rejected**, **3.741 thiếu vector CVSS 3.1 dùng được**, và **2.884 thiếu EPSS**. Đây là các điều kiện có thể **chồng lấn**; trùng số 2.884 không chứng minh trùng CVE. Nhóm giữ giá trị thiếu là `null` thay vì đổi thành 0, vì “không có thông tin” khác “ước lượng bằng không”.

**Có thể nói:** “Không phải dòng nào tải về cũng sẵn sàng cho mọi phép phân tích. Có CVE đã bị từ chối, có dòng thiếu vector cần cho AI, có dòng không có EPSS ở snapshot này. Nhóm ghi lại từng loại thiếu riêng. Nếu em tự điền EPSS bằng 0, người xem sẽ tưởng mô hình đã đánh giá lỗi này rất ít khả năng khai thác, trong khi thực ra dữ liệu đang thiếu.”

**Nhớ khi trình bày:** Không cộng 2.884 và 3.741 rồi trừ khỏi master để suy ra tập ML.

### Slide 9. Phạm vi Web/mobile cần bằng chứng riêng

**Hiểu slide:** Đề tài quan tâm Web và Mobile. Nhóm xác nhận phạm vi dựa vào sản phẩm và thành phần bị ảnh hưởng, không dựa vào chữ `AV:N`. Cohort xếp hạng có **396 CVE**, gồm **388 Web và 8 Mobile**. Số Mobile rất nhỏ, nên phần Mobile chủ yếu là case phân tích bối cảnh; chưa đủ để nói mô hình tổng quát tốt cho ứng dụng điện thoại.

**Có thể nói:** “Một lỗi đi qua mạng chưa chắc là lỗi Web. Nó có thể thuộc dịch vụ khác. Ngược lại, máy chủ phục vụ một app Mobile không giống lỗi ở thư viện chạy trên điện thoại. Nhóm em phải đọc sản phẩm và bằng chứng đi kèm mới đưa CVE vào phạm vi. Sau lọc, tập ranking có 396 mã; trong đó chỉ 8 Mobile, nên nhóm sẽ nói rất rõ giới hạn này.”

**Nhớ khi trình bày:** Các CVE chưa xác nhận phạm vi không đồng nghĩa chắc chắn **ngoài** Web/Mobile.

### Slide 10. Train, validation và test có vai trò khác nhau

**Hiểu slide:** Tập ML cuối có **67.242 mẫu**, chia theo ngày công bố: train 2023 **28.815**, validation nửa đầu 2024 **19.606**, test nửa cuối 2024 **18.821**. Train để học; validation để chọn thiết lập; test để báo chất lượng cuối. Các bước học từ dữ liệu, như từ vựng TF-IDF, chỉ được fit trên train.

**Có thể nói:** “Có thể hình dung train là bài học có đáp án, validation là bài luyện để chọn cách học, còn test là bài kiểm tra sau cùng. Nhóm chia theo thời gian công bố, để mô hình học từ phần sớm rồi kiểm tra ở phần muộn. Nếu em nhìn test rồi điều chỉnh mô hình liên tục theo test, kết quả cuối sẽ không còn là một phép kiểm tra trung thực nữa.”

**Nhớ khi trình bày:** Split dựa vào ngày công bố, không dựa vào bốn chữ số trong mã CVE.

### Slide 11. Giảm rò rỉ để mô hình không chép đáp án

**Hiểu slide:** Nếu mô tả chứa trực tiếp `CVSS:3.1/...` hoặc điểm số, mô hình có thể “đọc đáp án” thay vì hiểu câu mô tả. Nhóm che chuỗi như vậy trong tiền xử lý baseline và xử lý mô tả trùng/gần trùng giữa các split. Tuy nhiên [kiểm toán dữ liệu](../reports/data_quality.md) còn ghi **5.944 nhóm sản phẩm CPE xuyên split**; vì thế thí nghiệm chưa chứng minh mô hình làm tốt với sản phẩm hoàn toàn mới.

**Có thể nói:** “Một phép thử AI chỉ đáng tin khi đáp án không vô tình lọt vào đầu vào. Nhóm che phần vector hoặc điểm số ghi thẳng trong văn bản và kiểm tra trùng lặp mô tả. Nhưng em cũng muốn nói rõ giới hạn: cùng một sản phẩm vẫn có thể xuất hiện ở nhiều thời điểm, nên kết quả hiện nay là kiểm tra theo thời gian, chưa phải bài kiểm tra sản phẩm hoàn toàn lạ.”

**Nhớ khi trình bày:** Nói “đã **giảm** rò rỉ”, không khẳng định đã xóa sạch mọi khả năng rò rỉ.

### Slide 12. Mỗi câu hỏi dùng một tập dữ liệu khác nhau

**Hiểu slide:** Đây là slide giúp người nghe không lẫn mẫu số. **71.653** là master; **67.242** để học máy; **396** để so ba cách ranking; **15 cặp CVE–tài sản** để minh họa quyết định. Phép đánh giá AI trên phạm vi đề tài có **108 mẫu test Web**, không phải 396 mẫu. Các con số không phải những bước trừ liên tiếp trong một phễu đơn giản.

**Có thể nói:** “Nếu thấy đồ án có nhiều con số, mình cần hỏi ngay mỗi con số dùng cho câu hỏi nào. Muốn mô hình học nhiều kiểu mô tả thì cần tập lớn. Muốn so thứ tự vá công bằng thì cần tập nhỏ hơn nhưng có đủ tín hiệu và đúng phạm vi. Còn khi nói quyết định trên tài sản, một dòng là một cặp CVE với tài sản. Phần dữ liệu dừng ở đây; sau đây là cách AI dùng mô tả để dự đoán CVSS.”

**Nhớ khi trình bày:** Đây là câu nối tự nhiên để chuyển sang người 2.

## Phần 2 — Mô hình AI (người 2, slide 13–26)

### Slide 13. AI dự đoán nhãn; công thức tính điểm

**Hiểu slide:** AI **không** phun thẳng ra một điểm 9,1. Nó dự đoán tám giá trị trong vector CVSS 3.1, ví dụ AV, AC, PR và ba tác động C/I/A. Sau đó chương trình dùng công thức CVSS 3.1 để tính Base score. Nếu nhãn sai, điểm tính đúng công thức vẫn có thể lệch. Đây là lý do cần tách **lỗi dự đoán** khỏi **lỗi tính điểm**.

**Có thể nói:** “Đầu vào của nhóm em là mô tả tiếng Anh. Đầu ra mô hình là tám lựa chọn kỹ thuật. Từ tám lựa chọn đó, bộ tính điểm theo quy tắc CVSS cho ra điểm Base. Như vậy, AI làm phần đọc và dự đoán nhãn; bước tính điểm là quy tắc cố định. Khi điểm sai, chúng em kiểm tra xem mô hình đã đoán sai nhãn nào trước.”

**Nhớ khi trình bày:** Vector đúng cú pháp chưa chắc đúng với lỗ hổng thực tế.

### Slide 14. Tám thành phần tạo nên vector CVSS 3.1

**Hiểu slide:** AV hỏi tiếp cận qua đâu; AC hỏi độ phức tạp; PR hỏi quyền cần có; UI hỏi có cần người dùng khác thao tác; S hỏi tác động có vượt ranh giới bảo mật; C/I/A hỏi ảnh hưởng đến bí mật, toàn vẹn, sẵn sàng. Chữ `N` có nghĩa khác nhau theo vị trí: `AV:N` là Network, `PR:N` là None.

**Có thể nói:** “Thay vì nhìn một điểm tổng ngay, em đọc vector thành từng câu hỏi. Bốn ô đầu là điều kiện khai thác, ô Scope là phạm vi tác động, ba ô cuối là hậu quả đối với dữ liệu và dịch vụ. Ví dụ `AV:N` nghĩa là có thể tiếp cận qua mạng, còn `PR:N` nghĩa là không cần đặc quyền sẵn có. Chính tám lựa chọn này mới là thứ mô hình dự đoán.”

**Nhớ khi trình bày:** Trên slide có thể chỉ một vector mẫu; không cần đọc mọi giá trị hợp lệ của chuẩn.

### Slide 15. Mô hình học từ cặp mô tả và nhãn quan sát

**Hiểu slide:** Đây là học có giám sát. Mỗi mẫu có một mô tả tiếng Anh và một vector CVSS quan sát làm đáp án. Mô hình học quan hệ giữa các từ/cụm từ và nhãn; đến khi dự đoán, nó chỉ thấy mô tả. Nhãn NVD/CNA cũng có thể có khác biệt hoặc thiếu bối cảnh, nên đầu ra AI là gợi ý cần kiểm tra, không phải chứng nhận chắc chắn.

**Có thể nói:** “Hãy hình dung em đưa mô hình rất nhiều cặp câu hỏi và đáp án. Câu hỏi là mô tả CVE, đáp án là tám nhãn nguồn. Sau khi học, em đưa một mô tả mới; mô hình phải đoán tám nhãn mà không nhìn đáp án. Cách này giúp kiểm tra nó học được gì từ văn bản, nhưng người dùng vẫn phải kiểm tra lại nếu mô tả không nói rõ tác động.”

**Nhớ khi trình bày:** Không nói CVSS nguồn là “chân lý tuyệt đối”; nó là nhãn tham chiếu của thí nghiệm.

### Slide 16. Ba mô hình có ba vai trò trong thí nghiệm

**Hiểu slide:** Ba mô hình được chọn để trả lời “đọc văn bản có giúp hơn đoán mò không?” và “mô hình ngữ cảnh có tốt hơn baseline nhẹ không?” Dummy không đọc mô tả; TF-IDF + Logistic Regression là baseline thực dụng; DistilBERT là đối chứng Transformer. Cùng split và phép đo mới cho phép so sánh kết quả đã chạy.

**Có thể nói:** “Nhóm em không muốn chạy một model rồi chỉ đưa con số riêng của nó. Dummy cho biết nếu cứ đoán nhãn phổ biến nhất thì được bao nhiêu. TF-IDF là cách tương đối nhẹ để biến chữ thành số. DistilBERT đọc từ trong ngữ cảnh sâu hơn nhưng tốn tài nguyên hơn. Khi có ba mốc, mình mới nhìn được giá trị thật của bước đọc mô tả.”

**Nhớ khi trình bày:** Một cấu hình DistilBERT thua không chứng minh mọi Transformer đều thua TF-IDF.

### Slide 17. Dummy cho biết đoán nhãn phổ biến đạt tới đâu

**Hiểu slide:** Nếu nhãn `N` hoặc `L` xuất hiện nhiều ở một trường, đoán cố định nhãn đó đôi khi vẫn trúng khá nhiều. Vì vậy chỉ nhìn accuracy có thể gây ảo giác. Macro-F1 cho các lớp hiếm có trọng lượng hơn. Dummy là mốc để so, không phải hệ thống đề xuất dùng cho demo.

**Có thể nói:** “Dummy nghe có vẻ ngớ ngẩn, nhưng nó rất cần. Nếu đa số mẫu có cùng một nhãn, một chương trình không đọc chữ gì vẫn có thể đúng nhiều lần. Muốn chứng minh mô hình đọc mô tả có ích, nó phải tốt hơn mốc đơn giản đó, nhất là trên các lớp ít gặp. Bởi vậy nhóm còn xem Macro-F1 chứ không chỉ phần trăm đoán đúng.”

**Nhớ khi trình bày:** Dùng ví dụ nhãn phổ biến để giải thích, không cần trình bày thuật toán huấn luyện của Dummy.

### Slide 18. TF-IDF biến từ ngữ thành đặc trưng số

**Hiểu slide:** TF-IDF biến từ và cụm hai từ thành các con số dựa trên mức xuất hiện trong mô tả và độ phổ biến trong tập văn bản. Tám bộ Logistic Regression riêng chọn nhãn cho tám trường. Chữ “Regression” trong tên thuật toán không có nghĩa bài này dự đoán điểm liên tục: ở đây nó **phân loại nhãn**. Mô hình nhẹ, dễ đóng gói chạy trong web; nhược điểm là phụ thuộc từ vựng và ngữ cảnh dài.

**Có thể nói:** “Máy không đọc câu giống con người, nên TF-IDF chuyển câu thành một dãy số dựa trên từ và cụm từ. Sau đó tám bộ phân loại trả lời tám câu hỏi CVSS. Cách này khá nhẹ và trên dữ liệu của nhóm cho kết quả tốt. Nhưng nếu mô tả dùng cách diễn đạt khác hoặc phải hiểu ngữ cảnh dài, nó vẫn có thể đoán sai, đặc biệt ở phần tác động.”

**Nhớ khi trình bày:** Đây là mô hình thực sự được dùng trong demo AI chạy trên trình duyệt.

### Slide 19. DistilBERT học biểu diễn theo ngữ cảnh

**Hiểu slide:** DistilBERT được tiền huấn luyện về ngôn ngữ, sau đó nhóm fine-tune với một encoder chung và tám đầu phân loại. Nó có khả năng biểu diễn ngữ cảnh tốt hơn đặc trưng từ đơn thuần, nhưng cấu hình thí nghiệm chỉ có **một epoch, một seed**, giới hạn **256 token**. Mô tả dài có thể bị cắt; thí nghiệm chưa phải tối ưu hóa Transformer toàn diện.

**Có thể nói:** “DistilBERT khác TF-IDF ở chỗ nó đọc từ cùng với bối cảnh xung quanh. Nhóm dùng nó để xem một mô hình ngôn ngữ có cải thiện không. Nhưng em muốn nói rõ điều kiện thử: nhóm chỉ fine-tune một lượt với ngân sách đã công bố, và câu dài bị giới hạn ở 256 token. Kết quả cho biết cấu hình này hoạt động ra sao, chứ chưa kết luận mọi cách dùng Transformer sẽ như vậy.”

**Nhớ khi trình bày:** DistilBERT **không** phải model chạy trong web demo hiện tại.

### Slide 20. Khóa thiết lập trước khi xem kết quả test

**Hiểu slide:** Thông số model phải được chốt bằng train/validation rồi mới mở test. Baseline dùng unigram/bigram, `C=1` và cân bằng lớp; DistilBERT dùng seed 42, một epoch, tối đa 256 token, learning rate `2×10⁻⁵`, batch 8 và tích lũy gradient 4. Số này giúp người khác tái lập và giúp đánh giá sự công bằng của phép so.

**Có thể nói:** “Khi so mô hình, điều quan trọng không phải là ép chúng có cùng số tham số. Điều quan trọng là chúng được đo trên cùng dữ liệu, cùng nhãn và một test đã khóa. Nhóm ghi lại cấu hình cụ thể để người khác chạy lại. Với DistilBERT, đây là ngân sách nhóm thật sự dùng, nên em không mô tả kết quả như thể đã thử mọi cấu hình có thể.”

**Nhớ khi trình bày:** Không cần đọc mọi hyperparameter nếu thời gian ngắn; chỉ nhấn mạnh **khóa trước test** và ngân sách DistilBERT hạn chế.

### Slide 21. Ba metric trả lời ba câu hỏi khác nhau

**Hiểu slide:** Macro-F1 xem mô hình phân loại từng nhãn, quan tâm cả lớp ít gặp. Exact vector chỉ tính đúng khi **tám trên tám** trường đều đúng. MAE là điểm Base lệch trung bình; càng thấp càng tốt. Một mô hình có thể đúng ít vector hơn nhưng điểm tính ra gần hơn, vì các tổ hợp nhãn khác nhau có thể cho điểm gần nhau.

**Có thể nói:** “Nếu chỉ có một metric, nhóm sẽ dễ kết luận vội. Macro-F1 hỏi mô hình học các lớp tốt đến đâu. Exact vector đặt điều kiện rất chặt: sai một trường là cả mẫu bị tính sai. MAE lại hỏi con số Base cuối lệch trung bình bao nhiêu. Ba câu hỏi này khác nhau nên kết quả có thể không cùng chỉ về một mô hình.”

**Nhớ khi trình bày:** Macro-F1 **không phải** phần trăm vector dự đoán đúng.

### Slide 22. TF-IDF dẫn trên test toàn tập ở ba metric

**Hiểu slide:** Trên **18.821 mẫu test toàn ML**, TF-IDF đạt Macro-F1 khoảng **0,752**, exact vector **38,65%**, MAE **1,08**. DistilBERT là **0,732**, **33,05%**, **1,13**; Dummy thấp hơn nhiều. Nhưng trên **108 mẫu test đúng phạm vi, đều Web**, TF-IDF có exact vector **35,19%**, còn DistilBERT **27,78%**; về MAE DistilBERT **1,51** lại thấp hơn TF-IDF **1,75**. Mẫu số phải được nói rõ.

**Có thể nói:** “Ở test toàn tập, baseline TF-IDF dẫn ở cả ba metric mà nhóm công bố. Điều này khá thú vị vì mô hình nhẹ lại làm tốt trong thí nghiệm cụ thể. Khi thu hẹp về 108 CVE Web đúng phạm vi, TF-IDF vẫn khớp đủ vector nhiều hơn, nhưng DistilBERT tính điểm gần nhãn quan sát hơn một chút theo MAE. Em không gom hai tập hoặc hai metric thành một câu ‘model nào thắng tuyệt đối’.”

**Nhớ khi trình bày:** Không dùng 108 Web để nói chất lượng AI trên Mobile.

### Slide 23. Một trường hợp dự đoán khớp đủ tám nhãn

**Hiểu slide:** `CVE-2024-1439` là mẫu demo TF-IDF dự đoán đúng cả tám thành phần; điểm Base dự đoán và quan sát đều **3,3**. Đây là ví dụ để người nghe nhìn thấy luồng “mô tả → vector → điểm”. Nó không đại diện cho mọi CVE và không được thay cho bảng metric test.

**Có thể nói:** “Ở trường hợp này, em chọn một mô tả mà mô hình làm đúng. Tám ô dự đoán khớp tám ô quan sát, nên khi đưa qua công thức CVSS, hai phía cùng ra 3,3. Mục đích của ví dụ là để thầy cô nhìn rõ mô hình đang dự đoán cái gì. Còn tỉ lệ làm đúng trên nhiều mẫu thì em đã báo ở slide trước.”

**Nhớ khi trình bày:** Điểm 3,3 là **Base**, không phải EPSS và không phải mức ưu tiên vá.

### Slide 24. Khớp 5/8 thành phần vẫn lệch 1,8 điểm

**Hiểu slide:** Với `CVE-2023-38709`, năm trường đầu đúng nhưng C/I/A nguồn là `L/L/L`, còn TF-IDF dự đoán `N/H/H`. Vì ba tác động bị sai, điểm Base dự đoán **9,1** thay vì **7,3**. Scorer áp dụng đúng công thức lên vector **được dự đoán**, nên đây là lỗi nhãn, không tự động là lỗi công thức.

**Có thể nói:** “Ví dụ này cho thấy vì sao đúng 5/8 vẫn chưa an toàn để tin. Phần điều kiện khai thác dự đoán đúng, nhưng ba ô về tác động lại lệch. Khi tính điểm, các ô đó đủ sức đẩy từ 7,3 lên 9,1. Vì vậy trong thực tế, nếu mô tả chưa rõ mức tác động, người phân tích cần đọc advisory và bối cảnh hệ thống trước khi dùng điểm AI.”

**Nhớ khi trình bày:** Đừng gọi điểm 9,1 là “CVSS thật” của CVE này.

### Slide 25. Demo AI chạy suy luận ngay trong trình duyệt

**Hiểu slide:** [Trang AI](../data/processed/p4_demo_n1/index.html) chạy suy luận TF-IDF cục bộ. Chọn CVE mẫu, bấm dự đoán, so tám nhãn và hai điểm. Nếu sửa văn bản đầu vào, nhãn nguồn của **mẫu cũ** không tự biến thành đáp án đúng cho văn bản đã sửa. Trang này không cần gọi chatbot để sinh câu trả lời.

**Có thể nói:** “Em mở trang demo và chọn CVE-2023-38709. Khi bấm chạy, phần bên phải là vector do mô hình TF-IDF sinh ra ngay trên trình duyệt. Mình thấy năm trường đúng, ba trường tác động sai, nên điểm dự đoán là 9,1 còn điểm nguồn là 7,3. Demo giúp thấy được cả mặt dùng được lẫn giới hạn của AI, thay vì chỉ chọn một ví dụ đẹp.”

**Nhớ khi trình bày:** Nếu mạng hoặc trình duyệt gặp trục trặc, dùng ảnh/slide và [PDF](../reports/T08_Thuyet_trinh_3_thanh_vien.pdf) dự phòng; không nói trang demo là DistilBERT.

### Slide 26. Sai số dự đoán có thể làm đổi thứ hạng

**Hiểu slide:** Nhóm thử một phép phân tích **riêng trên 108 mẫu test Web**: nếu xếp top-50 bằng điểm AI dự đoán thay vì điểm CVSS quan sát, danh sách đổi. Jaccard của top-50 quan sát với top-50 dự đoán là **0,333 với TF-IDF**, **0,449 với DistilBERT**. Đây **không phải** Jaccard **0,111** giữa CVSS và EPSS trên 396 CVE.

**Có thể nói:** “Điểm AI lệch không chỉ làm một ô số đẹp hoặc xấu đi; nó có thể đổi vị trí trong danh sách. Trên một tập thử Web riêng, top-50 từ điểm dự đoán và top-50 từ điểm nguồn chỉ trùng một phần. Kết quả này nhắc chúng ta không nên dùng điểm AI như dữ liệu chắc chắn. Và kể cả khi có điểm CVSS đúng, ta vẫn chưa biết thứ tự vá vì còn tín hiệu khai thác và tài sản.”

**Nhớ khi trình bày:** Đây là câu nối sang người 3. Luôn nói rõ **108 Web** và **396 CVE** là hai phép so khác nhau.

## Phần 3 — Ưu tiên vá và bối cảnh tài sản (người 3, slide 27–49)

### Slide 27. Mức nghiêm trọng chưa quyết định thứ tự vá

**Hiểu slide:** CVSS Base hỏi về đặc tính và hậu quả kỹ thuật theo chuẩn. EPSS hỏi khả năng có hoạt động khai thác trong thời gian tới tại snapshot. KEV là bằng chứng đã biết. Còn câu hỏi “máy của mình có cần vá không?” cần inventory và bối cảnh. Không có một phép nhân CVSS × EPSS nào tự trở thành “rủi ro chính thức” nếu nhóm chưa định nghĩa và kiểm định mô hình đó.

**Có thể nói:** “Đến đây ta đã thấy AI ước lượng CVSS có sai số. Nhưng ngay cả khi CVSS nguồn hoàn toàn đúng, nó vẫn mới là một mặt của quyết định. CVSS cho biết độ nghiêm trọng của lỗ hổng theo giả định chuẩn; EPSS và KEV cho thêm tín hiệu khai thác. Bước cuối là xem tài sản của mình có thật sự bị ảnh hưởng và quan trọng đến đâu.”

**Nhớ khi trình bày:** Tránh khẩu hiệu “EPSS thay thế CVSS”. Hai tín hiệu bổ sung cho nhau.

### Slide 28. Ba chính sách có quy tắc phá hòa rõ ràng

**Hiểu slide:** Đây là ba **quy tắc sắp xếp**, không phải ba model AI. CVSS-first xếp Base giảm dần rồi mã CVE; EPSS-first xếp EPSS giảm dần rồi mã CVE; KEV-first đưa CVE thuộc KEV lên trước, sau đó xét EPSS, Base và ID. Quy tắc phá hòa làm cho kết quả tái lập được, đặc biệt khi nhiều CVE có cùng điểm.

**Có thể nói:** “Để so công bằng, nhóm viết rõ ba cách xếp. Cách thứ nhất chỉ ưu tiên điểm CVSS quan sát, cách thứ hai ưu tiên EPSS, cách thứ ba đưa KEV lên trước rồi mới dùng các điểm khác. Nếu hai CVE bằng điểm, nhóm dùng mã CVE để quyết định thứ tự. Vì vậy nhìn hai hạng sát nhau, mình phải hỏi chúng khác điểm thật hay chỉ bị phá hòa.”

**Nhớ khi trình bày:** KEV-first là **chính sách do nhóm xây dựng**, không phải điểm số do CISA phát hành.

### Slide 29. Cùng 396 CVE, cùng ngân sách 50 vị trí

**Hiểu slide:** Nhóm giữ cố định **396 CVE**, cùng EPSS snapshot và cùng KEV catalog, rồi lấy 50 vị trí đầu của từng chính sách. Nếu mỗi chính sách chạy trên một tập dữ liệu khác nhau thì không thể biết khác biệt đến từ chính sách hay từ tập đầu vào. Một CVE có đúng một vị trí trong mỗi bảng. “Top-50” là bài toán chọn danh sách, **không phải 50 bản vá đã triển khai**.

**Có thể nói:** “Em giữ nguyên cùng một danh sách 396 CVE, chỉ thay quy tắc xếp hạng. Sau đó em giả sử đội chỉ xử lý được 50 vị trí. Khi cùng đầu vào và cùng ngân sách, phần khác nhau ở đầu ra mới phản ánh tác động của chính sách. Tất nhiên đây mới là danh sách để xem xét, chưa phải 50 công việc đã vá thành công.”

**Nhớ khi trình bày:** Nêu mẫu số **396** mỗi khi dẫn kết quả top-50.

### Slide 30. Ba top-50 tạo những lựa chọn khác nhau

**Hiểu slide:** Biểu đồ cho thấy ba cột top-50. Màu xanh đánh dấu CVE nằm trong cả top-50 CVSS và EPSS; màu vàng hoặc dấu sao đánh dấu KEV. CVSS-first chọn **1/3 KEV** trong top-50, EPSS-first và KEV-first chọn **3/3** ở snapshot này. Hai cột EPSS/KEV-first tình cờ trùng thứ tự vì cả ba KEV cũng đứng đầu EPSS; điều đó không bảo đảm mọi snapshot đều vậy.

**Có thể nói:** “Trước khi xem từng mã, em muốn thầy cô nhìn vào bức tranh chung. Cùng 396 CVE và cùng 50 vị trí, ba quy tắc không chọn giống nhau. Những ô tô màu giúp thấy đâu là mã xuất hiện ở cả CVSS và EPSS, còn dấu KEV cho biết các trường hợp đã có bằng chứng trong catalog. Ở snapshot này, EPSS và KEV-first trùng nhau, nhưng đó là kết quả của dữ liệu hiện tại.”

**Nhớ khi trình bày:** Biểu đồ đo **sự khác biệt lựa chọn**, chưa đo số vụ khai thác hay hiệu quả vá.

### Slide 31. Đối chiếu top-50: vị trí 1–10

**Hiểu slide:** Đây là 10 dòng đầu của ba bảng. Điểm đáng chỉ nhất: **ba CVE thuộc KEV đứng đầu cột EPSS và KEV-first**, trong khi top-10 CVSS **không có KEV**. Các mã ở cột CVSS có thể là những lỗi Base rất cao nhưng EPSS thấp hơn. Bảng cung cấp mã thật để người nghe thấy biểu đồ slide trước không phải minh họa tùy ý.

**Có thể nói:** “Em không đọc hết bảng, chỉ xin chỉ ba dòng đầu của EPSS. Các mã này đều có dấu KEV và cũng ở ba vị trí đầu của KEV-first. Còn nhìn sang 10 vị trí đầu của CVSS, không có mã nào trong ba KEV đó. Sự khác nhau xuất hiện ngay ở đầu danh sách.”

**Nhớ khi trình bày:** Trỏ 1–2 dòng rõ nhất; không đọc 30 ô theo thứ tự.

### Slide 32. Đối chiếu top-50: vị trí 11–20

**Hiểu slide:** Đây là phần tiếp theo của cùng ba bảng, không phải một tập dữ liệu mới. Top-20 CVSS vẫn **0/3 KEV** trong cohort. Một số CVE có cùng Base score, nên thứ tự trong cột CVSS có thể được quyết định bằng mã CVE. Cột EPSS/KEV-first vẫn phản ánh tín hiệu khác; khoảng cách hạng không tự bằng khoảng cách rủi ro.

**Có thể nói:** “Ở vị trí 11 đến 20, em tiếp tục nhìn xem danh sách CVSS đã bắt đầu chứa KEV chưa. Câu trả lời vẫn là chưa. Nhưng một lưu ý khác cũng quan trọng: nhiều lỗi có cùng điểm CVSS, nên việc một mã đứng 11 còn mã khác đứng 18 có thể chỉ do quy tắc phá hòa, không có nghĩa nó nghiêm trọng hơn rất nhiều.”

**Nhớ khi trình bày:** Đừng biến hạng liền nhau thành kết luận về chênh lệch rủi ro định lượng.

### Slide 33. Đối chiếu top-50: vị trí 21–30

**Hiểu slide:** Đến đoạn giữa danh sách, ba cột tiếp tục cho thấy các thành viên và thứ tự khác nhau. Đây là lúc nhắc người nghe: **một mã có thể không nằm trong 50 của chính sách này nhưng lại đứng rất cao ở chính sách khác**. Năm slide bảng 31–35 tồn tại để kiểm tra mã cụ thể; kết luận tổng hợp sẽ nằm ở slide 36–38.

**Có thể nói:** “Ở nhóm vị trí giữa, mình không cần học thuộc từng CVE. Điều cần quan sát là khi thay cách đo, các mã nhảy ra vào danh sách. Nếu người vận hành có đúng 50 chỗ trong kế hoạch, chuyện đó làm thay đổi ai được xem trước. Một lát nữa em sẽ quy về con số dễ nhớ: hai top-50 chỉ có 10 mã chung.”

**Nhớ khi trình bày:** Có thể lướt slide này nhanh hơn để dành thời gian cho kết quả tổng hợp.

### Slide 34. Đối chiếu top-50: vị trí 31–40

**Hiểu slide:** Trong cột CVSS, `CVE-2024-38475` nằm ở **hạng 32**, Base **9,1**, trong khi cột EPSS xếp nó **hạng 2** và nó thuộc KEV. Đây là ví dụ đặc biệt dễ chỉ trên bảng: cùng một mã, cùng dữ liệu, hai vị trí khác nhau do chính sách. Điểm 9,1 vẫn cao nhưng nhiều CVE khác có Base cao hơn hoặc hòa điểm.

**Có thể nói:** “Em chọn một dòng cụ thể: CVE-2024-38475. Theo CVSS nó xếp thứ 32, vẫn nằm trong top-50; theo EPSS nó đứng thứ 2 và có dấu KEV. Nhìn một mã ở hai cột, ta thấy ngay khác biệt giữa mức nghiêm trọng và tín hiệu khai thác. Nhưng em vẫn chưa biết tổ chức nào có dùng sản phẩm bị ảnh hưởng, nên đây chưa phải lệnh vá một máy cụ thể.”

**Nhớ khi trình bày:** Đây là case đổi **hạng**, chưa phải bằng chứng bản vá được áp dụng.

### Slide 35. Đối chiếu top-50: vị trí 41–50

**Hiểu slide:** Đây là ranh giới cuối của “ngân sách 50”. Một mã đứng 50 được chọn, đứng 51 thì không, dù điểm có thể sát hoặc bằng nhau. Vì vậy quy tắc phá hòa và cách đặt K phải được công bố. Đừng diễn giải chênh lệch hạng quanh cutoff thành khác biệt tuyệt đối về mức nguy hiểm.

**Có thể nói:** “Vị trí 41 đến 50 quan trọng vì đây là sát ranh giới nhóm giả định có thể xem xét. Cùng một số điểm, có mã vào danh sách và có mã rơi ra chỉ vì phải phá hòa. Bởi vậy phần top-50 là cách mô phỏng một quyết định dưới giới hạn nguồn lực, không phải khẳng định mã đứng thứ 51 thì an toàn.”

**Nhớ khi trình bày:** Kết lại năm bảng ở đây; chuyển sang con số giao nhau thay vì tiếp tục đọc mã.

### Slide 36. Chỉ 10 CVE chung giữa hai top-50

**Hiểu slide:** Top-50 CVSS và top-50 EPSS cùng dài 50, giao **10 mã**, nên nếu đổi chính sách sẽ giữ 10 và thay **40** trong danh sách. Hợp có **90** mã vì `50 + 50 − 10 = 90`. Jaccard là **10/90 ≈ 0,111**; còn **10/50 = 20%** là tỷ lệ giữ lại của một danh sách. Hai tỷ lệ trả lời hai câu hỏi khác nhau.

**Có thể nói:** “Đây là kết quả nhóm muốn người nghe nhớ nhất. Từ cùng 396 CVE, hai cách chọn 50 chỉ trùng 10 mã. Nếu một đội chuyển từ ưu tiên CVSS sang EPSS, 40 trong 50 vị trí sẽ thay người. Em dùng Jaccard để mô tả độ giao của hai tập: 10 chia cho 90 mã trong hợp. Còn nếu hỏi bao nhiêu phần trăm danh sách được giữ lại, đó là 10 chia 50, tức 20%.”

**Nhớ khi trình bày:** Đây là **giao thành viên**, không đo các mã chung có cùng **thứ tự** hay không.

### Slide 37. Top-50 CVSS chứa 1/3 KEV; EPSS chứa 3/3

**Hiểu slide:** Trong 396 CVE chỉ có **3** CVE nằm trong KEV tại snapshot. Top-50 CVSS chứa **1**, top-50 EPSS chứa **3**. Kết quả gợi ý tín hiệu EPSS có thể kéo các mã có bằng chứng khai thác lên trước trong tập này. Nhưng mẫu chỉ có ba, KEV không bao phủ toàn bộ hoạt động khai thác, và KEV-first dùng KEV ngay trong quy tắc nên không thể lấy 3/3 làm đánh giá độc lập cho KEV-first.

**Có thể nói:** “Nếu dùng ba CVE thuộc KEV như một phép đối chiếu nhỏ, CVSS top-50 chỉ có một, còn EPSS có cả ba. Em xem đây là quan sát đáng chú ý, nhưng không kết luận EPSS luôn thắng. Ba mẫu quá ít để khái quát. Với KEV-first, việc thấy đủ ba còn là hệ quả của chính cách xếp, nên không thể dùng nó để tự chứng minh chính sách đó chính xác.”

**Nhớ khi trình bày:** Không gọi 3/3 là recall của **mọi** lỗ hổng từng bị khai thác.

### Slide 38. Ba CVE thuộc KEV đổi hạng rõ rệt

**Hiểu slide:** Ba ví dụ cụ thể: `CVE-2023-44487` Base **7,5**, hạng CVSS **106** nhưng EPSS **1**; `CVE-2024-38475` Base **9,1**, hạng **32 → 2**; `CVE-2023-23752` Base **5,3**, hạng **296 → 3**. Các điểm EPSS tương ứng **0,99999**, **0,99957**, **0,99827** ở snapshot đã khóa. Đây là chênh lệch thứ hạng, chưa xét tài sản.

**Có thể nói:** “Em lấy ba mã đã có trong KEV để đọc sâu hơn. Mã gây ấn tượng nhất là CVE-2023-23752: Base chỉ 5,3 nên theo CVSS đứng 296, nhưng EPSS của snapshot rất cao nên đứng 3. Điều này không biến CVSS 5,3 thành sai; nó cho thấy hai thang đang trả lời hai câu hỏi khác nhau. Sau đây nhóm sẽ hỏi tiếp: tổ chức có dùng sản phẩm đó trên tài sản nào không?”

**Nhớ khi trình bày:** Không cần đọc cả ba dãy số nếu thiếu thời gian; chọn một mã đổi hạng mạnh nhất.

### Slide 39. Khác đại lượng đo, khác thứ tự ưu tiên

**Hiểu slide:** Bất đồng giữa CVSS và EPSS là điều có thể xảy ra vì một bên đo đặc điểm/hậu quả kỹ thuật, bên kia ước lượng khả năng khai thác. Thêm nữa, có **28 CVE cùng Base 9,8** trong cohort; khi chỉ lấy 10 hoặc 20, mã CVE được dùng phá hòa. Hạng 1 và hạng 11 có thể có cùng Base, nên không nên coi khoảng cách hạng như khoảng cách điểm hay khoảng cách rủi ro.

**Có thể nói:** “Một điều em muốn chốt trước khi chuyển sang tài sản: khác thứ tự không có nghĩa một nguồn sai. Hai nguồn đo khác nhau. Trong chính tập này còn có 28 lỗi cùng Base 9,8. Nếu buộc chọn 10, nhóm phải đặt một quy tắc phá hòa; không thể nói lỗi đứng 11 kém nghiêm trọng hơn lỗi đứng 10 chỉ vì khác hạng. Vì vậy hãy đọc cả điểm, ngày snapshot, quy tắc và phạm vi.”

**Nhớ khi trình bày:** Đừng tuyên bố từ top-50 rằng chính sách nào **luôn** tốt nhất.

### Slide 40. Đơn vị xử lý là cặp CVE–tài sản

**Hiểu slide:** CVE là tên lỗi ở cấp sản phẩm, còn việc vận hành nằm trên **tài sản cụ thể**. Cùng một CVE có thể ảnh hưởng máy A nhưng chưa biết máy B có cài sản phẩm hay không. Vì vậy một dòng công việc là **CVE + tài sản + phiên bản + bằng chứng + hành động**. Bảng bối cảnh có **15 cặp**, không phải mặc định 15 bản vá.

**Có thể nói:** “Danh sách CVE giúp đội bảo mật biết lỗi nào đáng chú ý, nhưng người vận hành cần biết phải làm gì trên máy nào. Với mỗi tài sản, nhóm kiểm tra sản phẩm và phiên bản. Nếu đủ bằng chứng bị ảnh hưởng, mới tính bối cảnh và xếp vào hàng vá. Nếu chưa đủ, công việc đầu tiên là kiểm kê. Nhờ vậy cùng một CVE có thể có hai hành động khác nhau trên hai tài sản.”

**Nhớ khi trình bày:** Đây là cầu nối giữa nghiên cứu xếp hạng và hành động thực tế.

### Slide 41. Environmental thêm yêu cầu của tài sản

**Hiểu slide:** CVSS Environmental cho phép đưa yêu cầu của tài sản vào phép tính. `CR`, `IR`, `AR` là mức yêu cầu về **bí mật**, **toàn vẹn**, **sẵn sàng**. Chỉ thay một Modified metric nếu có bằng chứng; `X` nghĩa dùng giá trị kế thừa theo chuẩn. Với PgHero trên ADMIN-01, yêu cầu bí mật cao làm điểm **7,5 → 9,3**. Nhưng chính sách xếp hàng còn xét exposure, nên điểm tăng không tự quyết định hạng 1.

**Có thể nói:** “Điểm Base áp cho bản thân lỗ hổng theo giả định chuẩn. Khi đặt lỗi vào một tài sản, mình có thể quan tâm mạnh hơn đến bí mật hoặc tính sẵn sàng của hệ thống đó. Nhóm dùng Environmental để thể hiện điều này theo công thức CVSS, không tự bịa một thang điểm mới. Ví dụ tài sản quản trị chứa dữ liệu nhạy cảm sẽ khiến yêu cầu bí mật cao hơn.”

**Nhớ khi trình bày:** Environmental vẫn cần **xác nhận tài sản bị ảnh hưởng** trước; không chỉ lấy điểm cao để ra lệnh vá.

### Slide 42. Case Web: PgHero trên ADMIN-01

**Hiểu slide:** Tài sản quản trị ADMIN-01 là **giả định**, dùng PgHero **3.0.1** trong dải bị ảnh hưởng của `CVE-2023-22626`. Base **7,5**, Environmental **9,3** do yêu cầu bí mật cao. Tài sản nằm trong mạng nội bộ. Khi xếp **exposure trước**, cặp này hạng **8/8** trong hàng vá; khi xếp **Environmental trước**, nó hạng **2/8**. Cùng lỗi và tài sản, khác **ưu tiên chính sách**.

**Có thể nói:** “Case PgHero là ví dụ rõ nhất cho Chương C3. Cùng một CVE và cùng bản 3.0.1, nhóm tính điểm môi trường 9,3 vì tài sản quản trị có yêu cầu bảo mật thông tin cao. Nhưng nếu chính sách của đội ưu tiên tài sản phơi lộ trước, máy nội bộ này đứng sau, ở hạng 8 trên 8. Nếu ưu tiên tác động môi trường trước, nó lên hạng 2. Vậy quyết định vá phụ thuộc mục tiêu của tổ chức, chứ không chỉ một con số.”

**Nhớ khi trình bày:** Không tự đổi `AV` thành local chỉ vì máy ở mạng nội bộ; nhãn Modified cần bằng chứng theo chuẩn.

### Slide 43. Case Web: JoomGallery trên WEB-01

**Hiểu slide:** WEB-01 giả định có Joomla và JoomGallery **3.3.3**, được đối chiếu với bản sửa **3.3.4** cho `CVE-2018-25067`. Cặp này được xếp vào hàng vá, Environmental **7,2**. Nhưng trong thực tế vẫn phải xác nhận plugin đang cài và dùng, quyền quản trị/cơ sở dữ liệu, phiên bản còn hỗ trợ và kiểm tra tương thích trước nâng cấp. Bản sửa lịch sử không nhất thiết là phiên bản tốt nhất để cài **hôm nay**.

**Có thể nói:** “Với JoomGallery, nhóm bắt đầu từ thông tin vendor và một inventory giả định: WEB-01 có bản 3.3.3. Bản sửa được ghi ở 3.3.4, nên đây là cặp có cơ sở đưa vào hàng vá. Nhưng người vận hành vẫn cần xác nhận plugin thật sự đang hoạt động và chọn phiên bản còn hỗ trợ, thử chức năng sau cập nhật. Một dòng ‘patch’ trên bảng không có nghĩa chỉ cần bấm nâng cấp là xong.”

**Nhớ khi trình bày:** Mã `CVE-2018-...` vẫn có thể nằm trong cửa sổ **ngày công bố** mà nhóm chọn; năm trong mã không thay ngày công bố.

### Slide 44. Case Mobile cần quy tắc phù hợp client

**Hiểu slide:** Ứng dụng iOS giả định dùng `flutter_downloader` **1.11.1** liên quan `CVE-2023-41387`; bản **1.11.2** có sửa bảo mật iOS. Base **9,1**, Environmental **9,8**. Tuy nhiên cặp này thuộc **review** vì chính sách exposure cho client chưa được định nghĩa chặt. Review không có nghĩa bỏ qua: cần kiểm tra bản build thật, đường dữ liệu vào và bản sửa phù hợp. Mô tả nguồn nhắc token nhưng nhãn C nguồn là `N`; nhóm ghi nhận bất nhất, không tự sửa nhãn.

**Có thể nói:** “Case Mobile cho thấy điểm rất cao vẫn chưa đủ để đẩy vào một hàng vá đã có thứ tự rõ ràng. Ứng dụng chạy trên thiết bị người dùng khác máy chủ Internet, nên em không tự gán nó là ‘public’ hay ‘không phơi lộ’. Nhóm để cặp này ở hàng cần xem xét, giao người phụ trách Mobile xác nhận thư viện trong bản build và đường đầu vào. Sau khi có quy tắc exposure phù hợp, mới đặt nó vào thứ tự chung.”

**Nhớ khi trình bày:** Đừng nói review = an toàn; đây là **việc phải xác minh tiếp**.

### Slide 45. Demo ưu tiên biến kết quả thành việc cần xử lý

**Hiểu slide:** [Trang demo ưu tiên](../data/processed/p4_demo_n1/demo.html) cho xem bảng xếp hạng đã lưu và các cặp tài sản. Điểm cần chỉ không phải giao diện đẹp mà là **lý do của từng hàng**: affected hay chưa rõ, điểm nào, owner và bước tiếp theo. Trang hiển thị artifact đã tạo từ trước, **không gọi API trực tiếp và không triển khai bản vá**.

**Có thể nói:** “Em mở demo để đi từ danh sách top-50 sang một dòng công việc. Ở đây có thể nhìn thấy mã CVE, tài sản và điều kiện bị ảnh hưởng. Nếu thiếu bằng chứng phiên bản, nhóm không đặt đại một điểm bằng 0 mà ghi phải kiểm kê. Nếu đủ căn cứ, dòng đó mới đi vào kế hoạch vá cùng người phụ trách và bước kiểm tra sau vá.”

**Nhớ khi trình bày:** Nói rõ đây là **bản trình bày kết quả đã khóa**; đừng mô tả như hệ thống đang quét tài sản thật.

### Slide 46. Có thứ tự ưu tiên rồi, triển khai vá thế nào?

**Hiểu slide:** Ranking chỉ trả lời “xem trước cái gì”. Triển khai thực tế còn cần owner, bản vá phù hợp, thử tương thích, sao lưu, phương án quay lại, cửa sổ triển khai và kiểm tra sau vá. Nếu chưa thể vá thì ghi biện pháp giảm thiểu tạm thời và ngày xem lại. Trong đồ án đây là **quy trình đề xuất**, chưa phải nhật ký triển khai trên hệ thống thật.

**Có thể nói:** “Sau khi chọn được thứ tự, công việc chưa kết thúc. Đội vận hành phải chọn bản sửa đúng, thử trên môi trường phù hợp, có đường quay lại nếu ứng dụng lỗi, rồi xác nhận phiên bản và chức năng sau khi cập nhật. Nếu không thể vá ngay, phải ghi rõ lý do và cách giảm thiểu tạm thời. Nhóm em dừng ở mức đề xuất quy trình và minh họa hàng việc, chưa vá một hệ thống thật.”

**Nhớ khi trình bày:** Không nói nhóm đã đo thời gian khắc phục hoặc giảm thiểu tấn công sau vá.

### Slide 47. Nhóm đã xây dựng và kiểm tra được gì?

**Hiểu slide:** Có bốn kết quả cần tách: pipeline dữ liệu truy nguồn được; mô hình AI vượt Dummy nhưng còn sai số; ba chính sách top-50 dẫn đến lựa chọn khác nhau; bối cảnh tài sản giúp biến một CVE thành hành động vá hoặc review. Kết luận “CVSS cao chưa đủ” được hỗ trợ bởi **kết quả top-50 và case tài sản**, không chỉ bởi định nghĩa CVSS/EPSS.

**Có thể nói:** “Đồ án có ba sản phẩm nối nhau. Đầu tiên là bộ dữ liệu và cách tái lập. Thứ hai là mô hình dự đoán vector CVSS cùng bảng đánh giá trung thực. Thứ ba là phép so sánh top-50 và các cặp tài sản. Từ đó nhóm thấy thay chính sách có thể đổi 40 trong 50 CVE được xem trước, và trên tài sản cụ thể còn phải xác nhận phiên bản trước khi gọi là việc vá.”

**Nhớ khi trình bày:** Kết quả mô hình AI và kết quả ranking chính dùng **hai nhánh dữ liệu khác nhau**; đừng cộng dồn thành một “độ chính xác chung”.

### Slide 48. Giới hạn hiện tại và hướng cải thiện

**Hiểu slide:** Giới hạn chính gồm snapshot 2026 cho CVE 2023–2024 nên chỉ phân tích hồi cứu; **3 KEV** và **8 Mobile** trong cohort; test đúng phạm vi chỉ có **108 Web**; sản phẩm có thể lặp qua split; DistilBERT mới được thử với ngân sách hữu hạn; tài sản là giả định; chưa đo hiệu quả vá thực tế. Mở rộng phải tạo phiên bản dữ liệu/thí nghiệm mới, không sửa ngầm số cũ.

**Có thể nói:** “Nhóm em không muốn kết luận rộng hơn dữ liệu cho phép. Kết quả hiện tại nói được điều gì xảy ra với tập và snapshot đã công bố. Nó chưa chứng minh hiệu quả ngoài thực tế, chưa kiểm tra tốt Mobile chưa gặp và chưa đánh giá kỹ sản phẩm hoàn toàn mới. Hướng tiếp theo là bổ sung dữ liệu theo thời gian, kiểm tra trên inventory thật có phép, cải thiện mô hình và đo kết quả vận hành sau vá.”

**Nhớ khi trình bày:** Nêu giới hạn một cách chủ động; đó là cách giúp kết luận đáng tin hơn.

### Slide 49. Nguồn tham khảo và trao đổi

**Hiểu slide:** Phần cuối tách **nguồn khái niệm** như đặc tả CVSS, FIRST EPSS, CISA KEV và bài nghiên cứu khỏi **số liệu thực nghiệm do nhóm tính**. Người nghe có thể hỏi sâu về dữ liệu, AI hoặc case thay đổi thứ tự vá. Thông điệp cuối là: điểm nghiêm trọng, tín hiệu khai thác và bối cảnh tài sản phải được đọc đúng vai trò.

**Có thể nói:** “Tóm lại, CVSS cho nhóm em một cách mô tả mức nghiêm trọng; EPSS và KEV bổ sung góc nhìn khai thác; còn inventory tài sản quyết định việc nào có thể giao để xử lý. AI hỗ trợ đọc mô tả nhưng vẫn có sai số nên phải kiểm tra. Các con số trong bài có nguồn từ artifact của nhóm và nhóm sẵn sàng trao đổi chi tiết về cách tính hoặc một case cụ thể. Em xin cảm ơn thầy cô.”

**Nhớ khi trình bày:** Nếu được hỏi một con số, mở đúng [bảng metric AI](../reports/p2_model_comparison.csv), [kết quả ranking](../reports/p3_ranking_results.md) hoặc [báo cáo context-v2](../reports/p3_n2_independent_completion.md), thay vì đoán từ trí nhớ.

## Tập nói theo cách dễ nhớ

1. **Người 1** chỉ cần giữ một mạch: *vì sao cần ưu tiên → dữ liệu ở đâu → vì sao có nhiều tập*. Câu bàn giao: “Bây giờ bạn tiếp theo sẽ nói cách AI học từ mô tả và dự đoán tám nhãn CVSS.”
2. **Người 2** giữ mạch: *đầu vào/đầu ra → ba mô hình → ba metric → ví dụ đúng và sai*. Câu bàn giao: “Dự đoán mức nghiêm trọng có sai số; kể cả khi CVSS đúng, thứ tự vá còn cần tín hiệu khai thác và tài sản.”
3. **Người 3** giữ mạch: *cùng 396 CVE → ba top-50 → giao 10/50 → case tài sản → hành động và giới hạn*. Năm slide 31–35 là bảng tra cứu, không phải năm đoạn cần đọc hết số.

Trước khi thuyết trình, mỗi người hãy thử giải thích phần của mình **không nhìn chữ** trong một lượt, rồi mới dùng các đoạn “Có thể nói” để bổ sung ý còn thiếu. Kiểm tra trực tiếp hai demo trên máy sẽ trình chiếu và diễn tập theo thời lượng thật do giảng viên yêu cầu.
