# Odoo 19 Community - Lab ERP

Bài nộp cá nhân, mã task KAN-11.

## Cấu trúc thư mục
- compose.yaml: Docker Compose cho Odoo 19.0 và PostgreSQL 15.
- config/odoo.conf.example: mẫu cấu hình (không nộp odoo.conf thật).
- .env.example: mẫu biến môi trường (placeholder).
- addons/lab_equipment: quản lý danh mục thiết bị CNTT.
- addons/lab_sales_extension: thêm mã dự án nội bộ vào báo giá.

## Chạy hệ thống
1. Sao chép .env.example thành .env và config/odoo.conf.example thành config/odoo.conf, rồi thay mật khẩu.
2. docker compose up -d
3. Mở http://localhost:8069, tạo database lab_erp (bỏ chọn Demo Data).
4. Cài addon:
   docker compose run --rm web odoo -d lab_erp -i lab_equipment,lab_sales_extension --stop-after-init

## Tài liệu liên quan
- docs/TAI_LIEU_KY_THUAT.md
- docs/BAO_CAO_KIEM_THU.md