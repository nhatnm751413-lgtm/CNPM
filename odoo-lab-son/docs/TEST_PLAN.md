# Kế hoạch và Kết quả Kiểm thử (Test Plan & UAT)

## 1. Kiểm thử quy trình ERP liên thông
- **P2P**: Mua 10 P001 từ SUP001 (100,000 VND) -> Nhập kho đủ 10 -> Tồn kho On Hand = 10, Vendor Bill 1,000,000 VND trạng thái Posted.
- **O2C**: Bán 3 P001 cho CUS001 (150,000 VND) -> Xuất kho đủ 3 -> Tồn kho giảm còn 7, Customer Invoice 450,000 VND trạng thái Paid.
- **MRP**: Nhập 2 P002, sản xuất 2 KIT-01 -> Tồn kho cuối kỳ: 5 P001, 0 P002, 2 KIT-01.

## 2. Kiểm thử Custom Module (UAT & Automated Test)
| Mã TC | Kịch bản kiểm thử | Kết quả kỳ vọng | Trạng thái |
| :--- | :--- | :--- | :---: |
| EQ-T01 | Cài đặt lab_equipment trên DB sạch | Hiển thị menu và 3 danh mục mẫu | Pass |
| EQ-T02 | Tạo thiết bị quantity=3, unit_price=12,000,000 | total_value = 36,000,000 VND | Pass |
| EQ-T04/05 | Nhập quantity <= 0 hoặc unit_price < 0 | Hệ thống chặn lưu (SQL Constraint) | Pass |
| EQ-T06 | Tạo 2 thiết bị trùng mã code | Hệ thống từ chối bản ghi trùng | Pass |
| EQ-T09/10 | Internal user xóa thiết bị / Portal user đọc dữ liệu | Bị từ chối (AccessError) | Pass |
| SO-T01/02 | Nhập Internal Project Code và Duplicate báo giá | Lưu đúng giá trị; không sao chép khi Duplicate | Pass |
| OPS-T01/02 | docker compose down/up và Backup/Restore ZIP | Dữ liệu và file đính kèm toàn vẹn | Pass |

## 3. Automated Test (TransactionCase)
Lệnh chạy kiểm thử tự động trên DB riêng odoo_test:
    docker compose run --rm web odoo -d odoo_test -i lab_equipment --test-enable --test-tags /lab_equipment --stop-after-init --no-http
Kết quả: 0 failed, 0 error(s).
