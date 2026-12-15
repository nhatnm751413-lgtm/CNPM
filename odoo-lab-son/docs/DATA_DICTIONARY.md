# Từ điển dữ liệu (Data Dictionary)

## 1. Master Data mẫu hệ thống ERP
| Mã nội bộ | Tên sản phẩm / Đối tác | Loại | Giá mua (VND) | Giá bán (VND) |
| :--- | :--- | :--- | ---: | ---: |
| `P001` | Chuột USB | Goods (Track Inventory) | 100,000 | 150,000 |
| `P002` | Bàn phím USB | Goods (Track Inventory) | 200,000 | 300,000 |
| `KIT-01` | Bộ bàn phím và chuột | Goods (BOM: 1 P001 + 1 P002) | 0 | 430,000 |
| `SV001` | Dịch vụ lắp đặt | Service | 0 | 100,000 |
| `CUS001` | Công ty Khách hàng ABC | Contact (Customer) | - | - |
| `SUP001` | Nhà cung cấp XYZ | Contact (Vendor) | - | - |

## 2. Cấu trúc bảng Custom Model `lab.equipment`
| Tên trường | Kiểu dữ liệu | Bắt buộc | Mô tả |
| :--- | :--- | :---: | :--- |
| `code` | `Char` | Có | Mã thiết bị duy nhất (`UNIQUE`, `copy=False`) |
| `name` | `Char` | Có | Tên thiết bị |
| `category_id` | `Many2one` | Có | Liên kết tới `lab.equipment.category` (`ondelete='restrict'`) |
| `purchase_date` | `Date` | Không | Ngày mua thiết bị |
| `quantity` | `Integer` | Có | Số lượng (`CHECK(quantity > 0)`) |
| `unit_price` | `Monetary` | Có | Đơn giá VND (`CHECK(unit_price >= 0)`) |
| `total_value` | `Monetary` | Tự tính | `quantity * unit_price` (`store=True`) |
| `state` | `Selection` | Có | `available`, `in_use`, `maintenance` |
