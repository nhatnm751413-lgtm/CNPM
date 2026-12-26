# Xác minh Bảo mật, Phân quyền và Vòng đời Tài liệu (`DOC-MF-04` & `DOC-MF-05`)

- **Task Jira:** `KAN-37`
- **Branch làm việc:** `chuong/g0-security-validation`
- **Người phụ trách:** Võ Nguyễn Anh Chương
- **Nền tảng:** Odoo 19.0 Community (PostgreSQL 15, Docker Compose)
- **Add-on:** `erp_documents_student` (`depends: base, mail`)
- **Phạm vi Main Flow:** `DOC-MF-04` (Chia sẻ, tìm kiếm và truy cập theo quyền) và `DOC-MF-05` (Lưu trữ, thu hồi quyền và xóa tài liệu)
- **Phạm vi AI liên quan:** Cả `DOC-AI-01` (phân loại & đề xuất thư mục) và `DOC-AI-02` (trích xuất metadata) đều thuộc phạm vi bắt buộc cuối cùng.
- **Trạng thái:** G0 Security & Lifecycle Validation — **Chưa triển khai mã nguồn chính thức** khi chưa qua cổng duyệt G0.
- **Tài liệu đối chiếu:** `SRS.md`, `MAIN_FLOWS.md`, `G0_TECHNICAL_DESIGN.md`, `AI_REQUIREMENTS.md`.

---

## 1. Phân loại trạng thái chính sách (Đã chốt vs Chờ duyệt / Cần xác minh)

| Hạng mục | Trạng thái | Chi tiết / Ghi chú |
| --- | :---: | --- |
| Phân quyền kiểm tra phía server (ACL + Record Rule + Validator) | **Đã chốt (Nguyên tắc bắt buộc)** | Không dựa vào việc ẩn nút trên giao diện; cấm dùng `access_token` hoặc public attachment làm cơ chế phân quyền nội bộ. |
| Tách biệt quyền xem trước (preview) và tải xuống (download) | **Đã chốt** | Có quyền xem bản Markdown preview không mặc nhiên có quyền tải file gốc (`can_download`). |
| Cô lập phạm vi công ty (`company_id`) | **Đã chốt** | Cấm quan hệ chéo công ty; các model con kế thừa/ràng buộc cùng `company_id` với tài liệu/thư mục gốc. |
| Nguyên tắc Human-in-the-Loop cho AI | **Đã chốt** | AI chạy local 100%; không tự di chuyển tài liệu, không tự sửa ACL, không tự ghi đè metadata đã xác nhận. |
| Vô hiệu hóa nguồn dữ liệu khi thu hồi/lưu trữ/xóa | **Đã chốt (Nguyên tắc)** | Thu hồi quyền tại hồ sơ gốc ngay lập tức; job retry hoặc dọn chỉ mục trễ không được làm lộ hoặc hồi sinh tài liệu. |
| Cơ chế `erp.document.access` (1 scope: `folder_id` hoặc `document_id`) | **Đề xuất G0 — Chờ kiểm thử ORM** | Cần chạy test positive/negative thực tế với Record Rules trên Odoo 19 Community. |
| Hành vi route native tải `ir.attachment` (`/web/content/...`) | **Chờ xác minh runtime** | Phối hợp **Nhật (`KAN-35`)** kiểm thử thực tế trên database sạch để xác nhận có lỗ hổng bypass hay không. |
| Kế thừa quyền khi di chuyển thư mục/tài liệu | **Chờ phối hợp chốt** | Phối hợp **Hưng (`KAN-34`)** thống nhất chính sách kế thừa, xử lý xung đột giữa folder grant và document grant. |
| Thời hạn giữ trong Thùng rác (30 ngày) & bảng retention theo loại tài liệu | **Chờ duyệt G0** | 30 ngày chỉ là thông số thử nghiệm đề xuất; chưa được bật tự động xóa vĩnh viễn (auto-purge disabled). |
| Tách riêng hay gộp nhóm `group_document_retention_officer` | **Chờ duyệt G0** | Tạm thiết kế thành group riêng; cần nhóm trưởng xác nhận khi gán user thực tế. |
| Định dạng MIME, giới hạn 20 MiB, 100 trang AI input | **Đề xuất G0 — Chờ duyệt** | Dùng cho cấu hình phát triển; cần kiểm chứng với **Nhật (`KAN-35`)** và **Sơn (`KAN-38`)**. |
| Danh sách dữ liệu audit được giữ lại sau permanent purge | **Chờ duyệt G0** | Giữ bản ghi `erp.document.audit.log` tối thiểu, không chứa nội dung file gốc, mật khẩu, token. |

---

## 2. Ánh xạ Actor và Nhóm quyền kỹ thuật (Odoo 19)

| SRS Actor | Security Group XML ID (`erp_documents_student.*`) | Vai trò kỹ thuật | Phạm vi thực tế |
| --- | --- | --- | --- |
| **End-User** | `group_document_user` | Quyền truy cập cơ bản phân hệ Documents | Chỉ mở menu; không thấy dữ liệu nếu chưa có `erp.document.access`. |
| **End-User (Reader)** | `group_document_reader` | Đọc, tìm kiếm, xem Markdown preview | Bị giới hạn bởi `erp.document.access` (`role='reader'`) và `company_id`. |
| **End-User (Contributor)** | `group_document_contributor` | Tải lên, tạo phiên bản, gửi yêu cầu AI | Bị giới hạn trong folder/document có `role='contributor'`. |
| **End-User (Manager)** | `group_document_manager` | Quản lý thư mục, chia sẻ, thu hồi, lưu trữ/thùng rác | Bị giới hạn trong folder/document có `role='manager'` hoặc là `owner_id`. |
| **Reviewer** | `group_document_reviewer` | Duyệt/sửa/từ chối đề xuất `DOC-AI-01` & `DOC-AI-02` | Không tự động có quyền xem toàn bộ tài liệu; vẫn phải có grant trên tài nguyên. |
| **Retention Officer** | `group_document_retention_officer` | Lưu trữ, đưa vào thùng rác, khôi phục, đề nghị/xóa vĩnh viễn | Thao tác lifecycle có audit log; chỉ purge khi đủ điều kiện retention. |
| **Administrator** | `group_document_admin` | Cấu hình hệ thống, giám sát `erp.document.job` | **Không** mặc nhiên vượt qua kiểm tra ACL/Record Rule nghiệp vụ của tài liệu. |
| **Local AI Service** | *(Internal service identity — HTTP allowlist)* | Suy luận `POST /v1/classify`, `POST /v1/extract` | Không có quyền truy cập trực tiếp database Odoo; không có port public. |

> **Lưu ý:** Một người dùng có thể thuộc nhiều group đồng thời (ví dụ vừa là `Manager` vừa là `Reviewer`). Group quyết định **năng lực thao tác**, còn `erp.document.access` quyết định **phạm vi dữ liệu thực tế**.

---

## 3. Ma trận phân quyền đầy đủ theo từng Actor & Thao tác

**Ký hiệu:** `✅ Scoped` (được phép trong phạm vi tài nguyên/công ty) | `⚠️ Conditional` (cần thêm điều kiện cụ thể) | `❌ No` (từ chối)

| Thao tác nghiệp vụ | Reader | Contributor | Manager | Reviewer | Retention Officer | Admin (cấu hình) |
| --- | :---: | :---: | :---: | :---: | :---: | :---: |
| Tìm kiếm & xem danh sách (theo ACL) | ✅ Scoped | ✅ Scoped | ✅ Scoped | ✅ Scoped | ✅ Scoped | ❌ *(trừ khi có grant)* |
| Xem bản xem trước (Markdown preview) | ✅ Scoped | ✅ Scoped | ✅ Scoped | ✅ Scoped | ✅ Scoped | ❌ *(trừ khi có grant)* |
| Tải xuống tệp gốc (`ir.attachment`) | ⚠️ *(phải có `can_download=True`)* | ✅ Scoped *(trong phạm vi quyền hợp lệ theo G0)* | ✅ Scoped *(trong phạm vi quyền hợp lệ theo G0)* | ❌ *(không mặc nhiên từ quyền review; chỉ tải khi được cấp thêm quyền phù hợp)* | ⚠️ *(chỉ trong phạm vi nghiệp vụ retention được phép)* | ❌ *(trừ khi có grant)* |
| Tạo / đổi tên / di chuyển thư mục | ❌ | ❌ | ✅ Scoped *(check nguồn + đích)* | ❌ | ❌ | ❌ |
| Tải lên tài liệu mới | ❌ | ✅ Scoped | ✅ Scoped | ❌ | ❌ | ❌ |
| Tạo phiên bản mới (`erp.document.version`) | ❌ | ✅ Scoped | ✅ Scoped | ❌ | ❌ | ❌ |
| Chỉnh sửa metadata đã xác nhận | ❌ | ⚠️ *(khi chưa khóa/theo quyền ghi)* | ✅ Scoped | ⚠️ *(khi áp dụng đề xuất đã duyệt)* | ❌ | ❌ |
| Chia sẻ / cấp & thu hồi quyền (`erp.document.access`) | ❌ | ❌ | ✅ Scoped *(không vượt thẩm quyền)* | ❌ | ❌ | ❌ |
| Gửi yêu cầu AI (`DOC-AI-01` / `DOC-AI-02`) | ❌ | ✅ Scoped | ✅ Scoped | ❌ | ❌ | ❌ |
| Duyệt / sửa / từ chối đề xuất AI | ❌ | ❌ | ❌ | ✅ Scoped | ❌ | ❌ |
| Áp dụng kết quả AI (di chuyển / ghi metadata) | ❌ | ❌ | ⚠️ *(khi kiêm quyền duyệt hoặc đã có Reviewer duyệt)* | ⚠️ *(phải có thêm quyền ghi/move đích)* | ❌ | ❌ |
| Lưu trữ (`archived`) / Đưa vào thùng rác (`trashed`) | ❌ | ❌ | ✅ Scoped | ❌ | ✅ Scoped | ❌ |
| Khôi phục (`trashed`/`archived` → `active`) | ❌ | ❌ | ⚠️ *(trong hạn & còn quyền)* | ❌ | ✅ Scoped | ❌ |
| Xóa vĩnh viễn (Permanent purge) | ❌ | ❌ | ❌ *(chỉ đề nghị)* | ❌ | ⚠️ *(hết hạn, không hold, không ràng buộc)* | ❌ |
| Xem audit log hệ thống / cấu hình `ir.cron` | ❌ | ❌ | ❌ | ❌ | ⚠️ *(audit lifecycle)* | ✅ |

> **Chính sách tải xuống (đồng nhất mục 7.3 `G0_TECHNICAL_DESIGN.md`):** Mọi yêu cầu tải xuống đều phải kiểm tra `company_id`, phạm vi tài nguyên và trạng thái vòng đời. Không tự ý thay đổi chính sách tải xuống chung khi chưa thống nhất với nhóm trưởng.

**Quy tắc giải quyết xung đột quyền (`erp.document.access`):**
1. Mỗi bản ghi `erp.document.access` chỉ chọn đúng **1** phạm vi: `folder_id` **hoặc** `document_id` (unique theo `user_id` + scope).
2. Chỉ bản ghi có `state = 'active'` và (`expires_at` rỗng **hoặc** `expires_at > now`) mới có hiệu lực. Bản ghi `revoked` hoặc `expired` không cấp bất kỳ quyền nào.
3. Quyền trên tài liệu là hợp lệ theo nguyên tắc `company_id` khớp và quyền hiệu lực cao nhất trong các grant đang active (folder cha → folder con → document grant).
4. **Di chuyển tài liệu/thư mục:** Không được âm thầm mở rộng quyền truy cập (ví dụ chuyển tài liệu mật vào thư mục có chia sẻ rộng phải cảnh báo/chặn và yêu cầu người có quyền xác nhận, ghi audit log). *(Chốt chi tiết kế thừa với Hưng — `KAN-34`.)*

---

## 4. Xác minh cơ chế ACL và Record Rule của Odoo 19

### 4.1. ACL (`security/ir.model.access.csv`)

| Model | Group cơ bản (`group_document_user`) | `reader` | `contributor` | `manager` | `reviewer` | `retention_officer` | `admin` |
| --- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `erp.document.folder` | 0,0,0,0 | R | R | R,W,C | R | R | R *(giám sát)* |
| `erp.document` | 0,0,0,0 | R | R,W,C | R,W,C | R | R,W | R *(giám sát)* |
| `erp.document.version` | 0,0,0,0 | R | R,W,C | R,W,C | R | R | R *(giám sát)* |
| `erp.document.access` | 0,0,0,0 | R *(own)* | R *(own)* | R,W,C | R *(own)* | R | R *(giám sát)* |
| `erp.document.job` | 0,0,0,0 | 0 | R,C *(own)* | R,C *(scoped)* | R | R,C *(cleanup)* | R,W |
| `erp.document.ai.proposal` | 0,0,0,0 | 0 | R,C *(scoped)* | R,C *(scoped)* | R,W | R | R |
| `erp.document.metadata` | 0,0,0,0 | R | R,W *(scoped)* | R,W *(scoped)* | R,W *(apply)* | R | R |
| `erp.document.metadata.schema` | 0,0,0,0 | R | R | R | R | R | R,W,C,D |
| `erp.document.audit.log` | 0,0,0,0 | 0 | 0 | R *(scoped)* | 0 | R *(lifecycle)* | R *(no W/D)* |

*(Ghi chú: Không cấp quyền `unlink` (Delete) trực tiếp trên `erp.document`, `erp.document.version`, `erp.document.audit.log` qua ACL thông thường để ngăn xóa bỏ lịch sử qua RPC.)*

### 4.2. Record Rules (`security/record_rules.xml`) — Nguyên tắc thiết kế

1. **Multi-company rule (global rule, áp dụng mọi group):**
   - `['|', ('company_id', '=', False), ('company_id', 'in', company_ids)]` — bắt buộc dùng `company_id` stored/related trên `erp.document.folder`, `erp.document`, `erp.document.version`, `erp.document.access`, `erp.document.job`, `erp.document.ai.proposal`, `erp.document.metadata`, `erp.document.audit.log`.
   - Với các model nghiệp vụ (trừ `metadata.schema` dùng chung), không cho phép `company_id = False`.
2. **Resource-scoped rule cho `erp.document` và `erp.document.folder`:**
   - Chỉ trả về bản ghi khi người dùng là `owner_id` **hoặc** tồn tại bản ghi `erp.document.access` có `state = 'active'`, chưa hết hạn (`expires_at`), khớp `user_id = user.id` và khớp `document_id` hoặc `folder_id` (kể cả folder cha theo `parent_path`).
   - Lọc riêng trạng thái `state = 'active'` đối với Reader/Contributor; chỉ Manager và Retention Officer mới nhìn thấy bản ghi `archived` / `trashed` trong phạm vi quyền.
3. **Rule chống leo thang qua `sudo()` và direct RPC:**
   - Không dùng `sudo()` tràn lan để đọc/ghi dữ liệu người dùng. Khi bắt buộc dùng `sudo()` trong tác vụ nền (`ir.cron`), phải kiểm tra lại `requester_id`, `company_id` và quyền hiện hành trước khi thực thi.
   - Các controller tải xuống, preview, export và các method action (`action_share`, `action_revoke`, `action_archive`, `action_trash`, `action_restore`, `action_purge`, `action_apply_ai`) đều phải xác minh quyền phía server và trả `AccessError` / `403` nếu không hợp lệ.
4. **Rủi ro Record Rule cần kiểm thử ở G0:**
   - Hiệu năng domain tìm kiếm theo `parent_path` khi cây thư mục sâu.
   - Khả năng lộ tên tài liệu thông qua `name_search`, bộ lọc nhóm (group by), export CSV/XLSX hoặc thông báo lỗi (`AccessError` không được in tên/metadata của tài liệu ngoài quyền).
5. **Kiểm soát thao tác ghi trực tiếp qua ORM `write()` (chống bypass `action_*`):**
   - Không chỉ kiểm tra quyền trong các nút bấm hoặc phương thức `action_*`; mọi model có quyền `write` phải ghi đè (override) phương thức `write()` (và `create()` khi cần) để chặn thay đổi trực tiếp qua RPC đối với các trường nhạy cảm:
     - **`state`** (`erp.document`, `erp.document.access`, `erp.document.job`, `erp.document.ai.proposal`): Chỉ được chuyển trạng thái thông qua các method nghiệp vụ hợp lệ (`action_archive`, `action_trash`, `action_restore`, `action_revoke`, `action_apply_ai`...) kèm kiểm tra quyền, điều kiện chuyển trạng thái và `revision`.
     - **`current_version_id`** (`erp.document`): Chỉ được cập nhật bởi luồng kích hoạt phiên bản nguyên tử sau khi parse thành công; chặn hoàn toàn người dùng tự ghi đè qua RPC.
     - **`retention_hold`** (`erp.document`): Chỉ `group_document_retention_officer` (hoặc role được duyệt ở G0) mới được bật/tắt thông qua thao tác có ghi `erp.document.audit.log`.
     - **`role`** và **`can_download`** (`erp.document.access`): Chỉ `Manager` có thẩm quyền trên tài nguyên đó mới được thay đổi, và không được cấp quyền vượt quá quyền hiệu lực mà mình đang nắm giữ.
   - Mọi thao tác ghi trái phép qua RPC phải ném `AccessError` / `ValidationError` và giữ nguyên dữ liệu cũ.
6. **Kiểm soát quyền trên các model con theo tài liệu gốc:**
   - Các model con gồm **`erp.document.version`**, **`erp.document.metadata`**, **`erp.document.job`** và **`erp.document.ai.proposal`** không chỉ dựa vào ACL cấp model mà phải áp dụng **Record Rule và kiểm tra quyền trong `read()`/`create()`/`write()`/`unlink()`** dựa trên quyền hiệu lực, `company_id` và `state` của tài liệu gốc (`document_id`).
   - Người dùng không có quyền trên tài liệu gốc sẽ bị chặn truy cập trực tiếp vào phiên bản, metadata, job hoặc đề xuất AI tương ứng qua RPC.

---

## 5. Xác minh nguy cơ truy cập tệp gốc (`ir.attachment`) trái quyền

Trong Odoo 19 Community, `ir.attachment` là model gốc dùng chung cho toàn hệ thống và có sẵn các route tải file native (`/web/content/<id>`, `/web/content/<id>/<filename>`, `/web/image/...`).

| Nguy cơ | Kịch bản tấn công / Lỗi | Biện pháp kiểm soát bắt buộc | Trạng thái xác minh |
| --- | --- | --- | :---: |
| **ATT-01: IDOR qua route native** | Người dùng đổi `<id>` trên URL `/web/content/<id>` để tải tệp gốc của phiên bản khác/người khác. | Gắn `res_model = 'erp.document.version'`, `res_id = version.id`, `public = False` (tắt hoàn toàn `access_token`). Kế thừa kiểm tra quyền `ir.attachment.check()` / `_to_http_stream()` để chặn khi user không có `can_download = True` hoặc tài liệu không ở trạng thái hợp lệ. | **Cần test thực tế** *(phối hợp Nhật — `KAN-35`)* |
| **ATT-02: Lách quyền Preview vs Download** | Người dùng chỉ có quyền xem trước (Markdown) nhưng gọi trực tiếp URL native của `ir.attachment` để tải file gốc. | Chặn hoàn toàn đọc `datas`/`raw` và tải `/web/content` khi `can_download = False`. Preview chỉ render từ trường `markdown_content` đã được sanitize trên `erp.document.version`. | **Cần test thực tế** |
| **ATT-03: Lộ file qua `access_token` / Public attachment** | Sinh `access_token` để chia sẻ nhanh hoặc tạo attachment không gắn `res_model`/`res_id` (orphan). | Cấm dùng `access_token` và `public=True` cho tài liệu nội bộ. Mọi upload lỗi phải rollback để không để lại orphan attachment. | **Đã chốt nguyên tắc** |
| **ATT-04: Tải file phiên bản cũ / tài liệu đã thu hồi hoặc trong thùng rác** | User lưu sẵn link tải từ trước; sau khi bị thu hồi quyền hoặc tài liệu chuyển `archived`/`trashed`, vẫn bấm lại link cũ. | Controller download tùy chỉnh và override route native đều kiểm tra **trạng thái thời gian thực** của `erp.document.access` (`active` & chưa hết hạn) và `erp.document.state` (phải `active` đối với user thường). | **Cần test thực tế** |
| **ATT-05: XSS qua nội dung file** | File tải lên chứa HTML/script độc hại kích hoạt XSS khi render bản xem Markdown preview. | Sanitize toàn bộ HTML/script trước khi render Markdown; ép header `Content-Disposition: attachment` và `X-Content-Type-Options: nosniff` khi tải tệp gốc. | **Đã chốt nguyên tắc** |

**Kiến trúc kiểm soát đề xuất:**
- **Tách 2 đường đọc:**
  1. `Preview`: Chỉ đọc `erp.document.version.markdown_content` (đã sanitize), kiểm tra quyền đọc.
  2. `Download`: Đi qua controller riêng (ví dụ `/documents/version/<int:version_id>/download`), kiểm tra `company_id`, `state`, `erp.document.access` (`can_download=True`), ghi `erp.document.audit.log` rồi mới trả stream tệp gốc.
- Đồng thời phải **override/khóa** quyền đọc trực tiếp `ir.attachment` gắn với `res_model = 'erp.document.version'` để route native `/web/content` không thể vượt rào controller riêng.

---

## 6. Chính sách Vòng đời, Lưu trữ, Thu hồi quyền, Retention và Xóa vĩnh viễn

### 6.1. Máy trạng thái vòng đời (`erp.document.state`)

Các chuyển trạng thái hợp lệ:
- `active` → `archived` *(Manager hoặc Retention Officer)*
- `active` → `trashed` *(Manager hoặc Retention Officer)*
- `archived` → `active` *(Manager trong phạm vi quyền hoặc Retention Officer)*
- `archived` → `trashed` *(Manager hoặc Retention Officer)*
- `trashed` → `active` *(Khôi phục: Manager nếu còn hạn khôi phục, hoặc Retention Officer)*
- `trashed` → **Permanent Purge** *(Chỉ Retention Officer và thỏa đủ 6 điều kiện bên dưới)*

### 6.2. Quy tắc thu hồi quyền (`erp.document.access`)
- Khi Manager thực hiện thu hồi chia sẻ: đổi `state = 'revoked'`, ghi `audit_log` (`before_value`, `after_value`, `reason`, `actor_id`, `event_time`).
- Khi grant hết hạn (`expires_at <= now`): logic kiểm tra quyền từ chối truy cập ngay lập tức (không phụ thuộc vào việc cron cập nhật `state = 'expired'` đã chạy kịp hay chưa).
- **Thu hồi quyền có hiệu lực ngay lập tức** đối với xem danh sách, tìm kiếm, preview, download, URL đã lưu, cache và AI.

### 6.3. Chính sách Retention, Khôi phục và Điều kiện Xóa vĩnh viễn

| Hạng mục | Quy tắc | Trạng thái |
| --- | --- | :---: |
| **Lưu trữ (`archived`)** | Tạm ngưng sử dụng thường ngày; chặn chỉnh sửa/tạo phiên bản mới; vẫn bảo toàn toàn bộ lịch sử phiên bản và tệp gốc. | **Đã chốt** |
| **Thùng rác (`trashed`)** | Ghi nhận `trashed_at`. Chặn truy cập của Reader/Contributor. Cho phép khôi phục trong cửa sổ khôi phục. | **Đã chốt (cơ chế)** |
| **Cửa sổ khôi phục thùng rác** | **30 ngày** kể từ `trashed_at` (giá trị đề xuất cho môi trường đồ án, không phải quy định pháp lý). | **Chờ duyệt G0** |
| **Tự động xóa vĩnh viễn (Auto-purge)** | **Tắt (Disabled)**. Không tự động xóa dữ liệu bằng cron. | **Đã chốt** |
| **Thiếu chính sách retention hoặc đang bật `retention_hold`** | **Chặn tuyệt đối** thao tác xóa vĩnh viễn (hiển thị lý do chặn rõ ràng). | **Đã chốt** |
| **Bảng thời hạn retention theo loại tài liệu** | Ví dụ: hóa đơn, hợp đồng, hồ sơ nhân sự, chứng từ nội bộ... | **Chờ duyệt G0** *(chưa code purge)* |

**6 điều kiện bắt buộc trước khi thực hiện Permanent Purge:**
1. Người thao tác có quyền `group_document_retention_officer` và đúng `company_id`.
2. Tài liệu đang ở trạng thái `trashed` và đã hết cửa sổ khôi phục (mốc đề xuất 30 ngày `[Chốt ở G0]`).
3. Tài liệu có cấu hình `retention_until` hợp lệ và đã quá hạn (`now >= retention_until`).
4. `retention_hold = False`.
5. Không còn liên kết/ràng buộc nghiệp vụ đang hiệu lực từ các phân hệ khác (không dùng cascade delete không kiểm soát).
6. Đã thu hồi toàn bộ `erp.document.access`, hủy/vô hiệu hóa các job & proposal AI liên quan, sau đó lưu lại bản ghi đối soát tối thiểu trong `erp.document.audit.log`.

---

## 7. Vô hiệu hóa nguồn dữ liệu & kết quả AI khi thu hồi quyền / đổi vòng đời

Cả **`DOC-AI-01`** (phân loại & đề xuất thư mục) và **`DOC-AI-02`** (trích xuất metadata) đều phải tuân thủ cơ chế vô hiệu hóa nhất quán sau:

### 7.1. Bốn điểm kiểm tra lại quyền bắt buộc (4-point Revalidation)
Theo `G0_TECHNICAL_DESIGN.md` mục 11.5:
1. **Khi tạo yêu cầu (Request):** Kiểm tra quyền ghi/yêu cầu AI, `company_id`, `state = 'active'`, `version_id` hiện hành, khóa `input_snapshot_hash` và tập `allowed_folders` (chỉ gồm folder user có quyền).
2. **Trước khi worker thực thi (`erp.document.job`):** Kiểm tra lại quyền của `requester_id` và trạng thái tài liệu trước khi gọi `POST /v1/classify` hoặc `POST /v1/extract`. Nếu quyền bị thu hồi hoặc tài liệu không còn `active` → hủy job (`state = 'cancelled'`, `error_code = 'permission_denied'` hoặc `'stale_snapshot'`).
3. **Trước khi lưu kết quả từ Local AI Service:** So khớp `execution_token`, `input_snapshot_hash`, `version_id` và quyền hiện tại. Kết quả trả về muộn sau khi tài liệu bị thu hồi/lưu trữ/đổi phiên bản sẽ bị **từ chối**, không ghi đè đề xuất hợp lệ và không làm sống lại dữ liệu.
4. **Trước khi Reviewer áp dụng đề xuất (`apply`):** Kiểm tra lại đồng thời quyền Reviewer, quyền ghi/move đích, trạng thái `erp.document.state = 'active'` và phiên bản hiện hành khớp với `proposal.version_id`.

### 7.2. Hành vi vô hiệu hóa theo từng sự kiện vòng đời

| Sự kiện trên tài liệu / quyền | Tác động lên `erp.document.ai.proposal` | Tác động lên `erp.document.job` | Tác động lên chỉ mục / tìm kiếm AI |
| --- | --- | --- | --- |
| **Thu hồi quyền (`revoked`) hoặc hết hạn (`expired`)** | Các đề xuất chưa áp dụng gắn với `requester_id` hoặc folder bị thu hồi chuyển sang `expired`. | Hủy (`cancelled`) các job `queued`/`running` liên quan; từ chối kết quả về trễ. | Chặn truy xuất ngay ở lớp kiểm tra quyền gốc (`DOC-MF-04`), không chờ job dọn chỉ mục hoàn tất. |
| **Lưu trữ (`archived`) hoặc Đưa vào thùng rác (`trashed`)** | Chuyển toàn bộ đề xuất chưa áp dụng (`requested`, `queued`, `running`, `proposed`, `abstained`) sang `expired`. | Hủy toàn bộ job AI đang chờ/chạy; chặn retry làm hồi sinh dữ liệu. | Đẩy job `cleanup` nền (bất đồng bộ) để vô hiệu hóa nguồn dữ liệu dẫn xuất; hồ sơ gốc vẫn là lớp chặn chính. |
| **Tạo phiên bản hiện hành mới (`DOC-MF-03`)** | Đề xuất của phiên bản cũ chuyển `expired` (không cho phép apply lên bản mới). | Job của bản cũ nếu trả về muộn bị đánh dấu `stale_snapshot` và bỏ qua. | Giữ liên kết lịch sử giữa kết quả AI đã lưu với đúng `version_id` cũ để truy vết. |
| **Di chuyển thư mục làm thay đổi quyền kế thừa** | Đề xuất `DOC-AI-01` có thư mục đích ngoài phạm vi mới chuyển `expired`. | Hủy job nếu `allowed_folders` trong snapshot không còn hợp lệ. | Cập nhật lại phạm vi tìm kiếm theo vị trí và quyền mới. |

---

## 8. Danh sách ca kiểm thử xác minh theo `DOC-AC-04` và `DOC-AC-05`

### 8.1. Nhóm kiểm thử `DOC-AC-04` (Chia sẻ, tìm kiếm và truy cập theo quyền)

| Mã TC | Mục tiêu kiểm thử | Given / When / Then (Tiêu chí Pass) |
| --- | --- | --- |
| **TC-04-01** | Lọc tìm kiếm & danh sách theo ACL | **Given** User A có quyền tài liệu X, không có quyền tài liệu Y; **When** tìm kiếm theo từ khóa trùng tên Y; **Then** kết quả không trả về Y, không lộ tên hay metadata của Y. |
| **TC-04-02** | Cô lập đa công ty (`company_id`) | **Given** User thuộc Công ty A; **When** cố đọc/tìm hoặc gọi RPC `read()` tài liệu thuộc Công ty B; **Then** bị từ chối (`AccessError`), không lộ dữ liệu. |
| **TC-04-03** | Tách biệt quyền Preview và Download | **Given** Reader có `role='reader'`, `can_download=False`; **When** mở xem trước Markdown thì **Pass**, khi bấm tải file gốc hoặc gọi URL download thì **bị chặn (`403`/`AccessError`)**. |
| **TC-04-04** | Chặn IDOR trên route native `ir.attachment` | **Given** User A không có quyền tài liệu Y (gắn `attachment_id = 999`); **When** truy cập trực tiếp `/web/content/999`; **Then** server từ chối truy cập, không trả file gốc. |
| **TC-04-05** | Cấm dùng `access_token` thay ACL | **Given** attachment gắn `erp.document.version`; **When** kiểm tra thuộc tính và thử truy cập không đăng nhập; **Then** `public=False`, không cấp quyền qua token công khai. |
| **TC-04-06** | Chia sẻ vượt thẩm quyền | **Given** Contributor hoặc Reader; **When** gọi RPC tạo bản ghi `erp.document.access`; **Then** bị từ chối (`AccessError`). |
| **TC-04-07** | Thu hồi quyền có hiệu lực ngay | **Given** User B đang mở URL tải file hợp lệ; **When** Manager đổi `access.state = 'revoked'`; **Then** User B tải lại URL cũ hoặc tìm kiếm đều **bị chặn ngay**. |
| **TC-04-08** | Quyền chia sẻ hết hạn (`expires_at`) | **Given** Grant có `expires_at` ở quá khứ; **When** User truy cập dù cron chưa chạy; **Then** vẫn **bị từ chối**. |
| **TC-04-09** | Export dữ liệu theo phạm vi | **Given** User xuất CSV/XLSX danh sách tài liệu; **When** yêu cầu chứa ID ngoài quyền; **Then** server lọc bỏ hoặc từ chối, không rò rỉ dữ liệu. |
| **TC-04-10** | Ghi nhận audit log khi chia sẻ/thu hồi | **Given** Manager cấp hoặc thu hồi quyền; **Then** sinh bản ghi `erp.document.audit.log` có `actor_id`, `before_value`, `after_value`, `event_time`; user thường không sửa/xóa được log. |
| **TC-04-11** | Ghi trực tiếp trường nhạy cảm qua RPC | **Given** Contributor có quyền ghi tài liệu (`write`); **When** gọi trực tiếp ORM `write()` để đổi `state`, `current_version_id`, `retention_hold` hoặc `role`/`can_download` không qua `action_*`; **Then** server từ chối (`AccessError`/`ValidationError`), dữ liệu giữ nguyên. |
| **TC-04-12** | Manager cấp quyền vượt thẩm quyền | **Given** Manager chỉ có quyền trong phạm vi hạn chế (ví dụ không có quyền quản trị/chia sẻ mức cao hơn hoặc `can_download=False`); **When** cố tạo/sửa `erp.document.access` cấp quyền vượt quá quyền hiện có của mình; **Then** hệ thống chặn thao tác. |
| **TC-04-13** | Thu hồi grant trực tiếp nhưng còn grant kế thừa | **Given** User B có đồng thời grant kế thừa từ thư mục cha (đang `active`) và grant trực tiếp trên tài liệu; **When** Manager thu hồi grant trực tiếp (`revoked`); **Then** hệ thống vẫn tính đúng quyền hiệu lực còn lại từ thư mục cha (không chặn nhầm và cũng không giữ lại quyền riêng đã bị thu hồi). |

### 8.2. Nhóm kiểm thử `DOC-AC-05` (Lưu trữ, thu hồi quyền, vòng đời và xóa tài liệu)

| Mã TC | Mục tiêu kiểm thử | Given / When / Then (Tiêu chí Pass) |
| --- | --- | --- |
| **TC-05-01** | Lưu trữ (`active` → `archived`) | **Given** Tài liệu đang `active`; **When** Manager/Retention Officer lưu trữ; **Then** `state='archived'`, Reader/Contributor không còn thấy/sửa, lịch sử phiên bản vẫn nguyên vẹn. |
| **TC-05-02** | Chặn xóa trực tiếp bằng `unlink` / RPC | **Given** Contributor hoặc Manager; **When** gọi RPC xóa trực tiếp `erp.document` hoặc `erp.document.version`; **Then** bị từ chối theo ACL/validator. |
| **TC-05-03** | Chặn xóa vĩnh viễn khi còn `retention_hold` | **Given** Tài liệu `trashed`, quá 30 ngày nhưng `retention_hold=True`; **When** Retention Officer yêu cầu purge; **Then** bị chặn và hiển thị lý do rõ ràng. |
| **TC-05-04** | Chặn xóa vĩnh viễn khi chưa có/chưa hết hạn retention | **Given** Tài liệu `trashed` nhưng thiếu `retention_until` hoặc `now < retention_until`; **When** yêu cầu purge; **Then** bị chặn. |
| **TC-05-05** | Khôi phục từ thùng rác (`trashed` → `active`) | **Given** Tài liệu `trashed` trong cửa sổ khôi phục; **When** Retention Officer khôi phục; **Then** quay về `active`, giữ nguyên tệp gốc & lịch sử phiên bản, có audit log. |
| **TC-05-06** | Chặn apply AI sau khi thu hồi quyền/lưu trữ | **Given** Proposal `DOC-AI-01` hoặc `DOC-AI-02` đang `proposed`; **When** tài liệu bị thu hồi quyền hoặc `archived`/`trashed`; **Then** proposal chuyển `expired`, không thể apply. |
| **TC-05-07** | Job AI đang chạy khi tài liệu bị vô hiệu hóa | **Given** Job AI ở trạng thái `running`; **When** tài liệu chuyển `trashed` và service AI trả kết quả trễ; **Then** worker từ chối lưu kết quả (`stale_snapshot`/`cancelled`), retry không làm hồi sinh dữ liệu. |
| **TC-05-08** | Vô hiệu hóa dữ liệu khi dọn chỉ mục trễ | **Given** Tài liệu bị thu hồi/xóa nhưng job `cleanup` chưa chạy xong; **When** thực hiện truy vấn từ tìm kiếm/AI; **Then** lớp kiểm tra hồ sơ gốc vẫn chặn không lộ tên và nội dung. |
| **TC-05-09** | Xóa vĩnh viễn hợp lệ khi đủ điều kiện | **Given** Chính sách retention đã được duyệt, tài liệu đang `trashed`, đã quá cửa sổ khôi phục, `now >= retention_until`, `retention_hold=False` và không còn ràng buộc nghiệp vụ; **When** Retention Officer thực hiện xóa vĩnh viễn; **Then** hệ thống thu hồi access, vô hiệu hóa job/proposal AI liên quan, xóa dữ liệu theo chính sách và lưu bản ghi đối soát tối thiểu trong `erp.document.audit.log`. |

---

## 9. Vấn đề mở cần phối hợp trước khi qua cổng G0

- [ ] **Với Nhật (`KAN-35`):** Chạy thực tế bộ test `TC-04-03`, `TC-04-04`, `TC-04-05` trên Odoo 19 Community (Docker) để chốt phương án khóa route native `/web/content` của `ir.attachment`.
- [ ] **Với Hưng (`KAN-34`):** Thống nhất chính sách kế thừa quyền giữa thư mục cha/con và quy tắc xử lý khi di chuyển tài liệu/thư mục sang đích có quyền rộng hơn.
- [ ] **Với Sơn (`KAN-38`):** Chốt cấu trúc sự kiện vô hiệu hóa job/proposal AI và kiểm thử trường hợp thu hồi quyền trong khi `documents-ai` đang suy luận (`DOC-AI-01` và `DOC-AI-02`).
- [ ] **Với Nhóm trưởng / Tuấn (`KAN-36`):** Duyệt bảng thời hạn retention theo loại tài liệu, xác nhận cửa sổ thùng rác 30 ngày, quyết định tách/gộp `group_document_retention_officer` và quy định dữ liệu tối thiểu giữ lại trong `erp.document.audit.log` sau purge.