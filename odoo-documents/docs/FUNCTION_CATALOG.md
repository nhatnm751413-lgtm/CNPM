# FUNCTION CATALOG – ODOO DOCUMENTS

## 1. Thông tin tài liệu

- **Dự án:** Odoo Documents
- **Add-on dự kiến:** `erp_documents_student`
- **Task Jira:** KAN-28
- **Phiên bản:** 1.0
- **Ngày cập nhật:** 24/12/2026
- **Trạng thái:** Danh mục chức năng chính thức – đã chốt thứ tự triển khai

## 2. Mục đích

Tài liệu này khai báo danh mục chức năng chính thức của phân hệ Odoo Documents, xác định mã truy vết, Main Flow, loại triển khai, người phụ trách, thứ tự thực hiện và Acceptance Criteria tương ứng.

Cả bảy chức năng trong danh mục đều thuộc phạm vi bắt buộc cuối cùng. Cột Increment chỉ thể hiện thứ tự triển khai, không dùng để loại bỏ yêu cầu khỏi dự án.

## 3. Quy ước phân loại

- **Native:** Tận dụng trực tiếp khả năng sẵn có của Odoo Community.
- **Native + Custom:** Tận dụng thành phần Odoo nhưng cần bổ sung model, quy tắc hoặc giao diện.
- **Custom:** Nhóm tự xây dựng trong add-on `erp_documents_student`.
- **Custom + AI:** Chức năng custom có kết nối với AI chạy trên hạ tầng nội bộ.
- **Specified:** Đã được đặc tả nhưng chưa được xác nhận là đã lập trình hoàn chỉnh.
- **Implemented:** Đã lập trình, kiểm thử và có minh chứng.
- **Accepted:** Đã đáp ứng Acceptance Criteria và được nghiệm thu.

## 4. Danh mục chức năng chính thức

| PFR    | Requirement | Main Flow | Tên chức năng                             | Actor chính             | Loại triển khai | Increment   | Phụ trách chính      | Acceptance | Trạng thái |
| ------ | ----------- | --------- | ----------------------------------------- | ----------------------- | --------------- | ----------- | -------------------- | ---------- | ---------- |
| PFR-01 | DOC-FR-01   | DOC-MF-01 | Quản lý cây thư mục và di chuyển tài liệu | End-User                | Custom          | Increment 1 | Dương Vĩnh Hưng      | DOC-AC-01  | Specified  |
| PFR-02 | DOC-FR-02   | DOC-MF-02 | Tải lên và quản lý nội dung tài liệu      | End-User                | Native + Custom | Increment 1 | Nguyễn Nhật          | DOC-AC-02  | Specified  |
| PFR-03 | DOC-FR-03   | DOC-MF-03 | Quản lý phiên bản tài liệu                | End-User                | Custom          | Increment 2 | Trương Anh Tuấn      | DOC-AC-03  | Specified  |
| PFR-04 | DOC-FR-04   | DOC-MF-04 | Chia sẻ, tìm kiếm và truy cập theo quyền  | End-User, Administrator | Native + Custom | Increment 1 | Võ Nguyễn Anh Chương | DOC-AC-04  | Specified  |
| PFR-05 | DOC-FR-05   | DOC-MF-05 | Lưu trữ, thu hồi quyền và xóa tài liệu    | End-User, Administrator | Custom          | Increment 2 | Võ Nguyễn Anh Chương | DOC-AC-05  | Specified  |
| PFR-06 | DOC-FR-06   | DOC-MF-06 | AI phân loại tài liệu và đề xuất thư mục  | End-User, Reviewer      | Custom + AI     | Increment 1 | Nguyễn Trọng Sơn     | DOC-AC-06  | Specified  |
| PFR-07 | DOC-FR-07   | DOC-MF-07 | AI trích xuất metadata theo schema        | End-User, Reviewer      | Custom + AI     | Increment 2 | Nguyễn Trọng Sơn     | DOC-AC-07  | Specified  |

## 5. Mô tả chức năng

### 5.1. PFR-01 – Quản lý cây thư mục

- Tạo, đổi tên và tổ chức thư mục.
- Hiển thị cấu trúc thư mục cha – con.
- Di chuyển tài liệu giữa các thư mục khi người dùng có quyền.
- Ngăn tạo cấu trúc vòng lặp hoặc di chuyển vào thư mục không hợp lệ.
- Không coi thư mục là đường dẫn vật lý trực tiếp trên máy chủ.

### 5.2. PFR-02 – Tải lên và quản lý nội dung

- Tải tài liệu lên hệ thống thông qua `ir.attachment`.
- Lưu thông tin tên, loại tệp, dung lượng và người tải lên.
- Kiểm tra định dạng, kích thước và quyền tại phía server.
- Tạo bản xem trước Markdown có khả năng truy vết, giữ nguyên
  tệp gốc và phân biệt trạng thái tải lên với trạng thái parse.
- Không cho phép dữ liệu tải lên vượt qua quy tắc bảo mật.

### 5.3. PFR-03 – Quản lý phiên bản

- Tạo phiên bản mới mà không ghi đè lịch sử.
- Xác định phiên bản hiện hành.
- Cho phép xem danh sách phiên bản theo quyền.
- Gắn kết quả AI với đúng phiên bản và input snapshot.
- Không làm mất nội dung lịch sử khi cập nhật tài liệu.

### 5.4. PFR-04 – Chia sẻ, tìm kiếm và truy cập theo quyền

- Tìm kiếm tài liệu theo thông tin được phép xem.
- Chia sẻ tài liệu cho người dùng hoặc nhóm được xác định.
- Kiểm tra quyền đọc, sửa, tải xuống và chia sẻ ở phía server.
- Không sử dụng việc ẩn nút giao diện để thay thế ACL hoặc record rule.
- Không để kết quả tìm kiếm làm lộ metadata của tài liệu không có quyền.

### 5.5. PFR-05 – Lưu trữ, thu hồi và xóa

- Chuyển tài liệu sang trạng thái lưu trữ.
- Thu hồi quyền truy cập đã cấp.
- Xóa tài liệu theo chính sách vòng đời được phê duyệt.
- Vô hiệu hóa kết quả AI hoặc chỉ mục liên quan khi quyền bị thu hồi.
- Ngăn retry job làm sống lại dữ liệu đã bị vô hiệu hóa.

### 5.6. PFR-06 – AI phân loại và đề xuất thư mục

- Phân loại tài liệu theo taxonomy đã được phê duyệt.
- Đề xuất thư mục đích và độ tin cậy.
- Cho phép Reviewer chấp nhận, chỉnh sửa hoặc từ chối.
- Trả về trạng thái `abstained` khi không đủ căn cứ.
- Không tự động di chuyển tài liệu hoặc thay đổi ACL.
- Toàn bộ suy luận phải chạy trên hạ tầng nội bộ.

### 5.7. PFR-07 – AI trích xuất metadata

- Trích xuất metadata theo schema của từng loại tài liệu.
- Trả về giá trị, nguồn bằng chứng và độ tin cậy.
- Cho phép Reviewer xác nhận, chỉnh sửa hoặc từ chối.
- Hỗ trợ trường hợp schema hoặc loại tài liệu chưa từng xuất hiện.
- Không tự động ghi đè dữ liệu nghiệp vụ khi chưa được xác nhận.
- Phải hoàn thành G0 về schema, dữ liệu, baseline và metric trước khi code hoặc train.

## 6. Phụ thuộc giữa các chức năng

| Chức năng | Phụ thuộc chính                                                                                               |
| --------- | ------------------------------------------------------------------------------------------------------------- |
| PFR-01    | Model thư mục và cơ chế phân quyền                                                                            |
| PFR-02    | `ir.attachment`, PFR-01 và kiểm tra tệp                                                                       |
| PFR-03    | PFR-02 và model phiên bản                                                                                     |
| PFR-04    | ACL, record rule, nhóm quyền và PFR-01                                                                        |
| PFR-05    | PFR-03, PFR-04 và chính sách vòng đời                                                                         |
| PFR-06    | PFR-01, PFR-02, PFR-04, nền tảng phiên bản tối thiểu của PFR-03, input snapshot, taxonomy và Local AI Service |
| PFR-07    | PFR-02, PFR-03, PFR-04, metadata schema và Local AI Service                                                   |

## 7. Phân công Main Flow

Mỗi thành viên chịu trách nhiệm chính ít nhất một Main Flow và phải nắm được actor, trigger, main path, exception path và kết quả đầu ra của luồng mình phụ trách.

| Thành viên           | Main Flow phụ trách    |
| -------------------- | ---------------------- |
| Dương Vĩnh Hưng      | DOC-MF-01              |
| Nguyễn Nhật          | DOC-MF-02              |
| Trương Anh Tuấn      | DOC-MF-03              |
| Võ Nguyễn Anh Chương | DOC-MF-04 và DOC-MF-05 |
| Nguyễn Trọng Sơn     | DOC-MF-06 và DOC-MF-07 |

Việc phân công nhiều hơn một Main Flow không đồng nghĩa với đánh giá đóng góp cao hơn. Mức đóng góp được đánh giá theo chất lượng sản phẩm, mức độ làm chủ và khả năng giải thích phần việc.

## 8. Ma trận truy vết tổng quát

| Requirement | Main Flow | Acceptance Criteria | Tài liệu chi tiết            |
| ----------- | --------- | ------------------- | ---------------------------- |
| DOC-FR-01   | DOC-MF-01 | DOC-AC-01           | `FUNCTIONAL_REQUIREMENTS.md` |
| DOC-FR-02   | DOC-MF-02 | DOC-AC-02           | `FUNCTIONAL_REQUIREMENTS.md` |
| DOC-FR-03   | DOC-MF-03 | DOC-AC-03           | `FUNCTIONAL_REQUIREMENTS.md` |
| DOC-FR-04   | DOC-MF-04 | DOC-AC-04           | `SECURITY_AND_ACCEPTANCE.md` |
| DOC-FR-05   | DOC-MF-05 | DOC-AC-05           | `SECURITY_AND_ACCEPTANCE.md` |
| DOC-FR-06   | DOC-MF-06 | DOC-AC-06           | `AI_REQUIREMENTS.md`         |
| DOC-FR-07   | DOC-MF-07 | DOC-AC-07           | `AI_REQUIREMENTS.md`         |

## 9. Quy tắc cập nhật trạng thái

Một chức năng chỉ được chuyển từ `Specified` sang `Implemented` khi:

1. Mã nguồn đã được đưa lên Pull Request.
2. Add-on cài đặt hoặc nâng cấp thành công.
3. Kiểm thử chức năng và bảo mật liên quan đã chạy.
4. Có minh chứng phù hợp.
5. Không còn lỗi nghiêm trọng trong phạm vi chức năng.

Chức năng chỉ được chuyển sang `Accepted` sau khi đáp ứng đầy đủ Acceptance Criteria và được nhóm trưởng nghiệm thu.
