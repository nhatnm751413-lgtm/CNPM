# Role & Access Control Matrix

## 1. Phân quyền nghiệp vụ chuẩn
| Vai trò | Quyền chính | Ghi chú |
| :--- | :--- | :--- |
| ERP Administrator | Cài đặt addon, quản trị hệ thống | Không dùng cho thao tác nghiệp vụ hàng ngày |
| Salesperson | Tạo CRM Opportunity, Quotation, Sales Order | Không cấp quyền Settings/Administration |
| Purchase Officer | Tạo RFQ, PO, đối chiếu mua hàng | Chỉ trong phân hệ Purchase |
| Warehouse Operator | Receipt, Delivery, Inventory Adjustments | Không cấp quyền kế toán |
| Finance Officer | Invoicing, Bills, Payment | Theo quyền ứng dụng Invoicing |

## 2. ACL cho module `lab_equipment` (`ir.model.access.csv`)
| Model | Group | Read | Write | Create | Unlink |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `lab.equipment.category` | `base.group_user` | 1 | 1 | 1 | 0 |
| `lab.equipment` | `base.group_user` | 1 | 1 | 1 | 0 |
| `lab.equipment` | `base.group_portal` | 0 | 0 | 0 | 0 |

Module `lab_sale_extension` không thêm ACL mới, sử dụng trực tiếp ACL và record rules mặc định của `sale.order`.