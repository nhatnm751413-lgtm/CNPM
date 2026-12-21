# Deployment, Backup & Troubleshooting Guide

## 1. Môi trường triển khai
- **Hệ điều hành:** Windows 10/11 + WSL 2 (Ubuntu).
- **Công cụ:** Docker Desktop, VS Code, Git.
- **Phiên bản stack:** `odoo:19.0` (Community), `postgres:15`.
- **Database chính:** `odoo_lab` | **Test DB:** `odoo_test` | **Restore test DB:** `odoo_restore_test`.

## 2. Quản lý vận hành container
- Khởi động: `docker compose up -d`
- Dừng giữ dữ liệu: `docker compose down` (tuyệt đối **không** dùng `-v` nếu không muốn mất dữ liệu).
- Nâng cấp addon sau khi sửa code:
  ```bash
  docker compose stop web
  docker compose run --rm web odoo -d odoo_lab -u lab_equipment --stop-after-init --no-http
  docker compose up -d web