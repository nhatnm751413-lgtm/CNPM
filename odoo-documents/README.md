
# Odoo Documents - Phân hệ quản lý tài liệu

## 1. Giới thiệu

Dự án phát triển phân hệ quản lý tài liệu trên nền tảng Odoo 19,
thuộc môn Công nghệ phần mềm.

Mục tiêu là xây dựng hệ thống quản lý tài liệu nội bộ doanh nghiệp,
kết hợp các chức năng native của Odoo, phát triển chức năng custom
và tích hợp phân hệ AI.

## 2. Thành viên nhóm

| Thành viên | Trách nhiệm giai đoạn phân tích |
| --- | --- |
| Trương Anh Tuấn | Nhóm trưởng, xác định phạm vi và tích hợp |
| Nhật | Khảo sát chức năng Odoo native |
| Dương Vĩnh Hưng | Phân tích yêu cầu nghiệp vụ |
| Nguyễn Trọng Sơn | Phân tích yêu cầu và tích hợp AI |
| Võ Nguyễn Anh Chương | Phân quyền, quản lý dữ liệu và nghiệm thu |

## 3. Công nghệ dự kiến

- Odoo 19 Community
- PostgreSQL 15
- Docker và Docker Compose
- Python
- XML
- Git và GitHub
- Jira

Tên addon dự kiến theo tài liệu giảng viên: `erp_documents_student`.

## 4. Định hướng chức năng

- Quản lý tài liệu và thư mục.
- Tìm kiếm và phân loại tài liệu.
- Quản lý metadata và quyền truy cập.
- Tích hợp chức năng AI hỗ trợ xử lý tài liệu.

Danh sách chức năng trên là định hướng ban đầu, chưa phải phạm vi
chính thức. Nhóm sẽ lựa chọn các Requirement phù hợp sau khi khảo sát
và phân tích tài liệu giảng viên.

## 5. Định hướng tích hợp AI

- DOC-AI-01: Phân loại tài liệu và đề xuất vị trí trong cây thư mục.
- DOC-AI-02: Trích xuất metadata theo schema của từng loại tài liệu.

Phạm vi triển khai, dữ liệu đầu vào, đầu ra và phương thức tích hợp
sẽ được thống nhất trong giai đoạn phân tích yêu cầu.

Không sử dụng API AI bên thứ ba.

## 6. Cấu trúc dự án

- `addons/`: Chứa mã nguồn các addon custom.
- `docs/`: Chứa tài liệu phân tích, thiết kế và kiểm thử.
- `README.md`: Giới thiệu dự án và tiến độ triển khai.

## 7. Quy trình phát triển

- Mỗi thành viên thực hiện công việc trên branch riêng.
- Commit và Pull Request phải liên kết với mã Task Jira.
- Không commit trực tiếp vào main.
- Chỉ nhóm trưởng thực hiện merge sau khi review.
- Không đưa mật khẩu, cấu hình riêng tư hoặc database lên GitHub.

## 8. Tiến độ hiện tại

Dự án đang ở giai đoạn khảo sát, phân tích yêu cầu và xác định phạm vi.

Các công việc tiếp theo:

- Khảo sát chức năng Odoo native.
- Lựa chọn yêu cầu nghiệp vụ.
- Phân tích yêu cầu AI.
- Xác định yêu cầu bảo mật và tiêu chí nghiệm thu.
- Thống nhất phạm vi và khai báo chức năng chính thức.

## 9. Quản lý dự án

- Jira: https://ut-team-oyay0fxw.atlassian.net/browse/KAN-22
- GitHub: https://github.com/nhatnm751413-lgtm/CNPM
