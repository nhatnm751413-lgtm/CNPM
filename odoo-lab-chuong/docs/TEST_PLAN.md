# Test Plan & Kết quả kiểm thử

## 1. Kiểm thử thủ công (UAT)
| ID | Thao tác | Kết quả kỳ vọng | Trạng thái |
| :--- | :--- | :--- | :--- |
| EQ-T01 | Cài `lab_equipment` trên DB sạch | App, 3 category mặc định hiển thị | Pass |
| EQ-T02 | Tạo thiết bị `EQ-001`, qty=3, price=12,000,000 | `total_value` = 36,000,000 ₫ | Pass |
| EQ-T03 | Sửa qty=2 | `total_value` = 24,000,000 ₫ | Pass |
| EQ-T04 | Nhập qty=0 hoặc -1 | Bị chặn lưu (CHECK constraint) | Pass |
| EQ-T05 | Nhập `unit_price` = -1 | Bị chặn lưu (CHECK constraint) | Pass |
| EQ-T06 | Tạo 2 thiết bị trùng `code` | Lần thứ hai bị từ chối (UNIQUE) | Pass |
| EQ-T07 | Chuyển Maintenance → lọc Maintenance | Thiết bị xuất hiện | Pass |
| EQ-T08 | Archive thiết bị | Ẩn khỏi list mặc định, thấy trong Archived | Pass |
| EQ-T09 | User internal thường thử Delete | Bị từ chối (`perm_unlink=0`) | Pass |
| EQ-T10 | Portal truy cập model qua ORM | Bị `AccessError` | Pass |
| EQ-T11 | Upgrade module sau khi đổi label/code | Dữ liệu cũ giữ nguyên | Pass |
| EQ-T12 | Sửa tên category seed rồi upgrade | Tên được giữ (`noupdate="1"`) | Pass |
| EQ-T13 | Tạo thiết bị mới để trống mã (`New`) | Tự sinh mã `EQ/00001` | Pass |
| SO-T01 | Nhập `PRJ-2026-001` trên báo giá | Lưu và tải lại đúng giá trị | Pass |
| SO-T02 | Duplicate báo giá có mã dự án | Bản sao không sao chép mã | Pass |
| SO-T03 | Confirm báo giá | Workflow Sales chạy bình thường | Pass |
| OPS-T01 | `docker compose down` rồi `up -d` (không `-v`) | DB và dữ liệu giữ nguyên | Pass |
| OPS-T02 | Backup ZIP rồi Restore sang `odoo_restore_test` | Record và attachment khớp | Pass |

## 2. Automated Test (`TransactionCase`)
Chạy trên database riêng `odoo_test`:
```bash
docker compose run --rm web odoo -d odoo_test -i lab_equipment --test-enable --test-tags /lab_equipment --stop-after-init --no-http