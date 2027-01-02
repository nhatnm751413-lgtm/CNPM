# Odoo 19 Community ERP Lab

Dự án thực hành triển khai **Odoo 19.0 Community** với **PostgreSQL 15** bằng Docker Compose, cấu hình quy trình ERP liên thông (P2P, O2C, MRP) và phát triển 2 custom addon quản lý bằng Git.

## 1. Cấu trúc thư mục
- `compose.yaml`: Cấu hình service `db` (PostgreSQL 15) và `web` (Odoo 19.0).
- `.env.example`: Biến môi trường mẫu (không commit `.env`).
- `config/odoo.conf.example`: Cấu hình Odoo mẫu (không commit `config/odoo.conf`).
- `addons/lab_equipment/`: Addon quản lý thiết bị CNTT (có tự động sinh mã `ir.sequence`).
- `addons/lab_sale_extension/`: Addon mở rộng `sale.order` thêm `Internal Project Code`.
- `docs/`: Tài liệu SRS, SWD, Test Plan, Data Dictionary, Role Matrix, Deployment.

## 2. Khởi chạy nhanh
```bash
cp .env.example .env
cp config/odoo.conf.example config/odoo.conf
# Chỉnh mật khẩu trong .env và config/odoo.conf
docker compose up -d