# Odoo 19 Community - Lab ERP

Bài nộp cá nhân, mã task KAN-11.

## 1. Môi trường triển khai

- Odoo 19 Community.
- PostgreSQL 15.
- Docker và Docker Compose.

## 2. Cấu trúc thư mục

- `compose.yaml`: Cấu hình Docker Compose cho Odoo và PostgreSQL.
- `config/odoo.conf.example`: Mẫu cấu hình Odoo.
- `.env.example`: Mẫu biến môi trường.
- `addons/lab_equipment`: Quản lý thiết bị CNTT và quy trình phê duyệt yêu cầu mua thiết bị.
- `addons/lab_sales_extension`: Thêm mã dự án nội bộ vào báo giá.
- `docs/`: Tài liệu kỹ thuật, báo cáo kiểm thử và minh chứng nghiệp vụ.

## 3. Chức năng chính

- Lab 5: Quản lý thiết bị, danh mục thiết bị và tính tổng giá trị.
- Lab 6: Mở rộng báo giá bán hàng với mã dự án nội bộ.
- Lab 7: Quản lý yêu cầu mua thiết bị, gửi duyệt, phê duyệt, từ chối và phân quyền người dùng.

## 4. Chạy hệ thống

1. Sao chép `.env.example` thành `.env` và `config/odoo.conf.example` thành `config/odoo.conf`, sau đó thay mật khẩu.
2. Khởi động hệ thống:

   `docker compose up -d`

3. Mở http://localhost:8069, tạo database `lab_erp` và bỏ chọn Demo Data.
4. Dừng dịch vụ Web:

   `docker compose stop web`

5. Cài đặt addon:

   `docker compose run --rm web odoo -d lab_erp -i lab_equipment,lab_sales_extension --stop-after-init`

6. Khởi động lại Web:

   `docker compose up -d web`

## 5. Kiểm thử tự động

Dừng dịch vụ Web trước khi kiểm thử:

`docker compose stop web`

Chạy kiểm thử:

`docker compose run --rm web odoo -d lab_erp -u lab_equipment,lab_sales_extension --test-enable --test-tags=/lab_equipment,/lab_sales_extension --stop-after-init`

Khởi động lại Web:

`docker compose up -d web`

Kết quả kiểm thử trên môi trường rà soát ngày 15/12/2026:

- Tổng số test: 19.
- Thành công: 19.
- Thất bại: 0.
- Lỗi: 0.

Minh chứng: [review_test_final.txt](docs/evidence/review_test_final.txt).

## 6. Backup và Restore

1. Truy cập http://localhost:8069/web/database/manager.
2. Chọn Backup và nhập Master Password.
3. Chọn định dạng ZIP bao gồm filestore.
4. Chọn Restore Database và tải lên file ZIP.
5. Nhập tên database mới và thực hiện khôi phục.
6. Đăng nhập và đối chiếu dữ liệu sau khôi phục.

## 7. Tài liệu liên quan

- [Tài liệu kỹ thuật](docs/TAI_LIEU_KY_THUAT.md).
- [Báo cáo kiểm thử](docs/BAO_CAO_KIEM_THU.md).
- [Minh chứng nghiệp vụ](docs/MINH_CHUNG_NGHIEP_VU.md).

## 8. Lưu ý bảo mật

Không đưa file `.env`, `config/odoo.conf` chứa mật khẩu thực tế hoặc file Backup database lên GitHub.
