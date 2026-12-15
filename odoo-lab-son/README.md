# Odoo 19 Community ERP Lab (`odoo-lab-son`)

## 1. Mục tiêu dự án
Triển khai hệ thống Odoo 19.0 Community kết hợp PostgreSQL 15 trên Docker Compose, vận hành quy trình ERP liên thông (P2P, O2C, MRP) và phát triển 2 custom addon (`lab_equipment`, `lab_sale_extension`).

## 2. Cấu trúc thư mục
- `compose.yaml`: Định nghĩa 2 service `web` (`odoo:19.0`) và `db` (`postgres:15`).
- `.env.example` & `config/odoo.conf.example`: Tệp cấu hình mẫu (không chứa mật khẩu thật).
- `addons/lab_equipment/`: Custom module quản lý thiết bị phòng Lab.
- `addons/lab_sale_extension/`: Custom module mở rộng `sale.order` bổ sung mã dự án nội bộ.
- `docs/`: Tài liệu phân tích yêu cầu (`SRS.md`), thiết kế (`SWD.md`), kế hoạch kiểm thử (`TEST_PLAN.md`), từ điển dữ liệu (`DATA_DICTIONARY.md`), phân quyền (`ROLE_MATRIX.md`) và triển khai (`DEPLOYMENT.md`).

## 3. Hướng dẫn khởi chạy nhanh
1. Sao chép `.env.example` thành `.env` và `config/odoo.conf.example` thành `config/odoo.conf`, cập nhật mật khẩu riêng.
2. Khởi chạy container: `docker compose up -d`
3. Truy cập `http://localhost:8069`, tạo database `odoo_lab` (bỏ chọn Demo Data) và cài đặt các module nghiệp vụ + custom addon.
