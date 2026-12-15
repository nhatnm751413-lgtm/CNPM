# Tài liệu kỹ thuật

## Kiến trúc
- Odoo 19.0 Community chạy trong Docker, PostgreSQL 15 lưu dữ liệu.
- Volume db_data (PostgreSQL) và odoo_data (filestore) giữ dữ liệu khi container dừng.
- Cổng 8069 chỉ bind 127.0.0.1. PostgreSQL không publish ra host.

## Addon lab_equipment
- Model lab.equipment.category: danh mục nhóm thiết bị.
- Model lab.equipment: mã thiết bị (UNIQUE), tên, nhóm, số lượng, đơn giá, tổng giá trị.
- Ràng buộc: số lượng > 0, đơn giá >= 0, mã không trùng.
- total_value = quantity * unit_price, lưu store=True.

## Addon lab_sales_extension
- Thêm field internal_project_code (Char, copy=False) vào sale.order.
- View kế thừa sale.view_order_form, thêm field sau partner_id.

## Phân quyền
- ir.model.access.csv cấp đọc/ghi/tạo cho base.group_user, không cấp xóa.