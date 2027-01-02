# SOFTWARE TEST REPORT – LAB EQUIPMENT

## 1. Thông tin chung

| Thông tin      | Nội dung             |
| -------------- | -------------------- |
| Project        | Odoo ERP Lab         |
| Module         | Lab Equipment        |
| Technical Name | lab_equipment        |
| Version        | 19.0.1.0.0           |
| Tester         | Võ Nguyên Anh Chương |
| Test Date      | 29/12/2026           |
| Test Status    | PASS                 |

## 2. Mục tiêu kiểm thử

- Xác minh module Lab Equipment được cài đặt và hoạt động trên Odoo 19 Community.
- Kiểm tra chức năng quản lý thiết bị, danh mục thiết bị và tự động sinh mã (`EQ/xxxxx`).
- Kiểm tra tính toán tổng giá trị thiết bị.
- Kiểm tra các ràng buộc dữ liệu.
- Kiểm tra chức năng tìm kiếm, lọc và phân nhóm.
- Kiểm tra quyền truy cập của Internal User và Portal User.
- Thực hiện kiểm thử tự động bằng TransactionCase.

## 3. Môi trường kiểm thử

| Thành phần                 | Thông tin                 |
| -------------------------- | ------------------------- |
| Operating System           | Windows 11 + WSL2 (Ubuntu)|
| Container Platform         | Docker Desktop            |
| ERP System                 | Odoo 19 Community         |
| Database Management System | PostgreSQL 15             |
| Manual Testing Database    | odoo_lab                  |
| Automated Testing Database | odoo_test                 |
| IDE                        | Visual Studio Code        |
| Programming Language       | Python                    |
| Testing Framework          | Odoo TransactionCase      |
| Browser                    | Microsoft Edge / Opera    |

## 4. Kết quả kiểm thử thủ công

| Test Case | Nội dung                                          | Kết quả |
| --------- | ------------------------------------------------- | ------- |
| TC01–TC08 | Kiểm thử chức năng nghiệp vụ và ràng buộc dữ liệu | PASS    |
| TC09      | Kiểm thử phân nhóm thiết bị                       | PASS    |
| TC10–TC12 | Kiểm thử tìm kiếm và bộ lọc                       | PASS    |
| TC13      | Internal User truy cập module                     | PASS    |
| TC14      | Internal User xem danh sách thiết bị              | PASS    |
| TC15      | Internal User tạo thiết bị                        | PASS    |
| TC16      | Internal User chỉnh sửa thiết bị                  | PASS    |
| TC17      | Internal User không có tùy chọn Delete            | PASS    |
| TC18      | Internal User được phép Archive thiết bị          | PASS    |
| TC19      | Portal User bị chặn truy cập giao diện module     | PASS    |

Tổng số test case thủ công: 19.

Số test case PASS: 19.

Số test case FAIL: 0.

## 5. Kết quả kiểm thử tự động

| ID   | Test Method                 | Expected Result                              | Actual Result                  | Status |
| ---- | --------------------------- | -------------------------------------------- | ------------------------------ | ------ |
| AT01 | test_auto_sequence          | Mã thiết bị tự động sinh theo `EQ/xxxxx`     | Sinh mã tự động đúng định dạng | PASS   |
| AT02 | test_total_value            | Tổng giá trị được tính và cập nhật chính xác | Đúng công thức                 | PASS   |
| AT03 | test_state_buttons          | Trạng thái thiết bị được cập nhật chính xác  | Chuyển đổi trạng thái đúng     | PASS   |
| AT04 | test_internal_cannot_delete | Internal User không được phép xóa thiết bị   | AccessError                    | PASS   |
| AT05 | test_portal_cannot_read     | Portal User không được phép đọc thiết bị     | AccessError                    | PASS   |

### 5.1. Kết quả thực thi

- Total tests: 5 (`lab_equipment`) / 8 (tổng khi chạy chung với `lab_maintenance`)
- Passed: 5
- Failed: 0
- Errors: 0
- Test execution time: 0.23 seconds
- Exit code: 0

Thông báo kết quả từ Odoo:

0 failed, 0 error(s) of 8 tests when loading database 'odoo_test'

## 6. Kết quả kiểm thử phân quyền

| Permission | Internal User | Portal User |
| ---------- | ------------- | ----------- |
| Read       | Allow         | Deny        |
| Create     | Allow         | Deny        |
| Write      | Allow         | Deny        |
| Unlink     | Deny          | Deny        |
| Archive    | Allow         | Deny        |

Ma trận trên thể hiện chính sách ACL được thiết kế cho module. Kiểm thử thực tế đã xác minh quyền tạo, đọc, sửa, archive của Internal User; quyền unlink của Internal User và quyền read của Portal User.

## 7. Các lỗi phát hiện và xử lý

| ID     | Mô tả lỗi                                              | Nguyên nhân                                               | Cách xử lý                                                 | Status   |
| ------ | ------------------------------------------------------ | --------------------------------------------------------- | ---------------------------------------------------------- | -------- |
| BUG-01 | `NotNullViolation` trên cột `category_id` khi chạy test| Trường `category_id` bắt buộc trên model `lab.equipment`  | Tự động lấy hoặc tạo category trong `setUpClass`           | Resolved |
| BUG-02 | `ValueError: Invalid field 'groups_id' in 'res.users'` | Odoo 19 đổi tên trường phân quyền trên `res.users`        | Đổi `groups_id` thành `group_ids` trong file test          | Resolved |

## 8. Tổng hợp kết quả

| Test Type         | Total | Passed | Failed | Pass Rate |
| ----------------- | ----: | -----: | -----: | --------: |
| Manual Testing    |    19 |     19 |      0 |      100% |
| Automated Testing |     5 |      5 |      0 |      100% |
| Total             |    24 |     24 |      0 |      100% |

## 9. Giới hạn kiểm thử

- Module được kiểm thử trong môi trường localhost.
- Phạm vi hiện tại là mô hình Single Company.
- Chưa thực hiện kiểm thử tải và hiệu năng chuyên sâu.
- Kết quả PASS chỉ áp dụng cho các test case đã thực hiện.

## 10. Kết luận

Module Lab Equipment đã vượt qua 19 test case thủ công và 5 test case tự động.

Các chức năng quản lý thiết bị, tự động sinh mã, tính toán tổng giá trị, kiểm tra ràng buộc dữ liệu, chuyển đổi trạng thái và các quyền truy cập đã kiểm thử hoạt động đúng với kết quả mong đợi.

Module đạt yêu cầu trong phạm vi kiểm thử hiện tại và đủ điều kiện chuyển sang giai đoạn phát triển module Sales Extension.

## 11. Test Evidence – Minh chứng kiểm thử

### 11.1. Cài đặt module

Module Lab Equipment được cài đặt thành công trên Odoo 19 Community.
![Cài đặt module](evidence/lab_equipment/01_module_installed.png)

### 11.2. Kiểm tra dữ liệu danh mục

Hệ thống hiển thị các danh mục thiết bị mặc định.

![Equipment Categories](evidence/lab_equipment/02_categoriess.png)

### 11.3. Danh sách thiết bị

Hệ thống hiển thị danh sách thiết bị cùng mã tự sinh `EQ/00001`.

![Equipment List](evidence/lab_equipment/03_equipment_list.png)

### 11.4. Kiểm tra tính toán tổng giá trị

Công thức: Total Value = Quantity × Unit Price.

![Total Value](evidence/lab_equipment/04_total_value.png)

### 11.5. Kiểm tra ràng buộc dữ liệu

#### a. Kiểm tra mã thiết bị trùng lặp

Hệ thống không cho phép tạo thiết bị có mã đã tồn tại.

![Duplicate Code](evidence/lab_equipment/05a_duplicate_code.png)

#### b. Kiểm tra số lượng không hợp lệ

Hệ thống không cho phép lưu thiết bị có số lượng nhỏ hơn hoặc bằng 0.

![Invalid Quantity](evidence/lab_equipment/05b_invalid_quantity.png)

#### c. Kiểm tra đơn giá âm

Hệ thống không cho phép lưu thiết bị có đơn giá âm.

![Negative Price](evidence/lab_equipment/05c_negative_price.png)

### 11.6. Kiểm tra phân nhóm theo trạng thái

Thiết bị được phân nhóm theo Available, In Use và Maintenance.

![Group By Status](evidence/lab_equipment/06_group_by_status.png)

### 11.7. Kiểm tra phân nhóm theo danh mục

Thiết bị được phân nhóm theo danh mục tương ứng.

![Group By Category](evidence/lab_equipment/07_group_by_category.png)

### 11.8. Kiểm thử phân quyền Internal User

#### a. Quyền truy cập module

Internal User được phép truy cập module Lab Equipment.

![Internal User Access](evidence/lab_equipment/08a_internal_user_access.png)

#### b. Giới hạn quyền xóa

Internal User không có tùy chọn Delete trong giao diện quản lý thiết bị.

![Internal User No Delete](evidence/lab_equipment/08b_internal_user_no_delete.png)

#### c. Kiểm tra ACL trong cơ sở dữ liệu

Kết quả truy vấn PostgreSQL xác nhận cấu hình quyền Read, Write, Create được bật và quyền Unlink bị tắt đối với nhóm Internal User.

![Database ACL](evidence/lab_equipment/08c_database_acl.png)

### 11.9. Kiểm thử phân quyền Portal User

Portal User không truy cập được giao diện quản lý thiết bị.

![Portal Access Denied](evidence/lab_equipment/09_portal_access_denied.png)

### 11.10. Kiểm thử tự động

Bộ kiểm thử tự động được thực thi trên database `odoo_test`.

Kết quả:

- Total tests: 5 (`lab_equipment`) / 8 (toàn bộ)
- Passed: 5
- Failed: 0
- Errors: 0
- Exit code: 0

![Automated Testing](evidence/lab_equipment/10_automated_tests.png)

---

# TEST REPORT – LAB SALES EXTENSION

## 1. Thông tin kiểm thử

- Module: Lab Sales Extension
- Technical Name: lab_sale_extension
- Version: 19.0.1.0.0
- Odoo Version: 19.0
- Database: odoo_lab
- Database Management System: PostgreSQL 15
- Environment: Docker Desktop, WSL2 (Ubuntu), Windows 11
- Testing Date: 29/12/2026
- Tester: Võ Nguyên Anh Chương
- Testing Method: Manual Testing, Database Verification

## 2. Mục tiêu kiểm thử

- Kiểm tra khả năng cài đặt module mở rộng.
- Kiểm tra Model Inheritance trên `sale.order`.
- Kiểm tra View Inheritance trên Sales Order Form.
- Kiểm tra khả năng lưu trữ Internal Project Code.
- Kiểm tra hành vi khi nhân bản báo giá.
- Kiểm tra quy trình xác nhận đơn bán hàng.
- Kiểm tra ảnh hưởng đến các chức năng hiện có (O2C, P2P, MRP, Lab Equipment).
- Kiểm tra khả năng Upgrade và bảo toàn dữ liệu.

## 3. Kiểm tra cài đặt module

| ID     | Nội dung kiểm tra         | Kết quả mong đợi               | Kết quả thực tế                       | Status |
| ------ | ------------------------- | ------------------------------ | ------------------------------------- | ------ |
| INS-01 | Cài đặt module            | Module được cài đặt thành công | Module installed                      | PASS   |
| INS-02 | Kiểm tra database         | Tồn tại cột lưu mã dự án       | Cột được tạo thành công               | PASS   |
| INS-03 | Kiểm tra View Inheritance | Hiển thị Internal Project Code | Trường hiển thị trên Sales Order Form | PASS   |

### Evidence

- [INS-01 - Module Installed](evidence/lab_sale_extension/01_module_installed.png)
- [INS-02 - Database Field](evidence/lab_sale_extension/02_database_field.png)
- [INS-03 - Inherited Form](evidence/lab_sale_extension/03_inherited_form.png)

## 4. Functional Testing

| Test Case | Nội dung kiểm thử   | Kết quả mong đợi                         | Kết quả thực tế                    | Status |
| --------- | ------------------- | ---------------------------------------- | ---------------------------------- | ------ |
| SO-T01    | Tạo và lưu mã dự án | Mã dự án được lưu và hiển thị khi mở lại | Lưu thành công                     | PASS   |
| SO-T02    | Duplicate báo giá   | Mã dự án không được sao chép             | Bản sao có mã dự án trống          | PASS   |
| SO-T03    | Confirm báo giá     | Đơn hàng được xác nhận và tạo Delivery   | Đơn chuyển sang Sales Order        | PASS   |

### Evidence – SO-T01

- [Project Code Saved](evidence/lab_sale_extension/04_project_code_saved.png)
- [Project Code Database](evidence/lab_sale_extension/05_project_code_database.png)

### Evidence – SO-T02

- [Duplicate Quotation](evidence/lab_sale_extension/06_duplicate_quotation.png)
- [Duplicate Database](evidence/lab_sale_extension/07_duplicate_database.png)

### Evidence – SO-T03

- [Confirmed Sale Order](evidence/lab_sale_extension/08_confirmed_sale_order.png)
- [Delivery Created](evidence/lab_sale_extension/09_delivery_created.png)
- [Confirmed Order Database](evidence/lab_sale_extension/10_confirmed_order_database.png)

## 5. Regression Testing

| Test Case | Nội dung kiểm thử         | Kết quả mong đợi                             | Kết quả thực tế                                    | Status |
| --------- | ------------------------- | -------------------------------------------- | -------------------------------------------------- | ------ |
| REG-01    | Kiểm tra đơn bán hàng cũ  | Dữ liệu O2C được bảo toàn                    | SO, Delivery và Invoice không thay đổi             | PASS   |
| REG-02    | Kiểm tra đơn mua hàng cũ  | Dữ liệu P2P được bảo toàn                    | PO, Receipt và Vendor Bill không thay đổi          | PASS   |
| REG-03    | Kiểm tra tồn kho & MRP    | Tồn kho phù hợp, lệnh sản xuất MO Done       | Tồn kho khớp sau giao dịch                         | PASS   |
| REG-04    | Kiểm tra Lab Equipment    | Dữ liệu, công thức và ACL không bị ảnh hưởng | Các nội dung kiểm tra hoạt động đúng               | PASS   |
| REG-05    | Sales không nhập mã dự án | Confirm thành công khi mã dự án trống        | Xác nhận đơn hàng thành công                       | PASS   |
| REG-06    | Upgrade module            | Module hoạt động và dữ liệu được bảo toàn    | Upgrade thành công, không phát hiện lỗi liên quan  | PASS   |

### Evidence – REG-01 (O2C)

- [Old Sale Order](evidence/lab_sale_extension/11_regression_old_sale_order.png)
- [Old Delivery](evidence/lab_sale_extension/12_regression_old_delivery.png)
- [Old Invoice](evidence/o2c_invoice.png)

### Evidence – REG-02 (P2P)

- [Old Purchase Order](evidence/lab_sale_extension/14_regression_old_purchase_order.png)
- [Old Receipt](evidence/lab_sale_extension/15_regression_old_receipt.png)
- [Old Vendor Bill](evidence/p2p_bill.png)

### Evidence – REG-03 (MRP & Stock)

- [Manufacturing Order Done](evidence/mrp_mo_done.png)
- [Product Stock](evidence/lab_sale_extension/17_regression_product_stock.png)

### Evidence – REG-04 (Lab Equipment)

- [Equipment List](evidence/lab_sale_extension/20_regression_equipment_list.png)
- [Equipment Computed Field](evidence/lab_sale_extension/21_regression_equipment_compute.png)
- [Equipment ACL](evidence/lab_sale_extension/22_regression_equipment_acl.png)

### Evidence – REG-05 (Không nhập mã dự án)

- [Sale Without Project Code](evidence/lab_sale_extension/23_regression_sale_without_project.png)
- [Delivery Without Project Code](evidence/lab_sale_extension/24_regression_delivery_without_project.png)

### Evidence – REG-06 (Upgrade module)

- [Module After Upgrade](evidence/lab_sale_extension/27_regression_module_after_upgrade.png)
- [Form After Upgrade](evidence/lab_sale_extension/29_regression_form_after_upgrade.png)

## 6. Test Summary

| Testing Category          | Total | Passed | Failed |
| ------------------------- | ----: | -----: | -----: |
| Installation Verification |     3 |      3 |      0 |
| Functional Testing        |     3 |      3 |      0 |
| Regression Testing        |     6 |      6 |      0 |
| Total                     |    12 |     12 |      0 |

- Pass Rate: 100%
- Failed Checks: 0
- Overall Result: PASS

## 7. Limitations

- Testing was performed in a local Docker environment.
- Testing focused on the configured sample business data.
- Automated tests were not implemented for this module.
- Performance and concurrent-user testing were not performed.
- Upgrade testing was performed on the same module version.

## 8. Conclusion

Module Lab Sales Extension đã được cài đặt và kiểm thử thành công trên Odoo 19.

Module sử dụng Model Inheritance và View Inheritance để bổ sung trường Internal Project Code mà không chỉnh sửa trực tiếp mã nguồn lõi của Odoo.

Các chức năng lưu dữ liệu, nhân bản báo giá, xác nhận đơn hàng và nâng cấp module đều vượt qua các kịch bản kiểm thử đã thực hiện, không phát hiện lỗi hồi quy đối với quy trình bán hàng, mua hàng, sản xuất/tồn kho và module Lab Equipment.

---

# Lab Maintenance Test Report

## 1. Module Information

- Module: lab_maintenance
- Version: 19.0.1.0.0
- Platform: Odoo 19 Community
- Main database: odoo_lab
- Test database: odoo_test
- Test date: 2026-12-29

## 2. Manual Test Results

| Test ID | Test Scenario | Result |
| --- | --- | --- |
| MT-01 | Create and submit request (`draft -> submitted`) | PASS |
| MT-02 | Manager approves request (`submitted -> approved`) | PASS |
| MT-03 | Complete maintenance request (`approved -> done`) | PASS |
| MT-04 | Reject request with reason (`submitted -> rejected`) | PASS |
| MT-05 | Reset rejected request to draft (`rejected -> draft`) | PASS |
| SEC-01 | Normal user blocked from approving | PASS |
| SEC-02 | Reject without reason blocked with `UserError` | PASS |

## 3. Automated Test Results

| Test ID | Test Method | Scenario | Result |
| --- | --- | --- | --- |
| AT-01 | `test_sequence_and_approve_flow` | Sinh mã `MNT/xxxxx`, luồng duyệt `draft -> submitted -> approved -> done` | PASS |
| AT-02 | `test_user_cannot_approve` | Người dùng thường bị chặn duyệt (`AccessError`) | PASS |
| AT-03 | `test_reject_requires_reason` | Từ chối thiếu lý do báo `UserError`; có lý do lưu và chuyển `rejected` | PASS |

- Total automated tests: 3 (`lab_maintenance`)
- Passed: 3
- Failed: 0
- Errors: 0
- Combined run (`lab_equipment` + `lab_maintenance`): `0 failed, 0 error(s) of 8 tests when loading database 'odoo_test'`

## 4. Evidence

- evidence/lab_maintenance/01_maintenance_approved_done.png
- evidence/lab_maintenance/02_maintenance_rejected.png
- evidence/test_result.png
- logs/test_run.log

## 5. Limitations

- Results are based on the reported laboratory execution.
- Full concurrency stress testing was not performed.
- Production performance was not evaluated.
- Backup and restore acceptance remains a separate section.

## 6. Conclusion

The tested Lab Maintenance workflows and access-control scenarios passed (`3/3` automated tests, `8/8` combined tests with `lab_equipment`). Final deployment acceptance requires persistence and backup recovery verification.

---

# Final Deployment Acceptance Report

Test date: 2026-12-29

## 1. Persistence Testing

| ID | Test Scenario | Result |
| --- | --- | --- |
| PT-01 | Docker Compose down and up | PASS |
| PT-02 | Equipment data persistence | PASS |
| PT-03 | Maintenance history persistence | PASS |
| PT-04 | Sales order persistence | PASS |

## 2. Backup and Restore Testing

| ID | Test Scenario | Result |
| --- | --- | --- |
| BR-01 | Create ZIP backup with filestore | PASS |
| BR-02 | Restore into a separate database | PASS |
| BR-03 | Verify equipment records | PASS |
| BR-04 | Verify maintenance history | PASS |
| BR-05 | Verify sales order and customer records | PASS |
| BR-06 | Download and open restored attachment | PASS |

## 3. Evidence

- evidence/backup_zip.png
- evidence/database_restored.png
- evidence/restored_attachment.png

## 4. Final Technical Acceptance

| Component | Result |
| --- | --- |
| Docker deployment | PASS |
| Odoo configuration | PASS |
| Order to Cash (O2C) | PASS |
| Procure to Pay (P2P) | PASS |
| Manufacturing (MRP) | PASS |
| Lab Equipment | PASS |
| Lab Sales Extension | PASS |
| Lab Maintenance | PASS |
| Manual testing | PASS |
| Automated testing (8/8 tests) | PASS |
| Access control testing | PASS |
| Data persistence | PASS |
| Backup and restore | PASS |

## 5. Limitations

- Results reflect the reported laboratory execution.
- Recovery testing uses representative business records.
- Production performance and concurrency stress testing were not performed.

## 6. Conclusion

The implemented ERP laboratory system has passed the defined technical acceptance scenarios (`0 failed, 0 error(s) of 8 tests` on `odoo_test`). The project is ready for version control, collaboration and final review.