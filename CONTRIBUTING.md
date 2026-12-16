# QUY ĐỊNH QUẢN LÝ MÃ NGUỒN VÀ LÀM VIỆC NHÓM

**Học phần:** Công nghệ phần mềm

**Dự án:** Odoo 19 ERP

**Trạng thái:** Dự thảo chờ nhóm thống nhất.

## 1. Thành viên và trách nhiệm

| Thành viên       | Trách nhiệm chính                                  |
| ---------------- | -------------------------------------------------- |
| Trương Anh Tuấn  | Trưởng nhóm, quản lý Jira, điều phối và nghiệm thu |
| Nguyễn Minh Nhật | Quản lý cấu trúc Repository và review              |
| Dương Vinh Hùng  | Quy trình Git, tổng hợp mã nguồn và tài liệu       |
| Nguyễn Trọng Sơn | Kiểm thử và nghiệm thu hệ thống                    |

Tất cả thành viên có trách nhiệm hoàn thành bài thực hành cá nhân và phối hợp review chéo.

## 2. Phạm vi quản lý Odoo trên Git

### 2.1. Những nội dung cần quản lý

- Mã nguồn các module Odoo tùy chỉnh.
- Các file Python, XML, CSV và mã nguồn liên quan.
- File compose.yaml.
- File cấu hình mẫu .env.example và odoo.conf.example.
- File .gitignore.
- README và hướng dẫn triển khai.
- Tài liệu SRS, SWD, Test Plan, Test Report.
- Data Dictionary và Role Matrix.
- Mã nguồn kiểm thử tự động.
- Minh chứng kiểm thử cần thiết đã loại bỏ thông tin nhạy cảm.

### 2.2. Những nội dung không đưa lên Git

- File .env và cấu hình chứa mật khẩu.
- API Key, Token và thông tin xác thực.
- Database backup và dữ liệu nghiệp vụ thực tế.
- Filestore và dữ liệu đính kèm riêng tư.
- Docker images và Docker volumes.
- Mã nguồn Odoo gốc không được chỉnh sửa.
- File cache, file tạm và log thông thường.

Git được sử dụng để quản lý phiên bản mã nguồn, không thay thế hệ thống sao lưu và phục hồi dữ liệu.

## 3. Cấu trúc Repository

- Mỗi thành viên quản lý bài thực hành trong thư mục riêng hoặc theo cấu trúc được nhóm thống nhất.
- Không ghi đè mã nguồn của thành viên khác.
- Mỗi bài thực hành cần có mã nguồn, cấu hình mẫu, tài liệu và hướng dẫn triển khai.
- Các thay đổi cấu trúc chung phải được nhóm thống nhất trước khi thực hiện.

## 4. Quy định Branch

- main: Nhánh chính chứa nội dung đã được review.
- feature/KAN-xx-ten-chuc-nang: Nhánh phát triển chức năng.
- fix/KAN-xx-ten-loi: Nhánh sửa lỗi.
- docs/KAN-xx-ten-tai-lieu: Nhánh cập nhật tài liệu.

Các Branch cá nhân đã tạo trước khi thiết lập Jira được phép giữ nguyên.

Không Push trực tiếp lên main khi chưa được nhóm thống nhất.

## 5. Quy định Commit và Pull Request

Commit cần có nội dung rõ ràng và gắn với mã công việc Jira.

Ví dụ:

`KAN-9: Add Odoo laboratory project`

Tiêu đề Pull Request cần chứa mã Task tương ứng trên Jira.

Pull Request phải mô tả:

- Nội dung thay đổi.
- Chức năng đã hoàn thành.
- Kết quả kiểm thử.
- Hạn chế hoặc vấn đề còn tồn tại.

## 6. Quy trình làm việc

1. Nhận Task trên Jira.
2. Chuyển trạng thái sang In Progress.
3. Tạo Branch phù hợp.
4. Thực hiện công việc và kiểm thử.
5. Commit và Push lên GitHub.
6. Tạo Pull Request.
7. Chuyển Task sang In Review.
8. Thành viên khác review và yêu cầu chỉnh sửa nếu cần.
9. Merge sau khi được chấp thuận.
10. Chuyển Task sang Done khi đáp ứng tiêu chí hoàn thành.

## 7. Quy định Review

- Mỗi Pull Request cần được ít nhất một thành viên khác kiểm tra.
- Không tự nghiệm thu bài thực hành của mình.
- Kiểm tra mã nguồn, chức năng, tài liệu và kết quả kiểm thử.
- Không Merge khi còn lỗi nghiêm trọng hoặc chứa thông tin nhạy cảm.
- Trưởng nhóm điều phối và theo dõi kết quả review.

## 8. Quản lý công việc trên Jira

Nhóm sử dụng bốn trạng thái chính:

- To Do: Công việc chưa bắt đầu.
- In Progress: Công việc đang thực hiện.
- In Review: Công việc đang được kiểm tra.
- Done: Công việc đã đáp ứng tiêu chí hoàn thành.

Mỗi thành viên có trách nhiệm cập nhật tiến độ thực tế của Task được giao.

GitHub và Jira được tích hợp để hỗ trợ theo dõi hoạt động phát triển mã nguồn.

## 9. Tiêu chí hoàn thành

Một bài thực hành được nghiệm thu khi:

- Có đầy đủ mã nguồn và cấu hình mẫu.
- Có hướng dẫn triển khai hệ thống.
- Module tùy chỉnh có thể cài đặt và hoạt động.
- Các chức năng quan trọng được kiểm thử.
- Có tài liệu và minh chứng phù hợp.
- Không chứa thông tin nhạy cảm trên GitHub.
- Pull Request được review và chấp thuận.
- Trạng thái công việc trên Jira được cập nhật chính xác.

## 10. Hiệu lực

Quy định này được áp dụng sau khi các thành viên thống nhất trong buổi họp nhóm. Những thay đổi sau đó cần được ghi nhận và thông báo cho toàn bộ thành viên.
