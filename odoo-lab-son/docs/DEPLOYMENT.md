# Hướng dẫn Triển khai, Vận hành và Sao lưu (Deployment Guide)

## 1. Môi trường triển khai
- **Hệ điều hành**: Windows 11 (WSL 2) / macOS
- **Container Engine**: Docker Desktop & Docker Compose v2
- **Images**: odoo:19.0 (Community) và postgres:15

## 2. Các lệnh vận hành cơ bản
- Khởi động hệ thống: docker compose up -d
- Khởi động lại Odoo sau khi sửa Python: docker compose restart web
- Nâng cấp module sau khi sửa XML/Model/ACL:
    docker compose stop web
    docker compose run --rm web odoo -d odoo_lab -u lab_equipment --stop-after-init --no-http
    docker compose up -d web
- **Lưu ý an toàn**: Không sử dụng cờ -v khi chạy docker compose down để tránh xóa mất named volume dữ liệu.

## 3. Quy trình Backup & Restore
1. Truy cập http://localhost:8069/web/database/manager.
2. Chọn Backup tại database odoo_lab, nhập Master Password, chọn định dạng ZIP (bao gồm cả PostgreSQL dump và filestore) và lưu trữ ngoài Git.
3. Kiểm thử Restore sang database mới odoo_restore_test (chọn Neutralize) để xác minh tính toàn vẹn trước khi nghiệm thu.
