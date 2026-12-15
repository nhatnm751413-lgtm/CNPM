# SRS — Lab 7: Approval Workflow Nâng Cao (Duyệt yêu cầu mua thiết bị)

## 1. Mục tiêu
Xây dựng luồng phê duyệt yêu cầu mua thiết bị theo trạng thái `Draft -> Submitted -> Approved / Rejected` với kiểm tra quyền phía server, phân tách nhóm người dùng (nhân viên và quản lý), ACL/record rule và kiểm thử tự động.

## 2. Phạm vi theo Lab 7
- Áp dụng đúng yêu cầu Lab 7 (Mục 14.2) và mục "Duyệt yêu cầu mua thiết bị" (Mục 11.3):
  - State machine: `draft` (Draft) -> `submitted` (Submitted) -> `approved` (Approved) / `rejected` (Rejected).
  - Phân nhóm: Nhân viên (User) và Quản lý (Manager).
  - Server-side security: kiểm tra trạng thái hợp lệ và nhóm quyền ngay trên business methods ở server (không dựa vào ẩn/hiện nút trên giao diện, không dùng `sudo()` để bỏ qua phân quyền).
  - Sản phẩm bàn giao: SRS, state diagram, server-side security, automated tests.

## 3. Luồng trạng thái và phân quyền
- **Nhân viên (Equipment User)**:
  - Tạo/sửa yêu cầu ở trạng thái `draft`.
  - Gửi duyệt (`draft` -> `submitted`).
  - Không tự duyệt (`approved`) hoặc từ chối (`rejected`).
- **Quản lý (Equipment Manager)**:
  - Duyệt (`submitted` -> `approved`) hoặc từ chối (`submitted` -> `rejected`).
  - Kiểm tra chuyển trạng thái hợp lệ trên server trước khi cập nhật.
