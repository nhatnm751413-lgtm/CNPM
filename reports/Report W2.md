# REPORT W2 – BÁO CÁO TIẾN ĐỘ VÀ ĐÁNH GIÁ THÀNH VIÊN

**Học phần:** Công nghệ phần mềm  
**Đề tài:** Phân hệ Documents trên Odoo 19 Community  
**Giai đoạn:** Week 2 – Xác định phạm vi và phân tích yêu cầu  
**Trưởng nhóm:** Trương Anh Tuấn  
**Ngày báo cáo:** 22/12/2026

## I. Mục tiêu tuần 2

Trong tuần 2, nhóm chuyển từ bài thực hành cá nhân sang triển khai chung đề tài phân hệ Documents. Mục tiêu của tuần là xây dựng baseline trước khi lập trình, không mở rộng số lượng chức năng khi chưa thống nhất phạm vi.

- Khởi tạo cấu trúc dự án chung trong thư mục `odoo-documents`.
- Khảo sát khả năng tái sử dụng chức năng native của Odoo 19 Community.
- Phân tích actor, yêu cầu chức năng và mức độ ưu tiên.
- Xác định hai chức năng AI bắt buộc và thứ tự ưu tiên triển khai.
- Xây dựng yêu cầu bảo mật và tiêu chí chấp nhận.
- Thống nhất phạm vi cuối cùng gồm bảy chức năng bắt buộc và phân chia thứ tự triển khai theo từng increment.
- Quản lý nhiệm vụ trên Jira và bàn giao kết quả qua Pull Request.

## II. Phạm vi đã thống nhất

Nhóm đã thống nhất phạm vi MVP hiện tại gồm:

| Mã     | Chức năng                                | Trạng thái                                             |
| ------ | ---------------------------------------- | ------------------------------------------------------ |
| PFR-01 | Quản lý cấu trúc thư mục tài liệu        | Increment đầu tiên — Bắt buộc                          |
| PFR-02 | Tải lên và quản lý tài liệu              | Increment đầu tiên — Bắt buộc                          |
| PFR-03 | Quản lý phiên bản tài liệu               | Increment tiếp theo — Bắt buộc trong phạm vi cuối cùng |
| PFR-04 | Phân quyền truy cập tài liệu             | Increment đầu tiên — Bắt buộc                          |
| PFR-05 | Lưu trữ, retention và xử lý xóa          | Increment tiếp theo — Bắt buộc trong phạm vi cuối cùng |
| PFR-06 | AI phân loại tài liệu và đề xuất thư mục | AI triển khai trước — Bắt buộc                         |
| PFR-07 | AI trích metadata theo schema            | AI triển khai sau — Bắt buộc trong phạm vi cuối cùng   |

Nền tảng native được lựa chọn là `ir.attachment`, `base` và `mail`. Module `documents` không có trong môi trường Odoo 19 Community mà nhóm đã khảo sát, vì vậy nhóm phải phát triển add-on riêng và không phụ thuộc vào module Enterprise.

Việc phân chia “increment đầu tiên” và “increment tiếp theo” chỉ thể hiện thứ tự triển khai. Cả PFR-01 đến PFR-07, bao gồm DOC-AI-01 và DOC-AI-02, đều thuộc phạm vi bắt buộc cuối cùng theo bộ yêu cầu giảng viên cung cấp.

## III. Kết quả công việc chung

### 3.1. Sản phẩm đã hoàn thành

| Jira   | Người phụ trách      | Kết quả bàn giao                                                                  | Pull Request | Trạng thái |
| ------ | -------------------- | --------------------------------------------------------------------------------- | -----------: | ---------- |
| KAN-23 | Trương Anh Tuấn      | Khởi tạo cấu trúc dự án, README và quy trình làm việc chung                       |           #8 | Merged     |
| KAN-24 | Nhật                 | Khảo sát Documents native, `ir.attachment` và lập bảng Native/Custom              |          #13 | Merged     |
| KAN-25 | Dương Vĩnh Hưng      | Phân tích actor, yêu cầu chức năng, MoSCoW và truy vết yêu cầu                    |           #9 | Merged     |
| KAN-26 | Nguyễn Trọng Sơn     | Phân tích yêu cầu AI, dữ liệu, baseline, tiêu chí đánh giá và xác nhận người dùng |          #18 | Merged     |
| KAN-27 | Võ Nguyễn Anh Chương | Phân tích bảo mật, ma trận quyền và tiêu chí chấp nhận                            |          #10 | Merged     |

Ngoài ra, thứ tự triển khai ban đầu đã được em chốt và đồng bộ trong tài liệu yêu cầu qua Pull Request #11. PFR-01, PFR-02, PFR-04 và PFR-06 được ưu tiên cho increment đầu tiên; PFR-03, PFR-05 và PFR-07 được triển khai ở các increment tiếp theo nhưng vẫn thuộc phạm vi bắt buộc cuối cùng của đề tài.

### 3.2. Tỷ lệ hoàn thành

| Phạm vi đánh giá                |    Tỷ lệ | Căn cứ                                                                                                             |
| ------------------------------- | -------: | ------------------------------------------------------------------------------------------------------------------ |
| Kế hoạch riêng của Week 2       | **100%** | 5/5 nhiệm vụ phân tích và khởi tạo đã có sản phẩm, Pull Request và được merge                                      |
| Tiến độ toàn bộ dự án Documents |  **35%** | Đã hoàn thành baseline, phạm vi và tài liệu phân tích; chưa hoàn thành add-on, giao diện, AI, kiểm thử và tích hợp |

Tỷ lệ 100% chỉ phản ánh các đầu việc đã cam kết trong tuần 2. Nhóm chưa thể coi dự án đã gần hoàn thành vì phần lập trình, kiểm thử và nghiệm thu chức năng chưa được thực hiện.

## IV. Phương pháp đánh giá thành viên

| Tiêu chí                    | Trọng số |
| --------------------------- | -------: |
| Mức độ hoàn thành công việc |      70% |
| Mức độ đáp ứng deadline     |      30% |
| **Tổng cộng**               | **100%** |

Điểm tổng hợp = Điểm công việc × 70% + Điểm deadline × 30%.

Em đánh giá dựa trên sản phẩm được merge, mức độ phù hợp với phạm vi đã thống nhất, khả năng tiếp nhận review, lịch sử commit và việc tuân thủ quy trình GitHub/Jira. Các tồn đọng của bài cá nhân tuần 1 được ghi riêng, không dùng để phủ nhận phần đóng góp thực tế của thành viên trong tuần 2.

## V. Đánh giá từng thành viên

### 1. Trương Anh Tuấn – Trưởng nhóm

#### 1.1. Công việc đã thực hiện

- Khởi tạo cấu trúc dự án chung `odoo-documents` và README định hướng.
- Tổ chức Jira, phân chia nhiệm vụ và thiết lập quan hệ phụ thuộc giữa các task.
- Thống nhất quy trình branch, commit, Pull Request và quyền merge.
- Xác định phạm vi MVP và chọn PFR-06 làm chức năng AI chính.
- Đồng bộ baseline yêu cầu, bảo đảm các tài liệu của nhóm sử dụng cùng phạm vi.
- Review sản phẩm, kiểm soát chất lượng và merge các Pull Request đạt yêu cầu.
- Theo dõi tiến độ, tổng hợp kết quả và lập báo cáo tuần.

#### 1.2. Ưu điểm

- Chủ động xác định phạm vi, tránh để nhóm triển khai dàn trải cả bảy yêu cầu.
- Thiết lập được cấu trúc repository và quy trình làm việc chung.
- Kiểm soát được sự thống nhất giữa yêu cầu chức năng, native Odoo, AI, bảo mật và tiêu chí chấp nhận.
- Hoàn thành đầy đủ trách nhiệm trưởng nhóm và các đầu việc trực tiếp được giao.

#### 1.3. Hạn chế

- Việc review và merge vẫn tập trung vào trưởng nhóm; cần bổ sung cơ chế review chéo giữa thành viên.
- Chưa thiết lập kiểm tra tự động cho Markdown, cấu trúc add-on và test trong CI.
- Cần chốt rõ hơn Definition of Done trước khi bước vào giai đoạn lập trình.

#### 1.4. Kết quả đánh giá

| Tiêu chí                    |  Kết quả |
| --------------------------- | -------: |
| Mức độ hoàn thành công việc |     100% |
| Mức độ đáp ứng deadline     |     100% |
| Điểm tổng hợp               | **100%** |
| Xếp loại                    |  **Tốt** |

**Nhận xét chung:** Em hoàn thành đầy đủ nhiệm vụ chuyên môn và trách nhiệm trưởng nhóm trong tuần 2. Trọng tâm tiếp theo của em là chuyển baseline tài liệu thành kiến trúc và kế hoạch lập trình có thể kiểm thử được.

### 2. Thành viên Nhật

#### 2.1. Công việc đã thực hiện

- Khảo sát các chức năng quản lý tài liệu có thể tái sử dụng trên Odoo 19 Community.
- Kiểm tra các module `base`, `mail`, `documents`, `knowledge` và model `ir.attachment`.
- Xây dựng bảng phân loại chức năng Native/Custom.
- Đối chiếu PFR-01 đến PFR-07 với khả năng native của Odoo.
- Bổ sung các tệp evidence kiểm tra module và `ir.attachment`.
- Hoàn thiện Pull Request #13 với 5 commit và đã được merge.

#### 2.2. Ưu điểm

- Nội dung khảo sát bám sát nền tảng kỹ thuật thực tế thay vì giả định Odoo Community có sẵn ứng dụng Documents.
- Có evidence đi kèm cho kết luận kỹ thuật.
- Phân biệt được phần có thể tái sử dụng và phần nhóm phải phát triển custom.
- Tiếp nhận review và cập nhật tài liệu đến khi thống nhất với phạm vi chung.

#### 2.3. Hạn chế

- Quá trình hoàn thiện cần nhiều commit hiệu chỉnh trước khi đạt trạng thái cuối.
- Cần chuyển kết quả khảo sát thành danh sách model, field, XML ID và API cụ thể phục vụ lập trình.
- Cần tham gia kiểm thử tích hợp để chứng minh việc tái sử dụng `ir.attachment` hoạt động đúng trong add-on mới.

#### 2.4. Kết quả đánh giá

| Tiêu chí                    |   Kết quả |
| --------------------------- | --------: |
| Mức độ hoàn thành công việc |       95% |
| Mức độ đáp ứng deadline     |      100% |
| Điểm tổng hợp               | **96,5%** |
| Xếp loại                    |   **Tốt** |

**Nhận xét chung:** Nhật hoàn thành tốt nhiệm vụ khảo sát native Odoo và cung cấp được căn cứ kỹ thuật cần thiết. Kết quả này là nền tảng trực tiếp cho thiết kế add-on ở tuần tiếp theo.

### 3. Dương Vĩnh Hưng

#### 3.1. Công việc đã thực hiện

- Phân tích actor và nhu cầu nghiệp vụ của phân hệ Documents.
- Xây dựng danh sách yêu cầu chức năng ứng viên.
- Đề xuất mức độ ưu tiên MoSCoW và phạm vi MVP.
- Đề xuất PFR-06 làm chức năng AI cho MVP.
- Xây dựng ma trận truy vết yêu cầu.
- Hoàn thiện Pull Request #9 qua 3 commit và đã được merge.

#### 3.2. Ưu điểm

- Tài liệu có cấu trúc rõ, bao quát actor, chức năng, ưu tiên và truy vết.
- Phạm vi đề xuất cuối cùng phù hợp với quyết định của nhóm.
- Tiếp nhận phản hồi và sửa tài liệu theo từng vòng review.
- Hoàn thành nhiệm vụ sớm hơn các đầu việc còn lại trong tuần.

#### 3.3. Hạn chế

- Một số nội dung ban đầu còn mang tính đề xuất, chưa phân biệt rõ quyết định đã chốt và vấn đề còn chờ xác nhận.
- Cần chuyển yêu cầu mức cao thành user story, business rule và test case đủ chi tiết cho lập trình.
- Cần cập nhật ma trận truy vết khi mã nguồn và test case được tạo ở tuần tiếp theo.

#### 3.4. Kết quả đánh giá

| Tiêu chí                    |   Kết quả |
| --------------------------- | --------: |
| Mức độ hoàn thành công việc |       95% |
| Mức độ đáp ứng deadline     |      100% |
| Điểm tổng hợp               | **96,5%** |
| Xếp loại                    |   **Tốt** |

**Nhận xét chung:** Hưng hoàn thành tốt phần phân tích yêu cầu chức năng và tạo được baseline để nhóm phát triển. Tuần tiếp theo cần tiếp tục duy trì truy vết giữa yêu cầu, mã nguồn và kiểm thử.

### 4. Nguyễn Trọng Sơn

#### 4.1. Công việc đã thực hiện trong tuần 2

- Phân tích loại tài liệu được hỗ trợ bởi chức năng AI.
- Xác định đầu vào, đầu ra và dữ liệu mẫu.
- Xây dựng hướng baseline cho phân loại tài liệu và đề xuất thư mục.
- Đề xuất tiêu chí đánh giá kết quả AI.
- Thiết kế bước người dùng xác nhận trước khi áp dụng kết quả AI.
- Hoàn thiện Pull Request #18 và đã được merge.

#### 4.2. Ưu điểm

- Đã thực hiện nhiệm vụ mới của tuần 2 và cung cấp sản phẩm riêng cho PFR-06.
- Nội dung cuối cùng phù hợp với quyết định chỉ chọn một chức năng AI cho MVP.
- Có đề cập human-in-the-loop, không cho phép hệ thống tự động áp dụng kết quả AI mà không có xác nhận.
- Hoàn thành sản phẩm và đưa vào nhánh chính trước thời điểm tổng hợp báo cáo.

#### 4.3. Hạn chế

- Đã tạo nhiều Pull Request liên tiếp (#12, #14, #15, #16, #17) rồi đóng trước khi Pull Request #18 được merge, làm lịch sử review bị phân tán.
- Sản phẩm cuối cùng chỉ có một commit nên chưa thể hiện rõ quá trình xây dựng và tự kiểm tra theo từng bước.
- Nội dung hiện mới dừng ở mức yêu cầu; chưa có dữ liệu mẫu, mã baseline, checkpoint hoặc kết quả đánh giá thực nghiệm.
- Cần cải thiện kỷ luật branch và chỉ tạo Pull Request mới khi nhánh đã được kiểm tra tương đối hoàn chỉnh.

#### 4.4. Kết quả đánh giá tuần 2

| Tiêu chí                    | Kết quả |
| --------------------------- | ------: |
| Mức độ hoàn thành công việc |     90% |
| Mức độ đáp ứng deadline     |    100% |
| Điểm tổng hợp               | **93%** |
| Xếp loại                    | **Tốt** |

**Nhận xét chung:** Em ghi nhận đóng góp của Sơn trong tuần 2 vì đã hoàn thành tài liệu AI và sản phẩm cuối cùng được merge. Tuy nhiên, Sơn cần chứng minh năng lực triển khai thực tế ở giai đoạn xây dựng baseline, dữ liệu và kiểm thử AI.

#### 4.5. Tồn đọng bài cá nhân tuần 1

Đánh giá bài cá nhân tuần 1 của Sơn không thay đổi. Em xác định bài đã nộp sao chép phần lớn cấu trúc, mã nguồn, tài liệu, kiểm thử và minh chứng từ bài cá nhân của em. Vì vậy, em vẫn không nghiệm thu bài cá nhân tuần 1 và chỉ ghi nhận phần thao tác GitHub/Jira như trong Report W1.

Việc Sơn hoàn thành KAN-26 trong tuần 2 được ghi nhận riêng, nhưng không thay thế yêu cầu phải giải quyết bài cá nhân tuần 1 và không làm thay đổi kết luận về tính độc lập của bài đã nộp trước đó.

### 5. Võ Nguyễn Anh Chương

#### 5.1. Công việc đã thực hiện trong tuần 2

- Phân tích nhóm người dùng và xây dựng ma trận quyền dự kiến.
- Xác định yêu cầu về lưu trữ, phiên bản và retention.
- Phân tích các rủi ro bảo mật SEC-R01 đến SEC-R06.
- Xây dựng tiêu chí chấp nhận DOC-AC-01 đến DOC-AC-07.
- Đồng bộ yêu cầu bảo mật với PFR-06 và chuyển PFR-07 sang giai đoạn sau.
- Hoàn thiện Pull Request #10 qua 3 commit và đã được merge.

#### 5.2. Ưu điểm

- Hoàn thành đúng phạm vi nhiệm vụ bảo mật và tiêu chí chấp nhận.
- Nội dung có mã hóa yêu cầu rõ ràng, thuận lợi cho truy vết và kiểm thử.
- Tiếp nhận review và điều chỉnh các nội dung chưa được nhóm chốt.
- Phân biệt được yêu cầu bắt buộc hiện tại và chỉ tiêu còn chờ quyết định.

#### 5.3. Hạn chế

- Ma trận quyền hiện mới là thiết kế; chưa được kiểm chứng bằng ACL và Record Rule thực tế.
- Một số chính sách như retention, kế thừa quyền và chỉ tiêu hiệu năng vẫn cần quyết định chi tiết trước khi code.
- Cần chuyển DOC-AC thành test case và automated test ở giai đoạn triển khai.

#### 5.4. Kết quả đánh giá tuần 2

| Tiêu chí                    |   Kết quả |
| --------------------------- | --------: |
| Mức độ hoàn thành công việc |       95% |
| Mức độ đáp ứng deadline     |      100% |
| Điểm tổng hợp               | **96,5%** |
| Xếp loại                    |   **Tốt** |

**Nhận xét chung:** Chương hoàn thành tốt nhiệm vụ được giao trong dự án Documents tuần 2. Tài liệu bảo mật và tiêu chí chấp nhận đã được merge và có thể sử dụng để xây dựng phân quyền, test case trong giai đoạn tiếp theo.

#### 5.5. Tồn đọng bài cá nhân tuần 1

Chương đã nộp lại bài cá nhân qua Pull Request #19, nhưng em chưa nghiệm thu vì sản phẩm còn thiếu các đầu ra quan trọng:

- Pull Request ghi Labs 1–8 nhưng chưa có module workflow nâng cao/Lab 7–8.
- Chưa có `TEST_REPORT.md`, log chạy test và ảnh minh chứng kết quả chính.
- `TEST_PLAN.md` đánh dấu nhiều trường hợp Pass nhưng chưa có bằng chứng chạy tương ứng.
- Mã nguồn hiện có 5 automated test nhưng chưa lưu kết quả `0 failed, 0 error(s)` trên database sạch.
- README nêu P2P, O2C và MRP nhưng chưa có minh chứng đi kèm.
- Tiêu đề Pull Request chưa liên kết mã Task Jira.

Chương phải bổ sung các nội dung cốt lõi và cung cấp kết quả kiểm thử thực tế trước khi em nghiệm thu bài cá nhân tuần 1.

## VI. Tổng hợp đánh giá tuần 2

| STT | Thành viên           | Công việc (70%) | Deadline (30%) |  Tổng hợp | Xếp loại         | Tồn đọng tuần 1      |
| --: | -------------------- | --------------: | -------------: | --------: | ---------------- | -------------------- |
|   1 | Trương Anh Tuấn      |            100% |           100% |  **100%** | Tốt              | Không                |
|   2 | Nhật                 |             95% |           100% | **96,5%** | Tốt              | Đã hoàn thành        |
|   3 | Dương Vĩnh Hưng      |             95% |           100% | **96,5%** | Tốt              | Đã hoàn thành        |
|   4 | Nguyễn Trọng Sơn     |             90% |           100% |   **93%** | Tốt trong Week 2 | Chưa được nghiệm thu |
|   5 | Võ Nguyễn Anh Chương |             95% |           100% | **96,5%** | Tốt trong Week 2 | Chưa hoàn thành      |

Điểm tuần 2 phản ánh phần đóng góp vào dự án Documents, không thay thế kết quả đánh giá bài cá nhân tuần 1. Vì vậy, Sơn và Chương được ghi nhận phần việc tuần 2 nhưng vẫn phải xử lý các tồn đọng cá nhân riêng.

## VII. Tồn đọng và rủi ro của nhóm

### 7.1. Tồn đọng của dự án Documents

- Chưa có add-on `erp_documents_student` có thể cài đặt trên Odoo 19 Community.
- Chưa chốt đầy đủ model, field, state, relation và XML ID.
- Chưa triển khai bảy chức năng PFR-01 đến PFR-07 bằng mã nguồn; increment đầu tiên ưu tiên PFR-01, PFR-02, PFR-04 và PFR-06.
- Chưa có ACL, Record Rule và kiểm thử phân quyền thực tế.
- Chưa có bộ dữ liệu AI, baseline, checkpoint và kết quả đánh giá.
- Chưa hoàn thành G0 cho DOC-AI-02: ba schema metadata, dữ liệu và nhãn field/value/span, baseline, ablation, metric và tài nguyên huấn luyện vẫn chưa được chốt.
- Chưa có automated test, kiểm thử tích hợp hoặc quy trình CI.
- Một số chính sách chi tiết về retention, kế thừa quyền, hiệu năng và metadata vẫn chưa được chốt.

### 7.2. Tồn đọng từ tuần 1

- Bài cá nhân của Sơn vẫn chưa được nghiệm thu do sao chép phần lớn bài của em và chưa chứng minh quá trình thực hiện độc lập.
- Bài cá nhân của Chương đã nộp lại nhưng còn thiếu workflow nâng cao, báo cáo kiểm thử, log và minh chứng thực tế.

### 7.3. Rủi ro

- Nhóm có thể nhầm việc hoàn thành tài liệu với hoàn thành sản phẩm phần mềm.
- Nếu chưa chốt model và quyền truy cập trước khi code, các nhánh chức năng dễ xung đột.
- DOC-AI-01 và DOC-AI-02 có nguy cơ chỉ dừng ở mô tả nếu nhóm không sớm đánh giá tính khả thi dữ liệu, khóa protocol và xây dựng baseline đo được.
- Mức sàn dữ liệu 2.000 tài liệu cho DOC-AI-01 và 500 tài liệu cho DOC-AI-02 có thể vượt khả năng hiện tại; nếu chưa đủ dữ liệu hợp pháp, nhóm phải ghi nhận chưa đủ điều kiện huấn luyện tại G0, không dùng dữ liệu test tự sinh để tuyên bố đạt.
- Tồn đọng tuần 1 của Sơn và Chương có thể kéo dài và ảnh hưởng khả năng thực hiện nhiệm vụ kỹ thuật ở giai đoạn sau.
- Việc tạo nhiều Pull Request thay thế nhau làm phân tán lịch sử review và khó truy vết.

## VIII. Kế hoạch tuần tiếp theo

### 8.1. Thứ tự triển khai

Nhóm thực hiện theo thứ tự sau để tránh code trước khi thống nhất thiết kế:

1. Đồng bộ tài liệu với phạm vi cuối cùng gồm PFR-01 đến PFR-07 và hai chức năng AI bắt buộc.
2. Hoàn thành G0: chốt edition, model, field, state, relation, XML ID, storage, version, retention, quyền, queue và Definition of Done.
3. Khởi tạo add-on `erp_documents_student` có thể cài đặt trên database sạch.
4. Triển khai increment đầu tiên gồm PFR-01, PFR-02, PFR-04 và PFR-06.
5. Hoàn thành thiết kế G0 cho PFR-03, PFR-05 và PFR-07 để các increment tiếp theo không phải thay đổi kiến trúc nền.
6. Viết automated test cho model, constraint, quyền, phiên bản, idempotency và các luồng AI.
7. Nghiệm thu theo DOC-AC, cập nhật ma trận truy vết và giữ bằng chứng chạy từ checkout sạch.

### 8.2. Phân công dự kiến

| Thành viên           | Nhiệm vụ chính                                                                   | Kết quả bắt buộc                                                               |
| -------------------- | -------------------------------------------------------------------------------- | ------------------------------------------------------------------------------ |
| Trương Anh Tuấn      | Chốt G0, kiến trúc, module skeleton, tích hợp, review và release                 | Thiết kế được duyệt; add-on cài được; phạm vi bảy chức năng được truy vết      |
| Nhật                 | Tích hợp `ir.attachment`, kiểm tra native API, PFR-02 và thiết kế nền cho PFR-03 | Upload/đọc tài liệu hoạt động; phương án phiên bản bất biến được chốt          |
| Dương Vĩnh Hưng      | Mô hình thư mục PFR-01, business rule và thiết kế vòng đời PFR-05                | Model/view thư mục, chặn cycle và phương án archive/retention có test          |
| Võ Nguyễn Anh Chương | ACL, Record Rule, PFR-04 và tiêu chí bảo mật cho cả bảy luồng                    | Ma trận quyền được kiểm chứng bằng ordinary-user automated test                |
| Nguyễn Trọng Sơn     | G0 dữ liệu cho DOC-AI-01 và DOC-AI-02; baseline DOC-AI-01; schema DOC-AI-02      | Data feasibility, protocol, baseline có metric và tối thiểu ba schema metadata |

### 8.3. Yêu cầu quản lý

- Mỗi task phải có mô tả, đầu vào, đầu ra, Acceptance Criteria và dependency rõ ràng trên Jira.
- Mỗi chức năng dùng branch riêng từ `main` mới nhất.
- Commit và Pull Request phải chứa mã Jira.
- Thành viên tự kiểm tra trước khi chuyển task sang In Review.
- Không tự merge; trưởng nhóm merge sau khi kiểm tra.
- Không tạo nhiều Pull Request thay thế cho cùng một lỗi nhỏ; tiếp tục cập nhật đúng branch và PR đang review.
- Tồn đọng bài cá nhân của Sơn và Chương được xử lý trên task riêng, không trộn vào mã nguồn dự án Documents.

## IX. Kết luận

Nhóm đã hoàn thành 100% kế hoạch phân tích và khởi tạo của tuần 2. Năm nhiệm vụ KAN-23 đến KAN-27 đều có sản phẩm và Pull Request được merge. Sau khi đối chiếu đầy đủ bộ yêu cầu giảng viên, nhóm xác nhận phạm vi cuối cùng gồm PFR-01 đến PFR-07; PFR-06 / DOC-AI-01 được ưu tiên triển khai trước và PFR-07 / DOC-AI-02 được triển khai ở increment tiếp theo nhưng vẫn là yêu cầu bắt buộc.

Tuy nhiên, tiến độ toàn dự án mới ở mức 35% vì nhóm chưa xây dựng add-on có thể cài đặt, chưa hoàn thành G0 kỹ thuật và chưa triển khai hoặc kiểm thử bảy chức năng bắt buộc. Tuần tiếp theo phải ưu tiên khóa thiết kế nền, tạo mã nguồn chạy được và chuẩn bị dữ liệu có thể kiểm chứng cho cả hai chức năng AI.

Đối với tồn đọng tuần 1, đánh giá bài cá nhân của Sơn vẫn giữ nguyên và chưa được nghiệm thu. Bài cá nhân Chương mới nộp lại cũng chưa đạt yêu cầu do thiếu workflow nâng cao, báo cáo kiểm thử và minh chứng thực tế. Hai tồn đọng này được theo dõi riêng và không làm mất phần đóng góp thực tế của Sơn, Chương trong dự án Documents tuần 2.
