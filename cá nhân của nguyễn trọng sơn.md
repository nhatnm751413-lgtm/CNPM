
### 1. Quản lý hạ tầng, môi trường & vận hành (DevOps)

**Container & Services (Docker Compose):** Quản lý vòng đời của container Odoo (`odoo:19.0`) và cơ sở dữ liệu PostgreSQL (`postgres:15`), mạng nội bộ và các tài nguyên hệ thống (CPU, RAM, dung lượng ổ đĩa).
**Lưu trữ bền vững (Persistence):** Quản lý tách biệt dữ liệu quan hệ trên PostgreSQL (`db_data`) và các tệp đính kèm vật lý trên Filestore (`odoo_data`) để đảm bảo không mất dữ liệu khi khởi động lại hoặc cập nhật container.
**Cấu hình & Bảo mật hệ thống:** Quản lý file cấu hình (`odoo.conf`), biến môi trường (`.env`), cổng kết nối, reverse proxy (HTTPS/TLS khi lên production) và tách biệt 3 loại mật khẩu độc lập (mật khẩu role PostgreSQL, Master Password quản lý DB và mật khẩu đăng nhập user).
**Sao lưu & Phục hồi (Backup & Restore):** Thực hiện backup đồng bộ cả database lẫn filestore (định dạng ZIP qua Database Manager) và kiểm thử quy trình khôi phục định kỳ để đảm bảo an toàn dữ liệu.
**Giám sát & Xử lý sự cố:** Theo dõi log hệ thống, giám sát tải (CPU/RAM, DB connections, cron, mail queue) và cập nhật các bản vá lỗi.



### 2. Quản lý người dùng & Phân quyền bảo mật

**Tài khoản & Nhóm quyền:** Quản lý danh sách người dùng nội bộ (Internal Users) theo từng vị trí công việc (Sales, Purchase, Warehouse, Finance, ERP Admin) và phân tách với người dùng bên ngoài (Portal Users).
**Kiểm soát truy cập (ACL & Record Rules):**
**ACL (Access Control List):** Quy định quyền Đọc, Sửa, Tạo, Xóa trên từng đối tượng dữ liệu (model) theo nhóm quyền.
**Record Rules:** Giới hạn phạm vi bản ghi mà người dùng được phép thấy (ví dụ: cô lập dữ liệu theo từng công ty hoặc phòng ban).





### 3. Quản lý dữ liệu & Danh mục (Master Data Governance)

**Chuẩn hóa danh mục nền tảng:** Khai báo và duy trì tính nhất quán của dữ liệu dùng chung như thông tin công ty, tiền tệ, đơn vị tính, nhóm sản phẩm, kho/vị trí lưu trữ, thuế và danh bạ đối tác (khách hàng, nhà cung cấp).
**Quy tắc quản trị dữ liệu:** Quy ước mã nội bộ (Internal Reference) và External ID để tránh trùng lặp khi import hàng loạt (CSV/Excel); hạn chế xóa dữ liệu đã phát sinh chứng từ mà sử dụng tính năng lưu trữ (Archive); giữ tách biệt dữ liệu thử nghiệm (demo) với dữ liệu vận hành thực tế.



### 4. Quản lý nghiệp vụ & Mã nguồn tùy chỉnh (Custom Addons)

**Các phân hệ nghiệp vụ liên thông:** Quản lý cấu hình và luồng chứng từ xuyên suốt giữa các bộ phận: CRM & Bán hàng (Báo giá → Đơn bán), Mua hàng (RFQ → Đơn mua), Kho vận (Nhập/Xuất/Tồn kho thực tế và dự báo), Kế toán/Hóa đơn (Công nợ, đối soát thanh toán), Sản xuất (Định mức BOM, lệnh sản xuất), Nhân sự, Dự án và POS/eCommerce.
**Phát triển & Quản lý mã nguồn (Git):** Không sửa trực tiếp vào mã nguồn lõi (core) của Odoo mà quản lý các tính năng mở rộng dưới dạng các module độc lập (`custom addons`) trên Git; thực hiện kiểm thử tự động (Automated Tests), kiểm thử chấp nhận người dùng (UAT) và nâng cấp module an toàn trước khi đưa vào vận hành chính thức.
