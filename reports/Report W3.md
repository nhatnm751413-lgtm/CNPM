# REPORT W3 – BÁO CÁO TIẾN ĐỘ VÀ ĐÁNH GIÁ THÀNH VIÊN

**Học phần:** Công nghệ phần mềm  
**Đề tài:** Phân hệ Documents trên Odoo 19 Community  
**Giai đoạn:** Week 3 – SRS, Main Flow, G0 và khởi tạo add-on  
**Trưởng nhóm:** Trương Anh Tuấn  
**Ngày báo cáo:** 30/12/2026

## I. Mục tiêu tuần 3

Trong tuần 3, nhóm chuyển từ phân tích yêu cầu sang đặc tả hệ thống, xác minh kiến trúc và chuẩn bị nền tảng lập trình. Nhóm thống nhất không lập trình chức năng nghiệp vụ khi các quyết định G0, model, field, quyền và Main Flow chưa đủ rõ.

- Hoàn thiện SRS, AI Context, Use Case và Activity Diagram.
- Đặc tả các Main Flow của phân hệ Documents.
- Chốt các quyết định kỹ thuật G0 ở mức baseline và ghi nhận các quyết định còn mở.
- Xác minh khả năng quản lý thư mục, upload/parse, version, security và AI.
- Khởi tạo add-on `erp_documents_student` ở mức skeleton.
- Review sản phẩm của các thành viên và theo dõi các tồn đọng bài Odoo cá nhân tuần 1.

## II. Kết quả công việc chung

| Task   | Nội dung                                       | Kết quả hiện tại                                                                                                                                      |
| ------ | ---------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------- |
| KAN-32 | Chốt SRS, AI Context và thiết kế G0            | Đang thực hiện; đã có SRS, Main Flow, sơ đồ và G0 Technical Design. G0 chưa đóng hoàn toàn vì còn quyết định và bằng chứng feasibility chưa hoàn tất. |
| KAN-33 | Khởi tạo add-on `erp_documents_student`        | PR #31 đã được review đúng phạm vi skeleton, gồm `__init__.py` và `__manifest__.py`. Chưa có model, view, security hoặc workflow.                     |
| KAN-34 | Xác minh thiết kế quản lý thư mục và Main Flow | Đã hoàn thành trên Jira.                                                                                                                              |
| KAN-35 | Xác minh upload, attachment và parse           | Đã hoàn thành trên Jira.                                                                                                                              |
| KAN-36 | Xác minh version và kiến trúc liên quan        | Đã hoàn thành trên Jira ở phạm vi validation.                                                                                                         |
| KAN-37 | Xác minh security, phân quyền và vòng đời      | Đã hoàn thành trên Jira ở phạm vi validation.                                                                                                         |
| KAN-38 | Xác minh tính khả thi của AI                   | Đã hoàn thành trên Jira ở phạm vi validation; chưa phải bằng chứng AI đã train hoặc chạy production.                                                  |

### Trạng thái kỹ thuật

Nhóm đã có baseline để bắt đầu lập trình, nhưng sản phẩm Documents chưa phải add-on hoàn chỉnh. Các nội dung chưa được xem là đã nghiệm thu gồm model nghiệp vụ, XML ID cuối cùng, ACL/Record Rule thực tế, queue, parser tích hợp và suy luận AI.

## III. Đánh giá thành viên

### 1. Trương Anh Tuấn – Trưởng nhóm

#### Công việc đã thực hiện

- Hoàn thiện và kiểm tra SRS, Main Flow, AI Context, Use Case, Activity Diagram và G0 Technical Design.
- Xác minh thiết kế version, concurrency, queue và các ràng buộc transaction.
- Khởi tạo add-on `erp_documents_student` và tạo PR #31 ở phạm vi skeleton.
- Review PR của các thành viên, đặc biệt là PR Odoo cá nhân của Chương.
- Theo dõi Jira, kiểm tra dependency và tổng hợp báo cáo tuần.

#### Đánh giá

| Tiêu chí                    |   Kết quả |
| --------------------------- | --------: |
| Mức độ hoàn thành công việc |       95% |
| Mức độ đáp ứng deadline     |      100% |
| Điểm tổng hợp               | **96,5%** |
| Xếp loại                    |   **Tốt** |

Em đã hoàn thành phần lớn trách nhiệm điều phối và xây dựng nền kỹ thuật. Phần còn lại là đóng các quyết định G0, tích hợp PR #31 và chuyển thiết kế thành mã nguồn có kiểm thử.

### 2. Nguyễn Minh Nhật

#### Công việc đã thực hiện

- Hoàn thành phần validation upload, attachment và parse thuộc KAN-35.
- Cung cấp căn cứ cho việc sử dụng `ir.attachment` và các giới hạn native của Odoo Community.
- Phối hợp làm rõ các quyết định về version, checksum, bản Markdown dẫn xuất và liên kết với file gốc.

#### Đánh giá

| Tiêu chí                    |   Kết quả |
| --------------------------- | --------: |
| Mức độ hoàn thành công việc |       95% |
| Mức độ đáp ứng deadline     |      100% |
| Điểm tổng hợp               | **96,5%** |
| Xếp loại                    |   **Tốt** |

Nhật đã hoàn thành phần validation được giao. Giai đoạn tiếp theo cần chuyển kết quả validation thành contract/model cụ thể và phối hợp kiểm thử khi add-on bắt đầu có mã nguồn.

### 3. Dương Vĩnh Hưng

#### Công việc đã thực hiện

- Hoàn thành KAN-34 về thiết kế quản lý thư mục và Main Flow.
- Làm rõ cây thư mục, quy tắc di chuyển và các luồng nghiệp vụ liên quan.
- Tiếp nhận review và cập nhật tài liệu theo thiết kế G0 chung.

#### Đánh giá

| Tiêu chí                    |   Kết quả |
| --------------------------- | --------: |
| Mức độ hoàn thành công việc |       95% |
| Mức độ đáp ứng deadline     |      100% |
| Điểm tổng hợp               | **96,5%** |
| Xếp loại                    |   **Tốt** |

Hưng hoàn thành phần validation trong dự án Documents. Khi chuyển sang lập trình, Hưng cần duy trì truy vết từ Main Flow sang model, view, business rule và test case.

### 4. Nguyễn Trọng Sơn

#### Công việc đã thực hiện

- Hoàn thành KAN-38 về validation khả thi của AI phân loại và trích xuất metadata.
- Phân tích input/output, taxonomy, baseline, dữ liệu, metric và các điều kiện G0.
- Ghi nhận giới hạn: validation hiện tại chưa chứng minh AI đã được train, đã có checkpoint hoặc đã chạy trên dữ liệu production.

#### Đánh giá

| Tiêu chí                    |                      Kết quả |
| --------------------------- | ---------------------------: |
| Mức độ hoàn thành công việc |                          90% |
| Mức độ đáp ứng deadline     |                         100% |
| Điểm tổng hợp               |                      **93%** |
| Xếp loại                    | **Tốt trong phạm vi Week 3** |

Sơn đã hoàn thành phần validation AI của dự án Documents. Tuy nhiên, bài Odoo cá nhân tuần 1 của Sơn không có cập nhật mới, chưa có PR/commit/evidence mới để chứng minh đã khắc phục các tồn đọng. Vì vậy, phần Odoo cá nhân của Sơn vẫn chưa được nghiệm thu.

### 5. Võ Nguyễn Anh Chương

#### Công việc đã thực hiện

- Hoàn thành KAN-37 về validation security, phân quyền và vòng đời tài liệu trong dự án Documents.
- Tiếp tục hoàn thiện bài Odoo cá nhân tuần 1 qua PR #19.
- PR #19 hiện có 69 file thay đổi, 2 commit, 1.383 dòng thêm và chưa có automated check trên GitHub.

#### Đánh giá phần Documents

| Tiêu chí                    |                      Kết quả |
| --------------------------- | ---------------------------: |
| Mức độ hoàn thành công việc |                          95% |
| Mức độ đáp ứng deadline     |                         100% |
| Điểm tổng hợp               |                    **96,5%** |
| Xếp loại                    | **Tốt trong phạm vi Week 3** |

Chương hoàn thành phần validation được giao trong dự án Documents. Kết quả này được đánh giá riêng với bài Odoo cá nhân tuần 1.

#### Tình trạng bài Odoo cá nhân tuần 1

PR #19 chưa được nghiệm thu và chưa được merge vì còn các vấn đề sau:

- `TEST_REPORT.md` tham chiếu 17 file minh chứng không tồn tại trong PR.
- Tên file `06_duplicate_quotation..png` không khớp với đường dẫn được ghi trong report.
- Source hiện có khoảng 5 test cho `lab_equipment` và 3 test cho `lab_maintenance`, nhưng `test_run.log` ghi số lượng test khác với source và report.
- Report ghi kết quả `8/8`, trong khi log có thống kê `7 tests` và `5 tests`, cần chạy lại trên đúng commit hiện tại.
- Có file rác `01_module_installed.Identifier` chứa metadata ZoneTransfer của Windows.
- Nhiều nội dung PASS trong report chưa có minh chứng tương ứng.

Em chưa nghiệm thu PR #19. Chương cần sửa trực tiếp trên cùng PR, xóa file metadata, bổ sung minh chứng thật hoặc hạ trạng thái các mục chưa có bằng chứng, chạy lại test và cập nhật report/log cho khớp source.

## IV. Tổng hợp đánh giá

| STT | Thành viên           | Điểm Week 3 | Đóng góp Documents                                             | Tình trạng Odoo cá nhân tuần 1                    |
| --: | -------------------- | ----------: | -------------------------------------------------------------- | ------------------------------------------------- |
|   1 | Trương Anh Tuấn      |   **96,5%** | Hoàn thành phần lớn SRS, G0, architecture validation và review | Đã hoàn thành các phần được giao                  |
|   2 | Nguyễn Minh Nhật     |   **96,5%** | Hoàn thành KAN-35                                              | Không có tồn đọng được ghi nhận                   |
|   3 | Dương Vĩnh Hưng      |   **96,5%** | Hoàn thành KAN-34                                              | Không có tồn đọng được ghi nhận                   |
|   4 | Nguyễn Trọng Sơn     |     **93%** | Hoàn thành KAN-38                                              | Không có cập nhật mới; chưa nghiệm thu            |
|   5 | Võ Nguyễn Anh Chương |   **96,5%** | Hoàn thành KAN-37                                              | PR #19 còn lỗi minh chứng và log; chưa nghiệm thu |

Điểm Week 3 phản ánh đóng góp trong dự án Documents, không thay thế kết quả đánh giá bài Odoo cá nhân tuần 1.

## V. Tồn đọng và rủi ro

- KAN-32 chưa đóng hoàn toàn G0; một số decision và feasibility evidence vẫn còn mở.
- PR #31 mới là skeleton, chưa phải add-on Documents hoàn chỉnh.
- Chưa có model nghiệp vụ, ACL/Record Rule, parser tích hợp, queue và automated test cho Documents.
- Bài Odoo cá nhân của Chương chưa được nghiệm thu do report và evidence không nhất quán.
- Bài Odoo cá nhân của Sơn không có thay đổi mới và vẫn chưa được nghiệm thu.
- Nếu tiếp tục dùng report ghi PASS khi không có evidence, nhóm có rủi ro bị đánh giá là báo cáo không trung thực.

## VI. Kế hoạch tuần tiếp theo

1. Hoàn thiện các quyết định G0 còn mở và cập nhật trạng thái KAN-32.
2. Tích hợp PR #31 sau khi xác nhận đúng base branch và trạng thái merge.
3. Chốt model, field, relation, state và XML ID trước khi lập trình các Main Flow.
4. Viết ACL, Record Rule và automated test cho add-on theo phạm vi đã duyệt.
5. Chương sửa PR #19 bằng bằng chứng thực tế; không giữ các kết quả PASS chưa được kiểm chứng.
6. Sơn phải cung cấp cập nhật độc lập cho bài Odoo cá nhân hoặc ghi rõ trạng thái chưa hoàn thành.
7. Tiếp tục theo dõi riêng bài cá nhân tuần 1, không trộn các sửa chữa cá nhân vào repository Documents chung.

## VII. Kết luận

Trong tuần 3, nhóm đã chuyển từ phân tích sang đặc tả SRS, Main Flow, AI Context, G0 và chuẩn bị add-on. Các thành viên đã hoàn thành các task validation được giao trong dự án Documents, nhưng sản phẩm hiện vẫn ở giai đoạn thiết kế và chuẩn bị nền tảng, chưa phải hệ thống chức năng hoàn chỉnh.

Bài Odoo cá nhân của Chương đã có PR mới nhưng chưa đạt điều kiện nghiệm thu vì minh chứng và log kiểm thử không nhất quán với source. Bài Odoo cá nhân của Sơn không có thay đổi mới và vẫn giữ nguyên trạng thái chưa nghiệm thu. Hai nội dung này tiếp tục được theo dõi riêng, không phủ nhận các đóng góp đã được xác nhận của hai thành viên trong dự án Documents tuần 3.
