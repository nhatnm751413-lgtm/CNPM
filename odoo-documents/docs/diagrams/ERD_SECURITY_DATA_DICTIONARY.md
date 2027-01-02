# Từ điển Dữ liệu — ERD Bảo mật, Metadata và Audit Log (`KAN-41`)

- **Task Jira:** `KAN-41`
- **Branch:** `chuong/erd-security`
- **Tài liệu đối chiếu:** `SRS.md`, `MAIN_FLOWS.md`, `G0_TECHNICAL_DESIGN.md`, `MF04_MF05_SECURITY_VALIDATION.md`
- **Sơ đồ đính kèm:**
  - `ERD_SECURITY_METADATA.drawio` / `ERD_SECURITY_METADATA.png`
  - `ACTIVITY_MF04_MF05.drawio` / `ACTIVITY_MF04_MF05.png`

## 1. Xác định quyền truy cập & phạm vi metadata (theo yêu cầu Task)

- **Quyền truy cập tài liệu (`erp.document.access`):**
  - Mỗi bản ghi cấp quyền phải gắn **đúng 1 phạm vi**: `folder_id` (áp dụng kế thừa cho cây thư mục con) **hoặc** `document_id` (áp dụng riêng cho tài liệu).
  - Ràng buộc duy nhất theo `(user_id, folder_id)` hoặc `(user_id, document_id)` và cùng `company_id`.
  - Chỉ bản ghi có `state = 'active'` và chưa quá hạn `expires_at` mới có hiệu lực.
  - Quyền xem trước (`role`) và quyền tải file gốc (`can_download`) được kiểm soát tách biệt.
- **Metadata thuộc về tài liệu hay phiên bản (`erp.document.metadata`):**
  - Metadata **vừa gắn `document_id` (tài liệu gốc)** để tra cứu/phân quyền theo phạm vi tài liệu, **vừa bắt buộc gắn `version_id` (phiên bản nguồn)** để truy vết chính xác giá trị trích xuất đến đúng nội dung và bằng chứng (`source_spans`) của phiên bản đó.
  - Metadata đã xác nhận không bị AI tự động ghi đè.

## 2. Chi tiết thực thể và thuộc tính

### 2.1. `erp.document.access`
| Thuộc tính | Khóa | Kiểu dữ liệu | Mô tả |
| --- | :---: | --- | --- |
| `id` | PK | Integer | Định danh bản ghi cấp quyền |
| `folder_id` | FK | Many2one (`erp.document.folder`) | Phạm vi thư mục (nếu cấp theo thư mục) |
| `document_id` | FK | Many2one (`erp.document`) | Phạm vi tài liệu (nếu cấp theo tài liệu) |
| `user_id` | FK | Many2one (`res.users`) | Người dùng được cấp quyền |
| `role` | — | Selection | `manager`, `contributor`, `reader` |
| `can_download` | — | Boolean | Cho phép tải xuống tệp gốc hay không |
| `granted_by` | FK | Many2one (`res.users`) | Người cấp quyền |
| `expires_at` | — | Datetime | Thời điểm hết hạn (tùy chọn) |
| `state` | — | Selection | `active`, `revoked`, `expired` |

### 2.2. `erp.document.metadata.schema`
| Thuộc tính | Khóa | Kiểu dữ liệu | Mô tả |
| --- | :---: | --- | --- |
| `id` | PK | Integer | Định danh schema |
| `name` | — | Char | Tên schema |
| `code` | — | Char (Unique) | Mã định danh ổn định |
| `doc_type` | — | Selection | Loại tài liệu áp dụng |
| `version` | — | Char | Phiên bản schema |
| `definition` | — | Json | Định nghĩa trường, kiểu dữ liệu, validator |
| `active` | — | Boolean | Trạng thái sử dụng |

### 2.3. `erp.document.metadata`
| Thuộc tính | Khóa | Kiểu dữ liệu | Mô tả |
| --- | :---: | --- | --- |
| `id` | PK | Integer | Định danh bản ghi metadata |
| `document_id` | FK | Many2one (`erp.document`) | Tài liệu gốc |
| `version_id` | FK | Many2one (`erp.document.version`) | Phiên bản nguồn trích xuất |
| `schema_id` | FK | Many2one (`erp.document.metadata.schema`) | Schema áp dụng |
| `proposal_id` | FK | Many2one (`erp.document.ai.proposal`) | Đề xuất AI nguồn (nếu có) |
| `values` | — | Json | Giá trị metadata đã duyệt |
| `source_spans` | — | Json | Vị trí bằng chứng nguồn |
| `confirmed_by` | FK | Many2one (`res.users`) | Người xác nhận |
| `confirmed_at` | — | Datetime | Thời điểm xác nhận |
| `revision` | — | Integer | Số phiên bản kiểm soát xung đột |

### 2.4. `erp.document.audit.log`
| Thuộc tính | Khóa | Kiểu dữ liệu | Mô tả |
| --- | :---: | --- | --- |
| `id` | PK | Integer | Định danh log |
| `actor_id` | FK | Many2one (`res.users`) | Người thực hiện |
| `company_id` | FK | Many2one (`res.company`) | Phạm vi công ty |
| `action` | — | Char | Tên hành động nghiệp vụ |
| `resource_model` | — | Char | Model bị tác động |
| `resource_id` | — | Integer | ID bản ghi bị tác động |
| `before_value` | — | Json | Trạng thái trước thay đổi |
| `after_value` | — | Json | Trạng thái sau thay đổi |
| `reason` | — | Text | Lý do thao tác |
| `event_time` | — | Datetime | Thời điểm ghi nhận |

> **Quy tắc bảo mật log:** Không lưu mật khẩu, token hoặc nội dung tệp gốc trong `audit.log`. Người dùng thường không có quyền sửa hoặc xóa log.

## 3. Tóm tắt quan hệ & Cardinality
- `res.users` `1 ── 0..*` `erp.document.access` (nhận/cấp quyền)
- `erp.document.folder` `1 ── 0..*` `erp.document.access` (grant theo thư mục)
- `erp.document` `1 ── 0..*` `erp.document.access` (grant theo tài liệu)
- `erp.document.folder` `1 ── 0..*` `erp.document` (chứa tài liệu)
- `erp.document` `1 ── 0..*` `erp.document.version` (lịch sử phiên bản)
- `res.users` `1 ── 0..*` `erp.document.audit.log` (thực hiện hành động)
- `erp.document` `1 ── 0..*` `erp.document.metadata` (gắn tài liệu gốc)
- `erp.document.version` `1 ── 0..*` `erp.document.metadata` (gắn phiên bản nguồn)
- `erp.document.metadata.schema` `1 ── 0..*` `erp.document.metadata` (theo schema)
- `res.users` `1 ── 0..*` `erp.document.metadata` (người xác nhận)