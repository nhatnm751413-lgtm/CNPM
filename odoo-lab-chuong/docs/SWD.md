# Software Design Document (SWD)

## 1. Kiến trúc triển khai
- **Presentation:** Odoo Web Client (`localhost:8069`), XML views (`<list>`, `<form>`, `<search>`).
- **Business Logic:** Python models, ORM, `models.Constraint`, `ir.sequence`.
- **Persistence:** PostgreSQL 15 (volume `db_data`), filestore (volume `odoo_data`).
- **Containerization:** Docker Compose trên Windows + WSL 2 (Ubuntu).

## 2. Thiết kế module `lab_equipment`
- **Model `lab.equipment.category`:**
  - Fields: `name` (Char, required), `active` (Boolean), `equipment_ids` (One2many).
  - SQL Constraint: `UNIQUE (name)`.
- **Model `lab.equipment`:**
  - Fields: `code` (Char, readonly, default=`'New'`), `name`, `category_id` (Many2one, `ondelete='restrict'`), `purchase_date` (Date), `quantity` (Integer), `currency_id` (Many2one VND), `unit_price` (Monetary), `total_value` (Monetary, computed, `store=True`), `state` (Selection), `note` (Text), `active` (Boolean).
  - SQL Constraints: `UNIQUE (code)`, `CHECK(quantity > 0)`, `CHECK(unit_price >= 0)`.
  - Sequence: `ir.sequence` với `code='lab.equipment'`, `prefix='EQ/'`, `padding=5`.
  - Methods: `create()` (`@api.model_create_multi`), `_compute_total_value()`, `action_start_use()`, `action_maintenance()`, `action_available()`.

## 3. Thiết kế module `lab_sale_extension`
- Kế thừa model: `_inherit = 'sale.order'`, thêm field `lab_project_code` (`fields.Char(copy=False, index=True)`).
- Kế thừa view: `inherit_id="sale.view_order_form"`, chèn `lab_project_code` sau `//field[@name='partner_id']` bằng XPath.