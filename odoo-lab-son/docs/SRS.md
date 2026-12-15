# Đặc tả yêu cầu phần mềm (SRS)

## 1. Yêu cầu nghiệp vụ ERP cốt lõi
- Cấu hình công ty **ABC Trading & Manufacturing**, tiền tệ `VND`, múi giờ `Asia/Ho_Chi_Minh`.
- Vận hành liên thông quy trình **Purchase-to-Pay (P2P)**, **Order-to-Cash (O2C)** và **Manufacturing (MRP)** đảm bảo nhất quán tồn kho và công nợ.

## 2. Yêu cầu Custom Module `lab_equipment`
- **REQ-01**: Khai báo nhóm thiết bị (`lab.equipment.category`) và thiết bị (`lab.equipment`) với mã `code` duy nhất.
- **REQ-02**: Mỗi thiết bị thuộc một nhóm, có tên, ngày mua, số lượng và đơn giá VND.
- **REQ-03**: Tự động tính `total_value = quantity * unit_price`; ràng buộc `quantity > 0`, `unit_price >= 0`.
- **REQ-04**: Quản lý trạng thái (`Available`, `In Use`, `Maintenance`); hỗ trợ tìm kiếm, lọc và nhóm theo danh mục/trạng thái.
- **REQ-05**: Internal user được đọc/thêm/sửa, cấm xóa (hỗ trợ Archive); Portal user không có quyền truy cập.

## 3. Yêu cầu Custom Module `lab_sale_extension`
- **REQ-06**: Mở rộng model `sale.order` bổ sung trường `lab_project_code` (Internal Project Code), không tự sao chép khi Duplicate đơn hàng (`copy=False`).
