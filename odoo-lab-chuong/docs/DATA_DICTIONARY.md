
# Data Dictionary

## 1. Dữ liệu danh mục mẫu (Master Data)
| Nhóm | Mã (External ID / Ref) | Tên | Loại / Ghi chú | Giá mua (VND) | Giá bán (VND) |
| :--- | :--- | :--- | :--- | ---: | ---: |
| Contact | `CUS001` | Công ty Khách hàng ABC | Customer | - | - |
| Contact | `SUP001` | Nhà cung cấp XYZ | Vendor | - | - |
| Product | `P001` | Chuột USB | Goods, Track Inventory | 100,000 | 150,000 |
| Product | `P002` | Bàn phím USB | Goods, Track Inventory | 200,000 | 300,000 |
| Product | `KIT-01` | Bộ bàn phím và chuột | Goods, Track Inventory (BoM) | 0 | 430,000 |
| Product | `SV001` | Dịch vụ lắp đặt | Service | 0 | 100,000 |

## 2. Kết quả giao dịch ERP mẫu (Labs 3–4)
- **PO `P00002`:** Mua 10 `P001` từ `SUP001`, tổng 1,000,000 VND (đã nhập kho).
- **SO `S00001` / INV `INV/2026/00001`:** Bán 3 `P001` cho `CUS001`, tổng 450,000 VND.
- **MRP:** Nhập 2 `P002`, chạy MO sản xuất 2 `KIT-01` → Tồn kho kỳ vọng: `P001 = 5`, `P002 = 0`, `KIT-01 = 2`.

## 3. Bảng dữ liệu Custom Addons
- `lab.equipment.category`: `name`, `active`, `equipment_ids`.
- `lab.equipment`: `code`, `name`, `category_id`, `purchase_date`, `quantity`, `currency_id`, `unit_price`, `total_value`, `state`, `note`, `active`.
- `sale.order` (mở rộng): `lab_project_code` (Char, `copy=False`, `index=True`).