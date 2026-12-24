# PROJECT SCOPE – ODOO DOCUMENTS

## 1. Thông tin tài liệu

- **Dự án:** Odoo Documents
- **Add-on dự kiến:** `erp_documents_student`
- **Nền tảng:** Odoo 19.0 Community
- **Task Jira:** KAN-28
- **Trạng thái:** Baseline phạm vi v1.0 – nhóm trưởng chốt, chờ giảng viên nghiệm thu
- **Ngày cập nhật:** 24/12/2026

## 2. Software Project Vision

Xây dựng một phân hệ quản lý tài liệu trên Odoo 19 Community, hỗ trợ người dùng tổ chức, tải lên, quản lý phiên bản, chia sẻ, tìm kiếm, lưu trữ và kiểm soát quyền truy cập đối với tài liệu.

Hệ thống đồng thời tích hợp AI chạy trên hạ tầng nội bộ để hỗ trợ phân loại tài liệu, đề xuất thư mục và trích xuất metadata. Kết quả AI chỉ mang tính đề xuất và phải được con người kiểm tra trước khi áp dụng.

## 3. Vấn đề cần giải quyết

Odoo 19 Community không cung cấp sẵn ứng dụng Documents tương đương bản Enterprise trong kho public mà nhóm đang sử dụng. Vì vậy, nhóm cần xây dựng add-on riêng dựa trên các thành phần nền tảng của Odoo như:

- `base`
- `mail`
- `ir.attachment`

Phân hệ phải bảo đảm:

- Tài liệu được tổ chức và quản lý có cấu trúc.
- Quyền truy cập được kiểm tra ở phía server.
- Lịch sử phiên bản không bị mất.
- Kết quả AI có thể truy vết và được con người xác nhận.
- Không gửi dữ liệu tài liệu đến dịch vụ AI cloud bên thứ ba.

## 4. Mục tiêu dự án

1. Xây dựng cây thư mục và khả năng tổ chức tài liệu.
2. Hỗ trợ tải lên và quản lý nội dung tài liệu.
3. Theo dõi và quản lý các phiên bản tài liệu.
4. Kiểm soát việc xem, chia sẻ, tìm kiếm và tải tài liệu theo quyền.
5. Hỗ trợ lưu trữ, thu hồi quyền và xóa tài liệu có kiểm soát.
6. Tích hợp AI phân loại tài liệu và đề xuất thư mục.
7. Tích hợp AI trích xuất metadata theo schema tài liệu.
8. Có kiểm thử chức năng, bảo mật và tiêu chí nghiệm thu tương ứng.

## 5. Đối tượng sử dụng

### 5.1. End-User

- Tạo thư mục và tổ chức tài liệu.
- Tải tài liệu lên hệ thống.
- Xem, tìm kiếm và tải xuống tài liệu được cấp quyền.
- Yêu cầu AI phân loại hoặc trích xuất metadata.
- Xem và phản hồi đề xuất AI.

### 5.2. Reviewer

- Kiểm tra kết quả do AI đề xuất.
- Chấp nhận, chỉnh sửa hoặc từ chối kết quả.
- Kiểm tra tính phù hợp của thư mục đích và metadata.
- Không được vượt qua các quy tắc phân quyền của hệ thống.

### 5.3. Administrator

- Quản lý cấu hình, nhóm quyền và chính sách truy cập.
- Theo dõi lỗi, nhật ký và trạng thái xử lý.
- Không mặc nhiên thay thế Reviewer trong quá trình duyệt nghiệp vụ.

### 5.4. Local AI Service

- Nhận dữ liệu đầu vào đã được hệ thống kiểm tra quyền.
- Thực hiện suy luận trên hạ tầng nội bộ.
- Trả về nhãn, thư mục đề xuất, metadata, độ tin cậy và thông tin truy vết.
- Không trực tiếp sửa tài liệu, di chuyển tệp hoặc thay đổi ACL.

## 6. Phạm vi chức năng bắt buộc cuối cùng

| Mã        | Chức năng                                 | Main Flow |
| --------- | ----------------------------------------- | --------- |
| DOC-FR-01 | Quản lý cây thư mục và di chuyển tài liệu | DOC-MF-01 |
| DOC-FR-02 | Tải lên và quản lý nội dung tài liệu      | DOC-MF-02 |
| DOC-FR-03 | Quản lý phiên bản tài liệu                | DOC-MF-03 |
| DOC-FR-04 | Chia sẻ, tìm kiếm và truy cập theo quyền  | DOC-MF-04 |
| DOC-FR-05 | Lưu trữ, thu hồi quyền và xóa tài liệu    | DOC-MF-05 |
| DOC-FR-06 | AI phân loại tài liệu và đề xuất thư mục  | DOC-MF-06 |
| DOC-FR-07 | AI trích xuất metadata theo schema        | DOC-MF-07 |

Cả bảy chức năng đều thuộc phạm vi bắt buộc cuối cùng của dự án. Thứ tự triển khai không làm thay đổi nghĩa vụ hoàn thành các yêu cầu này.

## 7. Thứ tự triển khai

### 7.1. Increment đầu tiên

- DOC-FR-01 – Quản lý thư mục.
- DOC-FR-02 – Tải lên tài liệu.
- DOC-FR-04 – Truy cập theo quyền.
- DOC-FR-06 – AI phân loại và đề xuất thư mục.

**Điều kiện kỹ thuật:** Increment 1 phải xây dựng nền tảng
quản lý phiên bản tối thiểu, định danh phiên bản hiện hành,
input snapshot và cơ chế kiểm tra quyền để phục vụ DOC-AI-01.
Chức năng quản lý, so sánh và lựa chọn phiên bản hoàn chỉnh
(DOC-FR-03) được tiếp tục triển khai ở Increment 2.

### 7.2. Increment tiếp theo

- DOC-FR-03 – Quản lý phiên bản.
- DOC-FR-05 – Lưu trữ, thu hồi và xóa.
- DOC-FR-07 – AI trích xuất metadata.

Các chức năng ở increment tiếp theo vẫn thuộc phạm vi bắt buộc, không phải là chức năng bị loại khỏi dự án.

## 8. Giới hạn dự án

- Không phụ thuộc vào ứng dụng `documents` của Odoo Enterprise khi chưa có quyền sử dụng hợp lệ.
- Không gọi API AI cloud bên thứ ba.
- AI không được tự động thay đổi ACL, nội dung gốc hoặc vị trí tài liệu.
- Không cam kết nhận dạng hoàn hảo mọi định dạng và mọi chất lượng tài liệu.
- Không triển khai hệ thống DLP cấp doanh nghiệp trong phạm vi hiện tại.
- Không sử dụng dịch vụ lưu trữ ngoài chưa được nhóm và giảng viên phê duyệt.
- Không mở public attachment bằng `access_token` để thay thế cơ chế ACL nội bộ.
- Không lập trình hoặc huấn luyện AI khi dữ liệu, schema, baseline và tiêu chí đánh giá chưa qua cổng G0.

## 9. Ràng buộc kỹ thuật và nghiệp vụ

- Hệ thống chạy trên Odoo 19.0 Community và PostgreSQL 15.
- Add-on custom dự kiến có tên `erp_documents_student`.
- Tệp vật lý được quản lý thông qua `ir.attachment`.
- Các model thư mục, phiên bản và đề xuất AI được xây dựng riêng khi cần.
- Kiểm tra phân quyền phải thực hiện ở phía server, không chỉ ẩn nút trên giao diện.
- AI phải chạy nội bộ và có cơ chế Human-in-the-Loop.
- Mỗi kết quả AI phải gắn với đúng tài liệu, phiên bản và input snapshot.
- Việc triển khai phải tuân theo thứ tự G0 đến G4 đã quy định trong bộ yêu cầu.

## 10. Giả định và phụ thuộc

- Nhóm có môi trường Docker đủ để chạy Odoo 19 và PostgreSQL.
- Dữ liệu huấn luyện và kiểm thử AI phải được đánh giá khả thi tại G0.
- Mỗi thành viên chịu trách nhiệm ít nhất một Main Flow và phải hiểu luồng mình phụ trách.
- Thiết kế model, field, state, XML ID, ACL và queue phải được nhóm trưởng duyệt trước khi code.
- Chỉ nhóm trưởng thực hiện merge vào nhánh `main`.

## 11. Điều kiện hoàn thành phạm vi

Phạm vi dự án được xem là hoàn thành khi:

1. Cả DOC-FR-01 đến DOC-FR-07 được triển khai và truy vết tới Main Flow, Acceptance Criteria và kiểm thử tương ứng.
2. Quyền truy cập được kiểm tra bằng kiểm thử phía server.
3. Hai chức năng AI có dữ liệu, baseline, ablation, metric và kết quả đánh giá riêng.
4. Kết quả AI có thể được Reviewer chấp nhận, chỉnh sửa hoặc từ chối.
5. Add-on cài đặt và nâng cấp được trên môi trường Odoo mục tiêu.
6. Tài liệu, mã nguồn, kiểm thử và minh chứng được đưa lên repository chung.

## 12. Tài liệu liên quan

- `docs/FUNCTIONAL_REQUIREMENTS.md`
- `docs/AI_REQUIREMENTS.md`
- `docs/NATIVE_CUSTOM_MAPPING.md`
- `docs/SECURITY_AND_ACCEPTANCE.md`
- `docs/FUNCTION_CATALOG.md`
