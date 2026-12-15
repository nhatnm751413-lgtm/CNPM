# Ma trận phân quyền (Role Matrix & ACL)

## 1. Phân quyền nghiệp vụ chuẩn
| Vai trò | Phạm vi truy cập |
| :--- | :--- |
| **Salesperson** | Tạo báo giá, đơn bán hàng và quản lý cơ hội CRM |
| **Purchase officer** | Tạo RFQ, xác nhận đơn mua hàng (PO) |
| **Warehouse operator** | Xác nhận phiếu nhập kho (Receipt), xuất kho (Delivery), kiểm kê |
| **Finance officer** | Xác nhận hóa đơn khách hàng, hóa đơn nhà cung cấp và ghi nhận thanh toán |
| **ERP administrator** | Quản trị hệ thống, cài đặt module (tách biệt tài khoản nghiệp vụ) |

## 2. ACL Custom Module (`ir.model.access.csv`)
| Model | Nhóm người dùng | Read | Write | Create | Unlink (Xóa) |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `lab.equipment.category` | Internal User (`base.group_user`) | 1 | 1 | 1 | 0 |
| `lab.equipment` | Internal User (`base.group_user`) | 1 | 1 | 1 | 0 |
| `lab.equipment` | Portal User (`base.group_portal`) | 0 | 0 | 0 | 0 |
