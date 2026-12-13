Dưới đây là 5 đầu việc cần tự quản lý cho phần bài cá nhân của mình:

### 1. Quản lý môi trường Lab & Dữ liệu cá nhân (Local)

* **Môi trường Docker độc lập:** Chạy Docker Compose trên máy cá nhân với cấu hình chuẩn của nhóm (`odoo:19.0`, `postgres:15`).
* **Bảo mật cấu hình cục bộ:** Tự tạo file `.env` và `config/odoo.conf` từ file mẫu (`.env.example`, `odoo.conf.example`) của nhóm. Tuyệt đối **không commit** mật khẩu, file `.env`, file dump DB hay dữ liệu thật lên Git chung.
* **Tách biệt dữ liệu test:** Tạo database riêng (ví dụ `odoo_lab`, `odoo_test`) để thử nghiệm mà không làm hỏng dữ liệu mẫu chung.



### 2. Quản lý phạm vi nghiệp vụ / Module được phân công

Tùy vào vai trò bạn nhận trong 8 bài Lab của nhóm (Mục 14.2), bạn cần quản lý trọn vẹn đầu ra của phần đó:

* **Nếu phụ trách Nghiệp vụ (Sales / Purchase / Inventory / MRP):** Quản lý danh mục chuẩn (Master Data như sản phẩm, đối tác, kho), thực hiện đúng luồng chứng từ liên thông (P2P, O2C) và đối chiếu số liệu tồn kho, công nợ.
* **Nếu phụ trách Lập trình (Custom Addon):**
* Chỉ viết code trong thư mục addon riêng của mình (ví dụ `addons/lab_equipment/` hoặc `addons/lab_sale_extension/`), **không sửa code core** Odoo và không đè lên thư mục của thành viên khác.
* Quản lý đầy đủ cấu trúc module: `__manifest__.py`, `models/` (ORM, computed fields, constraints), `views/` (XML list/form/search), `security/` (`ir.model.access.csv`, record rules) và `data/`.





### 3. Quản lý quy trình Git cá nhân trong nhóm

* **Làm việc trên nhánh riêng (Branch):** Tạo branch riêng cho tính năng/bài lab mình phụ trách trước khi code, không push trực tiếp lên nhánh `main` của nhóm.
* **Pull Request & Review:** Khi hoàn thành, tạo Pull Request (PR), gắn kèm bằng chứng kiểm thử (ảnh chụp màn hình hoặc log test) để thành viên khác trong nhóm review trước khi merge.



### 4. Quản lý Kiểm thử & Nghiệm thu phần việc (UAT & Automated Test)

* **Test nghiệp vụ & Phân quyền:** Tự kiểm tra các kịch bản nhập sai dữ liệu (số lượng $\le 0$, trùng mã) và đăng nhập bằng tài khoản user thường (Sales, Warehouse, Portal) để chắc chắn phân quyền (ACL) hoạt động đúng, không dùng tài khoản Admin/Superuser để test qua loa.
* **Viết Automated Test:** Viết các hàm kiểm thử bằng `TransactionCase` (trong thư mục `tests/`) cho module của mình để đảm bảo khi ghép code với nhóm không gây lỗi dây chuyền (regression).



### 5. Quản lý Tài liệu bàn giao (Docs) & Sao lưu

* **Cập nhật tài liệu chung:** Điền đầy đủ phần nội dung mình phụ trách vào các file tài liệu trong thư mục `docs/` của nhóm như `SRS.md` (yêu cầu), `DATA_DICTIONARY.md` (danh mục), `ROLE_MATRIX.md` (phân quyền) hoặc `TEST_PLAN.md` (kịch bản test), gắn đúng mã ID yêu cầu để dễ truy vết.
* **Backup minh chứng:** Xuất file backup `.zip` (gồm cả database và filestore) lưu ở máy cá nhân (thư mục `backups/`) để sẵn sàng khôi phục khi demo hoặc bảo vệ đồ án.
