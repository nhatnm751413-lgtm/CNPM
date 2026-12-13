# SOFTWARE REQUIREMENTS SPECIFICATION

# LAB MAINTENANCE

## 1. Document Information

- Project: Odoo ERP Lab
- Module: Lab Maintenance
- Technical Name: lab_maintenance
- Version: 19.0.1.0.0
- Author: Trương Anh Tuấn
- Platform: Odoo 19 Community
- Dependency: lab_equipment
- Status: Draft

## 2. Introduction

### 2.1. Purpose

Xây dựng module quản lý yêu cầu và phê duyệt bảo trì
thiết bị trên nền tảng Odoo 19 Community.

### 2.2. Scope

Module hỗ trợ tạo yêu cầu, gửi phê duyệt, phê duyệt,
từ chối, thực hiện bảo trì, hoàn thành và tra cứu
lịch sử bảo trì thiết bị.

Module mở rộng Lab Equipment mà không chỉnh sửa
trực tiếp mã nguồn lõi Odoo.

### 2.3. Out of Scope

- Quản lý chi phí bảo trì.
- Quản lý linh kiện thay thế.
- Bảo trì định kỳ tự động.
- Tích hợp nhà cung cấp dịch vụ bảo trì.
- Tích hợp kế toán và tồn kho.
- Thông báo qua email.
- Phân quyền đa công ty.
- Hủy hoặc mở lại yêu cầu đã kết thúc.

## 3. Current System (AS-IS)

Module Lab Equipment hiện cho phép người dùng nội bộ
thay đổi trực tiếp trạng thái thiết bị.

Hệ thống chưa có quy trình yêu cầu và phê duyệt bảo trì,
chưa lưu lịch sử từng đợt bảo trì và chưa kiểm soát
quyền chuyển trạng thái theo vai trò nghiệp vụ.

## 4. Proposed System (TO-BE)

Nhân viên tạo yêu cầu bảo trì và gửi quản lý phê duyệt.

Quản lý có thể phê duyệt hoặc từ chối yêu cầu.

Yêu cầu đã được phê duyệt có thể bắt đầu bảo trì.

Khi bắt đầu bảo trì, thiết bị chuyển sang Maintenance.

Khi hoàn thành, thiết bị được khôi phục về trạng thái
trước khi bảo trì.

## 5. Actors

### 5.1. Maintenance Employee

- Tạo yêu cầu bảo trì.
- Xem yêu cầu của mình.
- Chỉnh sửa yêu cầu của mình khi Draft.
- Gửi yêu cầu phê duyệt.
- Theo dõi trạng thái yêu cầu.

### 5.2. Maintenance Manager

- Kế thừa chức năng của Maintenance Employee.
- Xem toàn bộ yêu cầu.
- Phê duyệt yêu cầu của người khác.
- Từ chối yêu cầu.
- Bắt đầu bảo trì.
- Xác nhận hoàn thành bảo trì.
- Theo dõi lịch sử bảo trì.

### 5.3. Portal User

Không có quyền truy cập module.

## 6. Functional Requirements

| ID     | Requirement                         | Priority |
| ------ | ----------------------------------- | -------- |
| FR-M01 | Create maintenance request          | Must     |
| FR-M02 | Generate unique request code        | Must     |
| FR-M03 | Edit own draft request              | Must     |
| FR-M04 | Submit request                      | Must     |
| FR-M05 | Approve request                     | Must     |
| FR-M06 | Reject request with reason          | Must     |
| FR-M07 | Start maintenance                   | Must     |
| FR-M08 | Complete maintenance                | Must     |
| FR-M09 | Search, filter and group requests   | Must     |
| FR-M10 | View equipment maintenance history  | Must     |
| FR-M11 | Record approval user and timestamps | Must     |
| FR-M12 | Role-based access control           | Must     |

## 7. Non-functional Requirements

| ID      | Category        | Requirement                           |
| ------- | --------------- | ------------------------------------- |
| NFR-M01 | Security        | Enforce server-side authorization     |
| NFR-M02 | Data Integrity  | Prevent invalid state transitions     |
| NFR-M03 | Usability       | Consistent Odoo interface             |
| NFR-M04 | Maintainability | No Odoo core modification             |
| NFR-M05 | Compatibility   | Odoo 19 Community                     |
| NFR-M06 | Reliability     | Preserve data during upgrade          |
| NFR-M07 | Testability     | Manual and automated tests            |
| NFR-M08 | Traceability    | Link requirements to design and tests |

## 8. Business Rules

| ID     | Business Rule                                                     |
| ------ | ----------------------------------------------------------------- |
| BR-M01 | Request code must be unique                                       |
| BR-M02 | Equipment is required                                             |
| BR-M03 | Maintenance reason is required                                    |
| BR-M04 | Initial state must be Draft                                       |
| BR-M05 | Only the requester can edit own draft content                     |
| BR-M06 | Only Submitted requests can be approved or rejected               |
| BR-M07 | Only managers can approve or reject requests                      |
| BR-M08 | Requesters cannot approve their own requests                      |
| BR-M09 | Rejection reason is required when rejecting                       |
| BR-M10 | Only Approved requests can start maintenance                      |
| BR-M11 | Starting maintenance changes equipment state to Maintenance       |
| BR-M12 | Only In Progress requests can be completed                        |
| BR-M13 | Completion restores the previous equipment state                  |
| BR-M14 | Only one Submitted, Approved or In Progress request per equipment |
| BR-M15 | Employees and managers cannot delete request history              |
| BR-M16 | Direct state changes cannot bypass the workflow                   |
| BR-M17 | Portal users cannot access maintenance requests                   |
| BR-M18 | Done and Rejected are terminal states                             |
| BR-M19 | Equipment with active maintenance cannot be archived              |
| BR-M20 | Equipment quantity cannot be changed during active maintenance    |
| BR-M21 | Maintenance applies to the entire equipment record                |

## 9. Workflow States

| State       | Description                 |
| ----------- | --------------------------- |
| draft       | Yêu cầu đang được soạn thảo |
| submitted   | Yêu cầu đang chờ phê duyệt  |
| approved    | Yêu cầu đã được phê duyệt   |
| rejected    | Yêu cầu đã bị từ chối       |
| in_progress | Thiết bị đang được bảo trì  |
| done        | Bảo trì đã hoàn thành       |

## 10. State Transitions

| Current State | Action            | Next State  | Actor     |
| ------------- | ----------------- | ----------- | --------- |
| draft         | Submit            | submitted   | Requester |
| submitted     | Approve           | approved    | Manager   |
| submitted     | Reject            | rejected    | Manager   |
| approved      | Start Maintenance | in_progress | Manager   |
| in_progress   | Complete          | done        | Manager   |

All other transitions are prohibited.

## 11. Access Control

| Permission                     | Employee | Manager | Portal |
| ------------------------------ | -------- | ------- | ------ |
| Create request                 | Yes      | Yes     | No     |
| Read own request               | Yes      | Yes     | No     |
| Read all requests              | No       | Yes     | No     |
| Edit own draft content         | Yes      | Yes     | No     |
| Submit own request             | Yes      | Yes     | No     |
| Approve another user's request | No       | Yes     | No     |
| Reject request                 | No       | Yes     | No     |
| Start maintenance              | No       | Yes     | No     |
| Complete maintenance           | No       | Yes     | No     |
| Delete request                 | No       | No      | No     |

## 12. Acceptance Criteria

- Module can be installed on Odoo 19.
- Maintenance requests receive unique codes.
- Valid state transitions work correctly.
- Invalid state transitions are rejected.
- Unauthorized users cannot approve requests.
- Managers cannot approve their own requests.
- Concurrent active requests for the same equipment
  are prevented.
- Equipment status is synchronized with the workflow.
- Direct writes cannot bypass business rules.
- Portal users cannot access maintenance records.
- Existing Lab Equipment and Sales functions remain valid.
- Manual and automated tests pass.
- Module upgrade preserves existing data.

## 13. Assumptions and Constraints

- The lab operates in a single-company environment.
- Maintenance Manager is a dedicated security role,
  not necessarily an Odoo system administrator.
- At least two authorized users are needed to test
  approval with separation of duties.
- Submitted, Approved and In Progress are active requests.
- Draft requests do not reserve equipment for maintenance.
- Existing equipment already in Maintenance requires
  explicit reconciliation before entering the new workflow.
- Normal users cannot bypass the maintenance workflow
  through the existing equipment status buttons.
- Trusted system administrators and database administrators
  are outside the normal business-user security boundary.

## 14. Approval

Document Status: Draft

The requirements must be reviewed before implementation.
