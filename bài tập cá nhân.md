**Cần quản lý những gì của Odoo**:
### 1. Quản lý Hạ tầng & Môi trường thực hành (Docker & Git)

* **Dựng môi trường chuẩn:** Quản lý file `compose.yaml` chạy `odoo:19.0` và `postgres:15`, đảm bảo dữ liệu lưu trữ bền vững qua named volumes (`db_data`, `odoo_data`).
* **Quản lý cấu hình & Bảo mật:** Tách biệt file mẫu (`.env.example`, `config/odoo.conf.example`) với file cấu hình thật chứa mật khẩu (`.env`, `config/odoo.conf`). Kiểm soát file `.gitignore` để tuyệt đối không đẩy mật khẩu hay dữ liệu backup lên GitHub.
* **Tổ chức kho mã nguồn (Repo):** Duy trì cấu trúc thư mục chuẩn gồm `addons/`, `config/`, `docs/`, `backups/` và `README.md` có hướng dẫn cài đặt từng bước để giảng viên có thể clone về và chạy lại được.

### 2. Quản lý Danh mục nền tảng & Phân quyền (Master Data & Security)

* **Thiết lập hệ thống:** Khai báo thông tin công ty, tiền tệ (VND), múi giờ (`Asia/Ho_Chi_Minh`) trước khi phát sinh giao dịch.
* **Chuẩn hóa dữ liệu gốc:** Quản lý danh mục đối tác (`CUS001`, `SUP001`), sản phẩm (`P001`, `P002`, `KIT-01`, `SV001`), kho bãi và đơn vị tính (qua nhập tay hoặc import file CSV chuẩn UTF-8).
* **Phân quyền người dùng:** Tạo đầy đủ các tài khoản nội bộ giả lập theo vai trò (`Salesperson`, `Purchase officer`, `Warehouse operator`, `Finance officer`) và gán đúng nhóm quyền tối thiểu, không dùng tài khoản Admin để thao tác nghiệp vụ.

### 3. Quản lý Quy trình nghiệp vụ liên thông (P2P, O2C, MRP)

Bạn cần tự vận hành và chụp ảnh/xuất chứng từ làm minh chứng cho 3 luồng dữ liệu khép kín:

* **Purchase-to-Pay (P2P):** Tạo RFQ $\rightarrow$ Confirm PO $\rightarrow$ Nhập kho (Receipt) $\rightarrow$ Tạo & xác nhận hóa đơn nhà cung cấp (Vendor Bill), đối chiếu tồn kho thực tế.
* **Order-to-Cash (O2C):** Tạo cơ hội từ CRM $\rightarrow$ Báo giá (Quotation) $\rightarrow$ Đơn bán (Sales Order) $\rightarrow$ Xuất kho (Delivery) $\rightarrow$ Xuất hóa đơn (Customer Invoice) & ghi nhận thanh toán.
* **Manufacturing (Tùy chọn cộng điểm):** Khai báo định mức nguyên liệu (BOM) $\rightarrow$ Chạy lệnh sản xuất (MO) và đối chiếu biến động tồn kho nguyên liệu/thành phẩm.

### 4. Quản lý Phát triển Custom Addons

Tự thiết kế, lập trình và cài đặt hoàn chỉnh 2 module mở rộng đặt trong thư mục `addons/`:

* **Module 1 (`lab_equipment` – Ứng dụng mới):** Quản lý model `lab.equipment` và `lab.equipment.category`, computed field tính tổng giá trị, ràng buộc SQL (`UNIQUE`, `CHECK`), nút chuyển trạng thái, giao diện list/form/search và phân quyền ACL (`ir.model.access.csv` cấm user thường xóa, chặn Portal truy cập).
* **Module 2 (`lab_sale_extension` – Kế thừa):** Dùng `_inherit = 'sale.order'` và view inheritance (XPath) để thêm trường `Internal Project Code` vào đơn bán hàng mà không sửa code gốc của Odoo.

### 5. Quản lý Kiểm thử, Tài liệu & Hồ sơ nộp bài

Để đạt tối đa thang điểm (Rubric 100 điểm – Mục 14.4), gói nộp bài của bạn cần có đủ:

* **Bộ tài liệu kỹ thuật trong thư mục `docs/`:**
* `SRS.md`: Đặc tả yêu cầu nghiệp vụ & chức năng.
* `DATA_DICTIONARY.md` & `ROLE_MATRIX.md`: Từ điển dữ liệu và ma trận phân quyền.
* `TEST_PLAN.md`: Bảng kết quả kiểm thử thủ công (UAT) cho từng tính năng và phân quyền.
* `DEPLOYMENT.md`: Hướng dẫn cài đặt và vận hành hệ thống.


* **Automated Test:** Chạy thành công bộ test tự động bằng `TransactionCase` (`tests/test_equipment.py`) trên database test riêng (`odoo_test`) và lưu lại log kết quả.
* **File Backup & Demo:** Xuất file backup hoàn chỉnh định dạng `.zip` (bao gồm cả database và filestore) qua Database Manager, kèm ảnh chụp màn hình hoặc video quay lại quá trình chạy demo các luồng nghiệp vụ.
