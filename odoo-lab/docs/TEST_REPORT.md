# SOFTWARE TEST REPORT – LAB EQUIPMENT

## 1. Thông tin chung

| Thông tin      | Nội dung        |
| -------------- | --------------- |
| Project        | Odoo ERP Lab    |
| Module         | Lab Equipment   |
| Technical Name | lab_equipment   |
| Version        | 19.0.1.0.0      |
| Tester         | Trương Anh Tuấn |
| Test Date      | 11/12/2026      |
| Test Status    | PASS            |

## 2. Mục tiêu kiểm thử

- Xác minh module Lab Equipment được cài đặt và hoạt động trên Odoo 19 Community.
- Kiểm tra chức năng quản lý thiết bị và danh mục thiết bị.
- Kiểm tra tính toán tổng giá trị thiết bị.
- Kiểm tra các ràng buộc dữ liệu.
- Kiểm tra chức năng tìm kiếm, lọc và phân nhóm.
- Kiểm tra quyền truy cập của Internal User và Portal User.
- Thực hiện kiểm thử tự động bằng TransactionCase.

## 3. Môi trường kiểm thử

| Thành phần                 | Thông tin            |
| -------------------------- | -------------------- |
| Operating System           | Windows 11           |
| Container Platform         | Docker Desktop       |
| ERP System                 | Odoo 19 Community    |
| Database Management System | PostgreSQL 15        |
| Manual Testing Database    | odoo_lab             |
| Automated Testing Database | odoo_test            |
| IDE                        | Visual Studio Code   |
| Programming Language       | Python               |
| Testing Framework          | Odoo TransactionCase |
| Browser                    | Microsoft Edge       |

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
| AT01 | test_total_value            | Tổng giá trị được tính và cập nhật chính xác | 36.000.000 và 24.000.000 VND   | PASS   |
| AT02 | test_state_buttons          | Trạng thái thiết bị được cập nhật chính xác  | In Use, Maintenance, Available | PASS   |
| AT03 | test_internal_cannot_delete | Internal User không được phép xóa thiết bị   | AccessError                    | PASS   |
| AT04 | test_portal_cannot_read     | Portal User không được phép đọc thiết bị     | AccessError                    | PASS   |

### 5.1. Kết quả thực thi

- Total tests: 4
- Passed: 4
- Failed: 0
- Errors: 0
- Test execution time: 0.14 seconds
- Exit code: 0

Thông báo kết quả từ Odoo:

0 failed, 0 error(s) of 4 tests when loading database 'odoo_test'

## 6. Kết quả kiểm thử phân quyền

| Permission | Internal User | Portal User |
| ---------- | ------------- | ----------- |
| Read       | Allow         | Deny        |
| Create     | Allow         | Deny        |
| Write      | Allow         | Deny        |
| Unlink     | Deny          | Deny        |
| Archive    | Allow         | Deny        |

Ma trận trên thể hiện chính sách ACL được thiết kế cho module. Kiểm thử thực tế đã xác minh quyền tạo, đọc, sửa, archive của Internal User; quyền unlink của Internal User và quyền read của Portal User. Các thao tác create, write và unlink của Portal User chưa được kiểm thử riêng ở cấp ORM.

## 7. Các lỗi phát hiện và xử lý

| ID     | Mô tả lỗi                                        | Nguyên nhân                               | Cách xử lý                              | Status   |
| ------ | ------------------------------------------------ | ----------------------------------------- | --------------------------------------- | -------- |
| BUG-01 | XML ParseError                                   | Có dòng trống trước XML declaration       | Xóa dòng trống đầu file XML             | Resolved |
| BUG-02 | ImportError khi cài đặt module                   | Import sai tên equipment thành equipmenty | Sửa tên import trong models/**init**.py | Resolved |
| BUG-03 | Lab Equipment không xuất hiện trong App Launcher | ACL chưa được nạp vào database            | Sửa định dạng CSV và cập nhật module    | Resolved |

## 8. Tổng hợp kết quả

| Test Type         | Total | Passed | Failed | Pass Rate |
| ----------------- | ----: | -----: | -----: | --------: |
| Manual Testing    |    19 |     19 |      0 |      100% |
| Automated Testing |     4 |      4 |      0 |      100% |
| Total             |    23 |     23 |      0 |      100% |

## 9. Giới hạn kiểm thử

- Module được kiểm thử trong môi trường localhost.
- Phạm vi hiện tại là mô hình Single Company.
- Chưa thực hiện kiểm thử tải và hiệu năng chuyên sâu.
- Chưa kiểm thử đầy đủ mọi thao tác của Portal User ở cấp ORM.
- Chưa thực hiện regression testing cho module Sales Extension.
- Kết quả PASS chỉ áp dụng cho các test case đã thực hiện.

## 10. Kết luận

Module Lab Equipment đã vượt qua 19 test case thủ công và 4 test case tự động.

Các chức năng quản lý thiết bị, tính toán tổng giá trị, kiểm tra ràng buộc dữ liệu, chuyển đổi trạng thái và các quyền truy cập đã kiểm thử hoạt động đúng với kết quả mong đợi.

Module đạt yêu cầu trong phạm vi kiểm thử hiện tại và đủ điều kiện chuyển sang giai đoạn phát triển module Sales Extension.

## 11. Test Evidence – Minh chứng kiểm thử

### 11.1. Cài đặt module

Module Lab Equipment được cài đặt thành công trên Odoo 19 Community.

![Module Installed](evidence/lab_equipment/01_module_installed.png)

### 11.2. Kiểm tra dữ liệu danh mục

Hệ thống hiển thị ba danh mục thiết bị mặc định: Accessories, Computers và Network Devices.

![Equipment Categories](evidence/lab_equipment/02_categories.png)

### 11.3. Danh sách thiết bị

Hệ thống hiển thị danh sách thiết bị cùng các thông tin quản lý cần thiết.

![Equipment List](evidence/lab_equipment/03_equipment_list.png)

### 11.4. Kiểm tra tính toán tổng giá trị

Công thức: Total Value = Quantity × Unit Price.

Kết quả mong đợi: 3 × 12.000.000 = 36.000.000 VND.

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

Portal User không truy cập được giao diện quản lý thiết bị và được chuyển hướng về trang My Account.

![Portal Access Denied](evidence/lab_equipment/09_portal_access_denied.png)

### 11.10. Kiểm thử tự động

Bộ kiểm thử tự động được thực thi trên database odoo_test.

Kết quả:

- Total tests: 4
- Passed: 4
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
- Environment: Docker Desktop, Windows 11
- Testing Date: 12/12/2026
- Tester: Trương Anh Tuấn
- Testing Method: Manual Testing, Database Verification

## 2. Mục tiêu kiểm thử

- Kiểm tra khả năng cài đặt module mở rộng.
- Kiểm tra Model Inheritance trên sale.order.
- Kiểm tra View Inheritance trên Sales Order Form.
- Kiểm tra khả năng lưu trữ Internal Project Code.
- Kiểm tra hành vi khi nhân bản báo giá.
- Kiểm tra quy trình xác nhận đơn bán hàng.
- Kiểm tra ảnh hưởng đến các chức năng hiện có.
- Kiểm tra khả năng Upgrade và bảo toàn dữ liệu.

## 3. Kiểm tra cài đặt module

| ID     | Nội dung kiểm tra         | Kết quả mong đợi               | Kết quả thực tế                       | Status |
| ------ | ------------------------- | ------------------------------ | ------------------------------------- | ------ |
| INS-01 | Cài đặt module            | Module được cài đặt thành công | Module installed                      | PASS   |
| INS-02 | Kiểm tra database         | Tồn tại cột lab_project_code   | Cột được tạo thành công               | PASS   |
| INS-03 | Kiểm tra View Inheritance | Hiển thị Internal Project Code | Trường hiển thị trên Sales Order Form | PASS   |

### Evidence

- [INS-01 - Module Installed](evidence/lab_sale_extension/01_module_installed.png)
- [INS-02 - Database Field](evidence/lab_sale_extension/02_database_field.png)
- [INS-03 - Inherited Form](evidence/lab_sale_extension/03_inherited_form.png)

## 4. Functional Testing

| Test Case | Nội dung kiểm thử   | Kết quả mong đợi                         | Kết quả thực tế                    | Status |
| --------- | ------------------- | ---------------------------------------- | ---------------------------------- | ------ |
| SO-T01    | Tạo và lưu mã dự án | Mã dự án được lưu và hiển thị khi mở lại | S00002 lưu PRJ-2026-001 thành công | PASS   |
| SO-T02    | Duplicate báo giá   | Mã dự án không được sao chép             | S00003 có mã dự án trống           | PASS   |
| SO-T03    | Confirm báo giá     | Đơn hàng được xác nhận và tạo Delivery   | S00002 chuyển sang Sales Order     | PASS   |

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
| REG-01    | Kiểm tra đơn bán hàng cũ  | Dữ liệu O2C được bảo toàn                    | S00001, Delivery và Invoice không thay đổi         | PASS   |
| REG-02    | Kiểm tra đơn mua hàng cũ  | Dữ liệu P2P được bảo toàn                    | P00001, Receipt và Vendor Bill không thay đổi      | PASS   |
| REG-03    | Kiểm tra tồn kho          | Tồn kho phù hợp với giao dịch                | On Hand = 7, Forecasted = 5 tại thời điểm kiểm thử | PASS   |
| REG-04    | Kiểm tra Lab Equipment    | Dữ liệu, công thức và ACL không bị ảnh hưởng | Các nội dung kiểm tra hoạt động đúng               | PASS   |
| REG-05    | Sales không nhập mã dự án | Confirm thành công khi mã dự án trống        | S00003 được xác nhận thành công                    | PASS   |
| REG-06    | Upgrade module            | Module hoạt động và dữ liệu được bảo toàn    | Upgrade thành công, không phát hiện lỗi liên quan  | PASS   |

### Evidence – REG-01

- [Old Sale Order](evidence/lab_sale_extension/11_regression_old_sale_order.png)
- [Old Delivery](evidence/lab_sale_extension/12_regression_old_delivery.png)
- [Old Invoice](evidence/lab_sale_extension/13_regression_old_invoice.png)

### Evidence – REG-02

- [Old Purchase Order](evidence/lab_sale_extension/14_regression_old_purchase_order.png)
- [Old Receipt](evidence/lab_sale_extension/15_regression_old_receipt.png)
- [Old Vendor Bill](evidence/lab_sale_extension/16_regression_old_vendor_bill.png)

### Evidence – REG-03

- [Product Stock](evidence/lab_sale_extension/17_regression_product_stock.png)
- [Forecasted Stock](evidence/lab_sale_extension/18_regression_forecasted_stock.png)
- [Stock Database](evidence/lab_sale_extension/19_regression_stock_database.png)

### Evidence – REG-04

- [Equipment List](evidence/lab_sale_extension/20_regression_equipment_list.png)
- [Equipment Computed Field](evidence/lab_sale_extension/21_regression_equipment_compute.png)
- [Equipment ACL](evidence/lab_sale_extension/22_regression_equipment_acl.png)

### Evidence – REG-05

- [Sale Without Project Code](evidence/lab_sale_extension/23_regression_sale_without_project.png)
- [Delivery Without Project Code](evidence/lab_sale_extension/24_regression_delivery_without_project.png)
- [Optional Field Database](evidence/lab_sale_extension/25_regression_optional_field_database.png)

### Evidence – REG-06

- [Before Upgrade](evidence/lab_sale_extension/26_regression_before_upgrade.png)
- [Module After Upgrade](evidence/lab_sale_extension/27_regression_module_after_upgrade.png)
- [Database After Upgrade](evidence/lab_sale_extension/28_regression_after_upgrade.png)
- [Form After Upgrade](evidence/lab_sale_extension/29_regression_form_after_upgrade.png)
- [Upgrade Logs](evidence/lab_sale_extension/30_regression_upgrade_logs.png)

## 6. Test Summary

| Testing Category          | Total | Passed | Failed |
| ------------------------- | ----: | -----: | -----: |
| Installation Verification |     3 |      3 |      0 |
| Functional Testing        |     3 |      3 |      0 |
| Regression Testing        |     6 |      6 |      0 |
| Total                     |    12 |     12 |      0 |

- Pass Rate: 100%
- Failed Checks: 0
- Evidence Images: 30
- Overall Result: PASS

## 7. Limitations

- Testing was performed in a local Docker environment.
- Testing focused on the configured sample business data.
- Automated tests were not implemented for this module.
- Performance and concurrent-user testing were not performed.
- Upgrade testing was performed on the same module version.
- Cross-version database migration was not tested.
- REG-04 verified existing ACL configuration, not a complete permission retest.
- Backup restoration is outside the scope of this test report.

## 8. Conclusion

Module Lab Sales Extension đã được cài đặt và kiểm thử
thành công trên Odoo 19.

Module sử dụng Model Inheritance và View Inheritance để
bổ sung trường Internal Project Code mà không chỉnh sửa
trực tiếp mã nguồn lõi của Odoo.

Các chức năng lưu dữ liệu, nhân bản báo giá, xác nhận đơn
hàng và nâng cấp module đều vượt qua các kịch bản kiểm thử
đã thực hiện.

Không phát hiện lỗi hồi quy trong phạm vi kiểm thử đối với
quy trình bán hàng, mua hàng, tồn kho và module Lab Equipment.

Module đạt yêu cầu trong phạm vi kiểm thử đã xác định và
sẵn sàng cho bước tích hợp tiếp theo.

---

# Lab Maintenance Test Report

## 1. Module Information

- Module: lab_maintenance
- Version: 19.0.1.0.0
- Platform: Odoo 19 Community
- Main database: odoo_lab
- Test database: odoo_maintenance_test
- Test date: 2026-12-13

## 2. Manual Test Results

| Test ID | Test Scenario | Result |
|---|---|---|
| MT-01 | Create and submit request | PASS |
| MT-02 | Manager approves request | PASS |
| MT-03 | Start maintenance and update equipment | PASS |
| MT-04 | Complete and restore equipment status | PASS |
| MT-05 | Reject request with reason | PASS |
| SEC-01 | Employee approval controls | PASS |
| SEC-02 | Manager self-approval prevention | PASS |
| SEC-03 | Duplicate active request prevention | PASS |
| SEC-04 | Portal access restriction | PASS |

## 3. Automated Test Results

| Test ID | Scenario | Result |
|---|---|---|
| AT-01 | Request creation and sequence | PASS |
| AT-02 | Complete maintenance workflow | PASS |
| AT-03 | Restore In Use status | PASS |
| AT-04 | Request rejection | PASS |
| AT-05 | Self-approval prevention | PASS |
| AT-06 | Employee approval restriction | PASS |
| AT-07 | Portal read restriction | PASS |
| AT-08 | Duplicate active request | PASS |
| AT-09 | Direct state write restriction | PASS |
| AT-10 | Request deletion restriction | PASS |
| AT-11 | Direct maintenance restriction | PASS |
| AT-12 | Record-level access control | PASS |

Total automated tests: 12
Passed: 12
Failed: 0
Errors: 0

## 4. Evidence

- evidence/lab_maintenance/57_equipment_under_maintenance.png
- evidence/lab_maintenance/58_maintenance_completed.png
- evidence/lab_maintenance/59_maintenance_rejected.png
- evidence/lab_maintenance/60_duplicate_active_request_blocked.png
- evidence/lab_maintenance/61_automated_tests.png
- logs/maintenance_automated_tests.log

## 5. Limitations

- Results are based on the reported laboratory execution.
- Full concurrency stress testing was not performed.
- Production performance was not evaluated.
- Automated tests do not cover every SRS requirement.
- Backup and restore acceptance remains a separate test.

## 6. Conclusion

The tested Lab Maintenance workflows and access-control
scenarios passed. Final deployment acceptance requires
persistence and backup recovery verification.

---

# Final Deployment Acceptance Report

Test date: 2026-12-13

## 1. Persistence Testing

| ID | Test Scenario | Result |
|---|---|---|
| PT-01 | Docker Compose down and up | PASS |
| PT-02 | Equipment data persistence | PASS |
| PT-03 | Maintenance history persistence | PASS |
| PT-04 | Sales order persistence | PASS |

## 2. Backup and Restore Testing

| ID | Test Scenario | Result |
|---|---|---|
| BR-01 | Create ZIP backup with filestore | PASS |
| BR-02 | Restore into a separate database | PASS |
| BR-03 | Verify equipment records | PASS |
| BR-04 | Verify maintenance history | PASS |
| BR-05 | Verify sales order S00001 | PASS |
| BR-06 | Verify customer records | PASS |
| BR-07 | Download and open restored attachment | PASS |

## 3. Evidence

- evidence/62_database_restored.png
- evidence/63_restored_attachment.png

## 4. Final Technical Acceptance

| Component | Result |
|---|---|
| Docker deployment | PASS |
| Odoo configuration | PASS |
| Order to Cash | PASS |
| Procure to Pay | PASS |
| Lab Equipment | PASS |
| Lab Sales Extension | PASS |
| Lab Maintenance | PASS |
| Manual testing | PASS |
| Automated testing | PASS |
| Access control testing | PASS |
| Data persistence | PASS |
| Backup and restore | PASS |

## 5. Limitations

- Results reflect the reported laboratory execution.
- Recovery testing uses representative business records.
- Full database comparison was not performed.
- Production performance and concurrency stress testing
  were not performed.
- GitHub and Jira collaboration acceptance remains pending.

## 6. Conclusion

The implemented ERP laboratory system has passed the
defined technical acceptance scenarios. The project is
ready for version control, collaboration and final review.
