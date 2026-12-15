# Minh chứng thực hành nghiệp vụ ERP, kiểm thử, phân quyền, Backup/Restore

Mã task: KAN-11. Hệ thống: Odoo 19.0 Community, PostgreSQL 15, database lab_erp.
Dữ liệu là dữ liệu giả lập, không chứa thông tin thật.

## 1. Minh chứng nghiệp vụ ERP

### 1.1. Quy trình P2P (Purchase-to-Pay)

| Bước        | Chứng từ                              | Kết quả quan sát                     | Ảnh                                       |
| ----------- | ------------------------------------- | ------------------------------------ | ----------------------------------------- |
| RFQ → PO    | P00001, nhà cung cấp Nha cung cap XYZ | Đã xác nhận, Received 10.00          | anh_minh_chung/01_po_p00001.png           |
| Nhập kho    | WH/IN/00001 (Source Document P00001)  | Trạng thái Done, Quantity 10         | anh_minh_chung/02_receipt_wh_in_00001.png |
| Tồn kho     | Chuot usb (P001)                      | On Hand 10                           | anh_minh_chung/03_onhand_10.png           |
| Hóa đơn mua | BILL/2026/12/0001                     | Posted, 10 x 100.000 = 1.000.000 VND | anh_minh_chung/04_bill_2026_12_0001.png   |

Ghi chú: hóa đơn được lập từ P00001 qua nút Upload Bill hoặc Vendor Bills. Đơn giá PO đã điều chỉnh từ 10.000 thành 100.000 do giá nhà cung cấp trên sản phẩm được cập nhật.

### 1.2. Quy trình O2C (Order-to-Cash)

| Bước              | Chứng từ                     | Kết quả quan sát                     | Ảnh                                         |
| ----------------- | ---------------------------- | ------------------------------------ | ------------------------------------------- |
| Báo giá → đơn bán | S00002                       | 3 x Chuot usb, giá 150.000           | anh_minh_chung/05_so_s00002.png             |
| Giao hàng         | WH/OUT/00001 (Source S00002) | Demand 3, Quantity 3                 | anh_minh_chung/06_delivery_wh_out_00001.png |
| Tồn kho sau giao  | Chuot usb                    | On Hand 7 (cần chụp xác nhận)        | anh_minh_chung/07_onhand_7.png              |
| Hóa đơn bán       | Customer Invoice             | Tổng 450.000 VND (cần chụp xác nhận) | anh_minh_chung/08_invoice_450000.png        |

### 1.3. Addon nghiệp vụ tùy chỉnh

- lab_equipment: danh mục thiết bị CNTT, thiết bị 4-001 (SL 3 x 12.000.000 = 36.000.000 VND).
- lab_sales_extension: trường Mã dự án nội bộ trên báo giá, PRJ-2026-001 lưu thành công, không sao chép khi Duplicate.

## 2. Kiểm thử

### 2.1. Kiểm thử chấp nhận thủ công (UAT)

| ID      | Thao tác                          | Kết quả mong đợi   | Kết quả thực tế                                                                      | Trạng thái |
| ------- | --------------------------------- | ------------------ | ------------------------------------------------------------------------------------ | ---------- |
| EQ-T02  | Tạo thiết bị SL 3, giá 12.000.000 | Tổng 36.000.000    | Tổng 36.000.000 (evidence/EQ-T02.png)                                                | Đạt        |
| EQ-T04  | Số lượng = 0                      | Bị từ chối         | "Số lượng phải lớn hơn 0." (evidence/EQ-T04.png)                                     | Đạt        |
| EQ-T05  | Đơn giá = -1                      | Bị từ chối         | "Đơn giá không được âm." (evidence/EQ-T05.png)                                       | Đạt        |
| EQ-T06  | Hai thiết bị cùng mã 4-001        | Lần hai bị chặn    | "Mã thiết bị đã tồn tại." (evidence/EQ-T06.png)                                      | Đạt        |
| SO-T02  | Duplicate báo giá có mã dự án     | Không sao chép mã  | Mã trống ở bản sao                                                                   | Đạt        |
| OPS-T01 | docker compose stop rồi start     | Dữ liệu còn nguyên | Laptop van phong (4-001) còn nguyên: SL 3.00, tổng 36.000.000 (evidence/OPS-T01.png) | Đạt        |

### 2.2. Kiểm thử tự động (tùy chọn)

Lệnh chạy: `docker compose run --rm web odoo -d lab_test -u lab_equipment --test-enable --test-tags /lab_equipment --stop-after-init`

Kết quả: 0 failed, 0 error(s) of 19 tests (25 tests lab_equipment).
Log đầy đủ: `evidence/auto_test_log.txt`

## 3. Phân quyền

### 3.1. Ma trận quyền thiết kế

| Nhóm                               | Đọc   | Ghi   | Tạo   | Xóa   |
| ---------------------------------- | ----- | ----- | ----- | ----- |
| base.group_user (nhân viên nội bộ) | Có    | Có    | Có    | Không |
| Portal, người dùng ngoài           | Không | Không | Không | Không |

Nguồn: addons/lab_equipment/security/ir.model.access.csv.

### 3.2. Kiểm thử phân quyền

| ID     | Thao tác                                 | Kết quả mong đợi | Kết quả thực tế                                                                                                                                 | Trạng thái           |
| ------ | ---------------------------------------- | ---------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- | -------------------- |
| EQ-T09 | Người dùng nội bộ bấm Delete (ORM)       | Không được phép  | AccessError: `Access Denied by ACLs for operation: unlink`. Test `test_internal_user_cannot_delete_equipment` pass (evidence/auto_test_log.txt) | Đạt (tự động)        |
| EQ-T09 | Người dùng nội bộ bấm Delete (giao diện) | Không được phép  | Không thực hiện được: module không cung cấp nhóm quyền nội bộ để gán cho user trong giao diện                                                   | Không thực hiện được |
| EQ-T10 | Portal truy cập model qua ORM            | ACL từ chối      | AccessError: `Access Denied by ACLs for operation: read`. Test `test_portal_user_cannot_read_equipment` pass (evidence/auto_test_log.txt)       | Đạt (tự động)        |
| EQ-T10 | Portal truy cập model (giao diện)        | ACL từ chối      | Portal `portal2.test@example.com` bị chuyển về `/my`, không thấy dữ liệu thiết bị (evidence/EQ-T10.png)                                         | Đạt                  |

Lưu ý: kiểm thử bằng tài khoản nội bộ thường, không dùng tài khoản Administrator (superuser bỏ qua ACL).

## 4. Backup và Restore

| Bước | Thao tác                                                 | Kết quả thực tế                                                                                                                    | Trạng thái           |
| ---- | -------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | -------------------- |
| 1    | Backup lab_erp, định dạng zip (includes filestore)       | Đã backup, file lab*erp*<thời gian>.zip (evidence/BACKUP_01.png)                                                                   | Đạt                  |
| 2    | Lưu file zip ngoài thư mục dự án                         | Lưu tại C:\Users\pc\Documents\backup_kiemthu (không đưa lên GitHub)                                                                | Đạt                  |
| 3    | Restore sang lab_erp_restore                             | Restore thành công, database lab_erp_restore đăng nhập được                                                                        | Đạt                  |
| 4    | Kiểm tra: thiết bị 4-001, báo giá PRJ-2026-001, tồn P001 | Thiết bị 4-001 có (RESTORE_01.png). Báo giá PRJ-2026-001 không tìm thấy (RESTORE_02.png). Tồn P001 không tìm thấy (RESTORE_03.png) | Không đạt (1/3 điểm) |

File zip không được đưa lên GitHub.

## 5. Các việc còn lại để hoàn tất

1. Chụp ảnh các chứng từ ở mục 1 và lưu vào thư mục anh_minh_chung.
2. Thực hiện EQ-T04, EQ-T05, EQ-T06, OPS-T01 và ghi kết quả.
3. Thực hiện EQ-T09, EQ-T10 bằng tài khoản nội bộ.
4. Thực hiện backup và restore, ghi kết quả mục 4.
5. Cập nhật trạng thái trong các bảng trên.

## Kết quả rà soát và hiệu chỉnh

Các nội dung đã thực hiện:

- Khôi phục cấu hình và khai báo module Lab Equipment.
- Loại bỏ mã nguồn Sales Extension bị trùng lặp.
- Hoàn thiện model, giao diện và phân quyền cho quy trình phê duyệt yêu cầu mua thiết bị.
- Bổ sung kiểm thử ngăn thay đổi trạng thái và người phê duyệt trái phép.
- Kiểm thử tự động thành công 19/19 test.
- Thực hiện Backup/Restore trên môi trường Docker độc lập.

Database nguồn: `nhat_review_test_v3`.

Database khôi phục: `nhat_review_restore`.

Quá trình khôi phục database thành công. Tài khoản Admin cần được đặt lại mật khẩu để đăng nhập sau khi khôi phục.
