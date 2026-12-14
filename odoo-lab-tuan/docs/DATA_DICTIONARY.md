# Data Dictionary

## 1. Equipment Category

Model: lab.equipment.category

| Field | Type | Description |
|---|---|---|
| name | Char | Unique category name |
| active | Boolean | Active or archived |
| equipment_ids | One2many | Related equipment |

## 2. Equipment

Model: lab.equipment

| Field | Type | Description |
|---|---|---|
| name | Char | Equipment name |
| code | Char | Unique equipment code |
| category_id | Many2one | Equipment category |
| purchase_date | Date | Purchase date |
| quantity | Integer | Positive equipment quantity |
| currency_id | Many2one | Currency, default VND |
| unit_price | Monetary | Non-negative unit price |
| total_value | Monetary | Computed quantity times price |
| state | Selection | Available, In Use, Maintenance |
| note | Text | Equipment notes |
| active | Boolean | Active or archived |
| maintenance_request_ids | One2many | Maintenance history |
| maintenance_request_count | Integer | Visible request count |
| maintenance_revision | Integer | Workflow integrity revision |

## 3. Sales Order Extension

Model: sale.order

| Field | Type | Description |
|---|---|---|
| lab_project_code | Char | Optional internal project reference |

## 4. Maintenance Request

Model: lab.maintenance.request

| Field | Type | Description |
|---|---|---|
| name | Char | Unique generated request code |
| equipment_id | Many2one | Equipment reference |
| requester_id | Many2one | Request creator |
| approver_id | Many2one | Approving manager |
| reason | Text | Maintenance reason |
| rejection_reason | Text | Rejection reason |
| state | Selection | Workflow status |
| previous_equipment_state | Selection | Status before maintenance |
| request_date | Datetime | Creation date |
| submitted_date | Datetime | Submission date |
| approval_date | Datetime | Approval date |
| rejection_date | Datetime | Rejection date |
| start_date | Datetime | Maintenance start |
| completion_date | Datetime | Maintenance completion |

## 5. Standard Odoo Models

| Model | Purpose |
|---|---|
| res.partner | Customers and suppliers |
| res.users | User accounts |
| product.template | Product definitions |
| product.product | Product variants |
| crm.lead | CRM opportunities |
| sale.order | Sales orders |
| purchase.order | Purchase orders |
| stock.picking | Inventory transfers |
| account.move | Invoices and vendor bills |
| account.payment | Payments |

Standard Odoo model definitions are managed by Odoo itself.
