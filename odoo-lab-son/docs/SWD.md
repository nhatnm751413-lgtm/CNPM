# Tài liệu thiết kế hệ thống (SWD)

## 1. Kiến trúc triển khai Docker
- **Web Tier**: Container `odoo:19.0` mở cổng nội bộ `127.0.0.1:8069`, gắn volume `odoo_data` lưu filestore và bind-mount `./addons` vào `/mnt/extra-addons`.
- **Database Tier**: Container `postgres:15` kết nối qua mạng nội bộ Docker DNS (`HOST=db`, port `5432`), lưu dữ liệu bền vững tại volume `db_data`.

## 2. Thiết kế kiến trúc Addon
- **`lab_equipment`**: Sử dụng `models.Model` độc lập, áp dụng `@api.depends` với `store=True` cho `total_value`, dùng `models.Constraint` của Odoo 19 để kiểm soát tính toàn vẹn dữ liệu ở tầng PostgreSQL.
- **`lab_sale_extension`**: Kế thừa trực tiếp (`_inherit = 'sale.order'`) và kế thừa giao diện form `sale.view_order_form` qua thẻ `<xpath expr="//field[@name='partner_id']" position="after">`.
