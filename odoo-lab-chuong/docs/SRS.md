### 4. `docs/SRS.md`
```markdown
# Software Requirements Specification (SRS)

## 1. Mục tiêu và phạm vi
Xây dựng hệ thống ERP thử nghiệm cục bộ trên **Odoo 19.0 Community** phục vụ quản lý hoạt động kinh doanh cơ bản (Sales, Purchase, Inventory, Invoicing, Manufacturing) và phát triển 2 addon tùy chỉnh.

## 2. Yêu cầu nghiệp vụ chuẩn
- **P2P (Purchase-to-Pay):** Tạo RFQ → Confirm PO → Receipt nhập kho → Vendor Bill.
- **O2C (Order-to-Cash):** CRM Opportunity → Quotation → Sales Order → Delivery xuất kho → Customer Invoice → Payment.
- **MRP (Tùy chọn):** Khai báo BoM cho `KIT-01` (1 `P001` + 1 `P002`), chạy lệnh sản xuất 2 bộ.

## 3. Yêu cầu module `lab_equipment`
- **REQ-01:** Khai báo nhóm thiết bị và thiết bị có mã duy nhất.
- **REQ-02:** Mỗi thiết bị thuộc một nhóm (`category_id`), có tên, ngày mua, số lượng và đơn giá VND.
- **REQ-03:** Tự động tính `total_value = quantity × unit_price`; ràng buộc `quantity > 0`, `unit_price >= 0`.
- **REQ-04:** Quản lý trạng thái `Available`, `In Use`, `Maintenance`; hỗ trợ lọc và nhóm theo `category_id` / `state`.
- **REQ-05:** User nội bộ (`base.group_user`) được đọc/thêm/sửa, không được xóa (có thể archive). Portal user (`base.group_portal`) không có quyền truy cập.
- **REQ-06 (Mở rộng Lab 7):** Tự động sinh mã thiết bị theo định dạng `EQ/00001` bằng `ir.sequence` (không dùng `search_count() + 1`).

## 4. Yêu cầu module `lab_sale_extension`
- **SO-REQ-01:** Kế thừa `sale.order` thêm trường `Internal Project Code` (`lab_project_code`) ngay sau trường `Customer` (`partner_id`).
- **SO-REQ-02:** Không tự sao chép `lab_project_code` khi Duplicate báo giá (`copy=False`).
- **SO-REQ-03:** Không sửa đổi source core Odoo và giữ nguyên luồng Sales chuẩn.