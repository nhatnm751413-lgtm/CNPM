# Báo Cáo Kết Quả Kiểm Thử & Nghiệm Thu (Test Report)

## 1. Thông tin môi trường kiểm thử
- **Nền tảng:** Odoo 19.0 Community (odoo:19.0) + PostgreSQL 15 (postgres:15) trên Docker Compose.
- **Hệ điều hành:** Windows 11 (WSL 2) / macOS.
- **Database kiểm thử:** odoo_lab (UAT), odoo_test (Automated Test), odoo_restore_test (Backup/Restore).

## 2. Bảng tổng hợp kết quả kiểm thử (UAT & Automated)
| Nhóm kiểm thử | Mã TC | Nội dung kiểm thử | Kết quả kỳ vọng | Kết quả thực tế |
| :--- | :--- | :--- | :--- | :---: |
| **Triển khai** | OPS-T01 | Dừng/chạy lại container (down / up -d) | Dữ liệu và chứng từ vẫn tồn tại | **Đạt (Pass)** |
| **Nghiệp vụ ERP** | ERP-01 | Luồng P2P: Mua 10 P001, nhận hàng, Bill 1,000,000 VND | Tồn kho On Hand = 10, Bill Posted | **Đạt (Pass)** |
| **Nghiệp vụ ERP** | ERP-02 | Luồng O2C: Bán 3 P001, giao hàng, Invoice 450,000 VND | Tồn kho giảm còn 7, Invoice Paid | **Đạt (Pass)** |
| **Custom Module** | EQ-T01..03 | Cài lab_equipment, tạo EQ-001 (qty=3, price=12,000,000) | Tự tính total_value = 36,000,000 VND | **Đạt (Pass)** |
| **Custom Module** | EQ-T04..06 | Nhập qty <= 0, unit_price < 0 hoặc trùng code | PostgreSQL Constraint chặn lưu | **Đạt (Pass)** |
| **Custom Module** | SO-T01..03 | Nhập Internal Project Code và Duplicate báo giá | Lưu đúng; không sao chép khi Duplicate | **Đạt (Pass)** |
| **Phân quyền** | EQ-T09..10 | Internal User xóa thiết bị; Portal User đọc dữ liệu | Cấm xóa (perm_unlink=0); Portal bị từ chối | **Đạt (Pass)** |
| **Automated Test** | UNIT-01 | Chạy TransactionCase với --test-enable trên odoo_test | 4/4 test methods pass (0 failed, 0 error) | **Đạt (Pass)** |
| **Backup/Restore** | OPS-T02 | Backup định dạng ZIP và Restore sang odoo_restore_test | Toàn vẹn bản ghi, cấu hình và filestore | **Đạt (Pass)** |

## 3. Các hạn chế còn tồn tại & Phạm vi triển khai
1. **Phạm vi đơn công ty (Single-company):** Module lab_equipment hiện chia sẻ danh mục thiết bị cho toàn bộ base.group_user, chưa thiết lập Record Rule cô lập dữ liệu theo từng công ty hoặc phòng ban.
2. **Quy trình phê duyệt & State Machine:** Chuyển trạng thái thiết bị (Available / In Use / Maintenance) thực hiện trực tiếp qua nút bấm cho mọi Internal User, chưa có luồng duyệt nhiều cấp (Draft -> Submitted -> Approved) hay sinh phiếu cấp phát tự động.
3. **Chuẩn hóa mã thiết bị & Đa tiền tệ:** Ràng buộc UNIQUE(code) phân biệt chữ hoa/thường theo mặc định PostgreSQL; trường currency_id đang cố định theo VND và chỉ khóa trên giao diện (readonly=True).
4. **Hạn chế bản Community & Môi trường Local:** Odoo 19.0 Community không bao gồm Odoo Studio và các báo cáo kế toán/hóa đơn điện tử chuẩn Việt Nam (l10n_vn đầy đủ); cấu hình Docker Compose hiện tại (workers=0, list_db=True) chỉ phục vụ môi trường Lab/Dev, chưa cấu hình Reverse Proxy HTTPS và tách role PostgreSQL ít quyền cho Production.
