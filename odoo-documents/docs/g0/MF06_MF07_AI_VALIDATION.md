# MF06 & MF07 – AI Integration Design Validation

- **Dự án:** Odoo Documents
- **Mã Task Jira:** Kan-38: Xác minh tính khả thi của AI phân loại và trích xuất metadata – Main Flow 06, 07
- **Người phụ trách:** Nguyễn Trọng Sơn
- **Luồng chính:** `DOC-MF-06` (`DOC-AI-01`) & `DOC-MF-07` (`DOC-AI-02`)
- **Yêu cầu chức năng:** `DOC-FR-06`, `DOC-FR-07`
- **Tiêu chí nghiệm thu:** `DOC-AC-06`, `DOC-AC-07`
- **Nền tảng mục tiêu:** Odoo 19.0 Community + PostgreSQL
- **Add-on tùy chỉnh:** `erp_documents_student`
- **Trạng thái:** Bản nháp kiểm định thiết kế (`Design validation draft`) — Chờ duyệt các điều kiện Cổng `G0` *(chưa triển khai mã nguồn nghiệp vụ chính thức)*

---

## 1. Mục tiêu và Phạm vi

Tài liệu này là hồ sơ kiểm định thiết kế độc lập cho **DOC-MF-06** (`DOC-AI-01`) và **DOC-MF-07** (`DOC-AI-02`) nhằm xác minh đầy đủ các điều kiện **Cổng `G0`**, tách biệt với tài liệu yêu cầu trước đó (`AI_REQUIREMENTS.md`).

**Phạm vi bắt buộc cuối cùng (cả hai chức năng):**

- **`DOC-AI-01` (`DOC-MF-06` / `DOC-FR-06` / `DOC-AC-06`):** Phân loại tài liệu và đề xuất thư mục đích trong phạm vi quyền được phép.
- **`DOC-AI-02` (`DOC-MF-07` / `DOC-FR-07` / `DOC-AC-07`):** Trích xuất metadata có cấu trúc theo tối thiểu 3 schema tài liệu đã duyệt.

**Nội dung kiểm định trong tài liệu:**

- Phân tích riêng bài toán, đầu vào và đầu ra của `DOC-AI-01` và `DOC-AI-02`.
- Phối hợp với Hưng chốt taxonomy và danh mục thư mục; phối hợp với Nhật chốt dữ liệu đầu vào sau bước parser.
- Đặc tả tối thiểu 3 schema metadata và đề xuất cấu trúc Request/Response JSON (`request_id`, `idempotency_key`, `input_snapshot_hash`, phiên bản taxonomy/schema/model, checksum checkpoint, `confidence`, `source_spans`, `abstain`, mã lỗi).
- Phân định vai trò **End-User** và **Reviewer**, quy ước kỹ thuật dùng chung và ràng buộc **chạy local 100%** (không gọi API cloud, không tự động sửa ACL/dữ liệu nghiệp vụ).
- Khảo sát tính khả thi dữ liệu, mô hình local, 2 baseline + 2 ablation cho mỗi bài toán, metric đánh giá, checkpoint và tài nguyên.
- Danh sách ca kiểm thử kỳ vọng `DOC-AC-06`, `DOC-AC-07` và báo cáo trung thực các điều kiện `G0` chưa đáp ứng.

**Ngoài phạm vi tài liệu này:** Không bao gồm lập trình nghiệp vụ chính thức, không huấn luyện mô hình trước khi các điều kiện `G0` tương ứng được duyệt, và không định nghĩa thay thiết kế chi tiết của `DOC-MF-01`..`DOC-MF-05`.

---

## 2. Tài liệu tham chiếu

| Tài liệu | Nội dung liên quan | Trạng thái đối chiếu trong bản nháp này |
| :--- | :--- | :--- |
| `SRS.md` | Phạm vi hệ thống, `DOC-FR-06`, `DOC-FR-07` | Chưa đính kèm trong phiên soạn thảo — cần đối chiếu trực tiếp trên GitHub |
| `MAIN_FLOWS.md` | Luồng nghiệp vụ `DOC-MF-01..07` | Chưa đính kèm — cần đối chiếu trực tiếp trên GitHub |
| `G0_TECHNICAL_DESIGN.md` (**Mục 11**) | Cấu trúc Request/Response JSON và thiết kế kỹ thuật chung | Chưa đính kèm — cần đối chiếu từng khóa JSON ở Mục 6 trước khi chốt `G0` |
| `SECURITY_AND_ACCEPTANCE.md` | Ma trận phân quyền, `DOC-AC-01`, `DOC-AC-06`, `DOC-AC-07` | Chưa đính kèm — cần đối chiếu trực tiếp trên GitHub |
| `MF01_FOLDER_VALIDATION.md` (`KAN-34` — Hưng) | Thiết kế `erp.document.folder`, cây minh họa, `TC-04`, `UV-06`, `PD-01`, `PD-02` | Đã đối chiếu trực tiếp |
| `AI_REQUIREMENTS.md` | Tài liệu phân tích yêu cầu cũ | Giữ độc lập, không gộp vào tài liệu này |
| Đặc tả đầu ra Parser (Nhật) | Text/layout, `page`/`token`/`char offsets`, `bbox`, cờ lỗi OCR | Chưa nhận tài liệu — cần phối hợp với Nhật |

---

## 3. Phân tích riêng từng bài toán AI

### 3.1. `DOC-AI-01` (`DOC-MF-06`) — Phân loại tài liệu và đề xuất thư mục

- **Phát biểu bài toán:** Từ bản parse nội dung (text + bố cục nếu có) của một phiên bản tài liệu, phiên bản taxonomy hiện hành và danh sách thư mục hợp lệ theo quyền người dùng tại thời điểm `cutoff`, hệ thống dự đoán loại tài liệu (`predicted_doc_type`, gồm nhãn `unknown`) và xếp hạng danh sách thư mục đích gợi ý (`folder_candidates`).
- **Đầu vào:**
  - Định danh tài liệu & phiên bản: `document_id`, `version_id`, `version_no`, `file_sha256`.
  - Nội dung đã qua parser & làm sạch (`text`, `pages`, thông tin bố cục/`bbox` nếu có, cảnh báo OCR/parse).
  - `taxonomy_version` và danh sách nhãn hợp lệ (gồm `unknown`).
  - `allowed_folders` (`folder_id`, `parent_id`, `parent_path`, `display_path`) đã lọc theo quyền và `company_id` của người gửi yêu cầu tại `cutoff_timestamp`.
  - Thông tin truy vết: `request_id`, `idempotency_key`, `input_snapshot_hash`, `requester_id`.
- **Đầu ra:**
  - `status`: `proposed` | `abstained` | `failed`.
  - `predicted_doc_type` (hoặc `unknown`) và điểm xác suất đã hiệu chuẩn (`doc_type_confidence`).
  - `folder_candidates`: danh sách gợi ý gồm `folder_id`, `display_path`, `confidence`.
  - `source_spans`: các đoạn văn bản làm căn cứ phân loại.
  - `abstained`, `abstain_reason`, `error` (nếu có).
  - Metadata truy vết: `taxonomy_version`, `model_version`, `checkpoint_checksum`, `processed_at`.
- **Hướng mô hình tự học (`RQ-02`):** Fine-tune mô hình phân loại chạy local có ngưỡng từ chối (`reject`/`abstain`); **đề xuất tham khảo** kiến trúc phân tầng *hierarchical classifier* (`doc_type → folder_id`) `[Chốt ở G0]`.
- **Ca khó bắt buộc (`RQ-05`):** Tệp gộp nhiều loại tài liệu; bản scan OCR lỗi; thư mục đích đổi tên; nhầm lẫn hóa đơn – đơn mua hàng; không có quyền thư mục đích. Phải kiểm thử **tổ hợp ≥ 2 ca khó đồng thời**.
- **Ràng buộc nghiệp vụ (`RQ-08`):** Chỉ tạo đề nghị di chuyển có xem trước (preview) và kiểm tra quyền đích; tuyệt đối không tự động di chuyển, chia sẻ hoặc thay đổi ACL.

### 3.2. `DOC-AI-02` (`DOC-MF-07`) — Trích xuất metadata theo schema

- **Phát biểu bài toán:** Từ bản parse giữ nguyên ánh xạ trang/ký tự/token của một phiên bản tài liệu và một JSON Schema đã duyệt (`schema_id`, `schema_version`), hệ thống trích xuất các trường dữ liệu chuẩn hóa kiểu (`typed fields`) — gồm trường bắt buộc, trường lặp dạng bảng/mảng và trường tùy chọn (trả `null` nếu thiếu nguồn) — kèm dẫn chứng và lỗi kiểm tra hợp lệ.
- **Đầu vào:**
  - Định danh tài liệu & phiên bản: `document_id`, `version_id`, `version_no`, `file_sha256`.
  - Nội dung đã parse (PDF/DOCX/Markdown/text) giữ nguyên `page`, `char_start`/`char_end`, `token_start`/`token_end` (và `bbox` nếu có), kèm cảnh báo OCR/mất bảng/mất công thức.
  - `schema_id`, `schema_version` và định nghĩa JSON Schema đã duyệt.
  - Thông tin truy vết: `request_id`, `idempotency_key`, `input_snapshot_hash`, `company_id`, `requester_id`, `cutoff_timestamp`.
- **Đầu ra:**
  - `status`: `proposed` | `abstained` | `failed`.
  - `extracted_fields`: JSON đúng kiểu theo schema, trả `null` cho mọi trường không có bằng chứng trong tài liệu.
  - `provenance`: ánh xạ từng trường/ô bảng tới `page`, `source_spans` và `confidence`.
  - `schema_errors`: danh sách lỗi/cảnh báo từ validator độc lập (thiếu trường bắt buộc, sai kiểu, ngày mơ hồ, lệch số học).
  - `abstained`, `abstain_reason`, `error` (nếu có).
  - Metadata truy vết: `schema_version`, `model_version`, `checkpoint_checksum`, `processed_at`.
- **Hướng mô hình tự học (`RQ-02`):** Fine-tune span/layout extractor hoặc decoder có điều kiện theo schema chạy local, đi kèm **bộ chuẩn hóa kiểu và validator JSON Schema độc lập** `[Chốt ở G0]`.
- **Ca khó bắt buộc (`RQ-05`):** Ngày tháng mơ hồ; nhiều bên ký; bảng lặp nhiều dòng (yêu cầu giữ `row alignment`); trường không tồn tại trong tài liệu (phải trả `null`, không bịa); parser làm mất công thức. Phải kiểm thử **tổ hợp ≥ 2 ca khó đồng thời**.
- **Ràng buộc nghiệp vụ (`RQ-08`):** Chỉ lưu metadata đề xuất/nháp gắn với `version_id`; không sửa tệp gốc, không ghi đè chứng từ gốc và không suy diễn trường thiếu nguồn.

### 3.3. Bảng tổng hợp đối chiếu yêu cầu `RQ-01..10`

| Nhóm RQ | `DOC-AI-01` (Phân loại & đề xuất thư mục) | `DOC-AI-02` (Trích xuất metadata theo schema) |
| :--- | :--- | :--- |
| **RQ-01: Dữ liệu & Nhãn** | Text/layout + taxonomy + `allowed_folders`; ground truth loại tài liệu & folder đích (có `unknown`). | PDF/DOCX/MD đã parse + offsets + ≥ 3 schema đã duyệt; ground truth field/value/span (bắt buộc, lặp, thiếu). |
| **RQ-02: Mô hình tự học** | Fine-tune classifier local + reject/abstain (`hierarchical` là đề xuất `[Chốt ở G0]`). | Fine-tune span/layout extractor hoặc schema-conditioned decoder + validator độc lập. |
| **RQ-03: Quy mô & Split** | Sàn 2.000 đối tượng độc lập (≥ 100/lớp nghiệp vụ; ≥ 30/lớp trong test). Group split theo đối tượng nguồn; báo cáo slice rare/unknown/cold-start. | Sàn 500 tài liệu độc lập, ≥ 20 biến thể layout/schema; test ≥ 100 tài liệu (gồm 5 biến thể chưa thấy). Group split theo tài liệu gốc trước augment/OCR. |
| **RQ-04: Output & Giải thích** | `predicted_doc_type`, `folder_candidates`, `confidence`, `source_spans`, `abstain_reason`, snapshot/cutoff/model/checksum. | Typed JSON, `provenance` (`page`/`span`/`confidence`), `schema_errors`, `abstain_reason`, snapshot/cutoff/model/checksum. |
| **RQ-05: Ca khó bắt buộc** | Nhiều loại/file, scan lỗi, folder đổi tên, nhầm hóa đơn–PO, thiếu quyền đích; test tổ hợp ≥ 2 ca khó. | Ngày mơ hồ, nhiều bên ký, bảng lặp nhiều dòng, trường thiếu, mất công thức; test tổ hợp ≥ 2 ca khó. |
| **RQ-06: Baseline & Ablation** | 2 baseline (`TF-IDF + Linear`, `Keyword/template rules`) + 2 ablation. | 2 baseline (`Regex/template`, `Model nền chưa fine-tune`) + 2 ablation. |
| **RQ-07: Chất lượng định lượng** | Macro-F1 ≥ 0,75; Recall từng lớp ≥ 0,60; ECE ≤ 0,10; cải thiện ≥ 5 điểm % so với baseline mạnh nhất; CI 95%. | Macro field/span F1 ≥ 0,85; bảng nhiều dòng cell F1 ≥ 0,75 (kèm `row alignment`); cải thiện ≥ 5 điểm % so với baseline mạnh nhất; CI 95%. |
| **RQ-08: Gắn nghiệp vụ** | Preview di chuyển & check quyền đích; không tự di chuyển/chia sẻ/đổi ACL. | Lưu metadata nháp theo `version_id`; không sửa tệp gốc, không suy diễn trường thiếu. |
| **RQ-09: Vận hành nội bộ** | Local 100%, hàng đợi bất đồng bộ, `idempotency_key`, retry/timeout/failed, model registry/checksum, hết hiệu lực đề xuất cũ khi đổi nguồn/ACL. | Tương tự `DOC-AI-01` + kiểm soát phiên bản `schema_version`. |
| **RQ-10: Nghiệm thu** | ≥ 30 ca kiểm tra tích hợp (`SYS-05`), phân tích ≥ 20 lỗi thực tế, test độc lập, tái lập từ checkout sạch, qua đủ `G0–G4`. | ≥ 30 ca kiểm tra tích hợp (`SYS-05`), phân tích ≥ 20 lỗi thực tế, test độc lập, tái lập từ checkout sạch, qua đủ `G0–G4`. |

---

## 4. Phối hợp với Hưng — Taxonomy và Danh mục Thư mục (`KAN-34`)

Trong `MF01_FOLDER_VALIDATION.md` (`KAN-34`), Hưng đề xuất model `erp.document.folder` với `_parent_name='parent_id'`, `_parent_store=True`, `parent_path` có index, `parent_id` dùng `ondelete='restrict'` và `check_company=True`, `_check_company_auto=True`, `company_id`, `owner_id`, `child_ids`, `document_ids`, `active`. Cây thư mục của Hưng chỉ là **ví dụ minh họa**, chưa phải taxonomy chính thức (`UV-06`).

### 4.1. 5 nội dung bắt buộc chốt giữa Sơn và Hưng (khớp Mục 9 `MF01_FOLDER_VALIDATION.md`)

1. **Danh mục & phân cấp thư mục chính thức:** Hợp nhất cây minh họa (`Finance/{Invoices, Financial Reports}`, `Human Resources/{Employee Records, Recruitment}`, `Contracts/{Supplier Contracts, Customer Contracts}`, `Projects/{Project A, Project B}`) với nhu cầu thực tế của `DOC-AI-01` và 3 schema `DOC-AI-02` (đặc biệt bổ sung hoặc thống nhất vị trí cho `purchase_order`, `delivery_note`, `payment_voucher`, `internal_memo`).
2. **Ánh xạ `doc_type → folder_id`:** Xác định lớp nào ánh xạ 1–1 và lớp nào tách 1–N (ví dụ `contract` tách `Supplier Contracts` / `Customer Contracts`).
3. **Định danh thư mục ổn định:** AI chỉ bám `folder_id` (và `parent_path` nếu Odoo 19.0 xác minh sinh ổn định — `UV-02`); đổi tên thư mục không được làm gãy ánh xạ đề xuất.
4. **Xử lý `unknown`/mơ hồ & chính sách `company_id`:** Chốt tài liệu `unknown` giữ nguyên thư mục hiện tại hay đưa vào thư mục chờ (Inbox); chốt chính sách cho phép hay cấm thư mục dùng chung (`company_id` để trống).
5. **Giới hạn phạm vi gợi ý theo ACL:** AI chỉ được gợi ý trong tập `allowed_folders` đã lọc theo quyền và `company_id`; tuyệt đối không làm lộ tên hoặc ID thư mục ngoài quyền (`TC-04`).

### 4.2. Taxonomy đề xuất (`taxonomy_version: v1.0-draft` — `[Chốt với Hưng ở G0]`)

- **Định dạng dự kiến hỗ trợ:** `.pdf` (text-based và scan qua OCR local), `.docx`, `.md`, `.txt`.

| Mã nhãn (`doc_type`) | Tên tiếng Việt | Thư mục đích đề xuất | Đối chiếu cây minh họa của Hưng (`KAN-34`) | Liên kết `DOC-AI-02` |
| :--- | :--- | :--- | :--- | :--- |
| `invoice` | Hóa đơn | `Finance/Invoices` | Khớp trực tiếp | **Schema 1 (Bắt buộc)** |
| `purchase_order` | Đơn mua hàng (PO) | `Purchasing/Orders` *(cần chốt vị trí)* | Chưa có trong cây minh họa | **Schema 2 (Bắt buộc)** |
| `contract` | Hợp đồng | `Contracts` *(tách `Supplier`/`Customer` nếu đủ mẫu)* | Khớp nhóm `Contracts` | **Schema 3 (Bắt buộc)** |
| `delivery_note` | Phiếu giao / Bàn giao | `Operations/Delivery` *(cần chốt)* | Chưa có trong cây minh họa | Giai đoạn sau |
| `payment_voucher` | Chứng từ thanh toán | `Finance/Payments` *(cần chốt)* | Chưa có trong cây minh họa (`Financial Reports` là nhóm khác) | Giai đoạn sau |
| `hr_record` | Hồ sơ nhân sự | `Human Resources/Employee Records` *(tách `Recruitment` nếu đủ mẫu)* | Khớp nhóm `Human Resources` | Giai đoạn sau |
| `internal_memo` | Tài liệu nội bộ / Dự án | `Projects` hoặc `Internal/General` *(cần chốt)* | Có nhánh `Projects` | Giai đoạn sau |
| `unknown` | Không xác định | *(Không đề xuất thư mục)* | Cần chốt cơ chế Inbox/giữ nguyên | Không áp schema |

> **Lưu ý:** Nếu tách nhánh sâu (như tách riêng `Supplier Contracts` / `Customer Contracts`), mỗi lớp nghiệp vụ phải bảo đảm sàn dữ liệu `≥ 100` mẫu độc lập (`≥ 30` mẫu test theo `RQ-03`).

---

## 5. Đặc tả tối thiểu 3 Schema Metadata (`DOC-AI-02`)

Ba schema dưới đây ở trạng thái **`v1.0-draft` `[Chốt ở G0]`**, đều bao gồm **trường bắt buộc**, **trường lặp dạng bảng/mảng**, và **trường tùy chọn/có thể `null`**. Mọi trường không có bằng chứng trong tài liệu phải trả `null` kèm cảnh báo ở `schema_errors` khi cần.

### 5.1. Schema 1: `invoice` (`schema_version: 1.0-draft`) — Hóa đơn

| Nhóm | Trường | Kiểu | Quy tắc / Kiểm tra (`validator`) |
| :--- | :--- | :--- | :--- |
| Bắt buộc | `invoice_number` | `string` | Không rỗng; giữ nguyên chuỗi số hiệu gốc. |
| Bắt buộc | `issue_date` | `string` (`YYYY-MM-DD`) | Ngày mơ hồ (`dd/mm` vs `mm/dd`) → gắn `ambiguous_date`. |
| Bắt buộc | `seller_name` | `string` | Tên đơn vị bán hàng. |
| Bắt buộc | `seller_tax_id` | `string\|null` | Bắt buộc nếu có nguồn; khuyết/mờ → `null` + `missing_required`. |
| Bắt buộc | `currency` | `string` (ISO 4217) | Không suy diễn nếu tài liệu không nêu ký hiệu/đơn vị tiền tệ. |
| Bắt buộc | `total_amount` | `number` | `>= 0`; đối chiếu `subtotal_amount + vat_amount` (chốt ngưỡng làm tròn ở `G0`). |
| Lặp (bảng) | `line_items[]` | `array<object>` | `description` (`string`), `quantity` (`number`), `unit` (`string\|null`), `unit_price` (`number`), `tax_rate` (`number\|null`), `line_total` (`number`). Giữ đúng `row alignment`. |
| Tùy chọn | `invoice_series`, `buyer_name`, `buyer_tax_id`, `subtotal_amount`, `vat_amount`, `payment_method`, `due_date`, `po_reference` | `string\|number\|null` | Không tồn tại trong tài liệu → `null`. |

### 5.2. Schema 2: `purchase_order` (`schema_version: 1.0-draft`) — Đơn mua hàng

| Nhóm | Trường | Kiểu | Quy tắc / Kiểm tra (`validator`) |
| :--- | :--- | :--- | :--- |
| Bắt buộc | `po_number` | `string` | Mã đơn đặt hàng. |
| Bắt buộc | `order_date` | `string` (`YYYY-MM-DD`) | Kiểm ngày mơ hồ như Schema 1. |
| Bắt buộc | `buyer_name` | `string` | Bên mua / đặt hàng. |
| Bắt buộc | `supplier_name` | `string` | Nhà cung cấp. |
| Bắt buộc | `currency` | `string` (ISO 4217) | Đơn vị tiền tệ ghi trên đơn hàng. |
| Bắt buộc | `total_amount` | `number` | `>= 0`; kiểm đối chiếu tổng `items[].line_total` (kèm thuế/chiết khấu nếu có). |
| Lặp (bảng) | `items[]` | `array<object>` | `item_code` (`string\|null`), `description` (`string`), `quantity` (`number > 0`), `unit` (`string\|null`), `unit_price` (`number`), `line_total` (`number`), `requested_delivery_date` (`string\|null`). |
| Tùy chọn | `buyer_tax_id`, `supplier_tax_id`, `expected_delivery_date`, `delivery_address`, `payment_terms`, `contract_reference`, `notes` | `string\|null` | Nếu có `expected_delivery_date` → kiểm `>= order_date`. |

### 5.3. Schema 3: `contract` (`schema_version: 1.0-draft`) — Hợp đồng

| Nhóm | Trường | Kiểu | Quy tắc / Kiểm tra (`validator`) |
| :--- | :--- | :--- | :--- |
| Bắt buộc | `contract_number` | `string` | Số hiệu hợp đồng. |
| Bắt buộc | `contract_type` | `string` | `service` \| `supply` \| `employment` \| `nda` \| `other`. |
| Bắt buộc | `effective_date` | `string` (`YYYY-MM-DD`) | Ngày hiệu lực (phân biệt với `signed_date`). |
| Bắt buộc | `subject` | `string` | Phạm vi / đối tượng chính. |
| Bắt buộc + Lặp | `parties[]` | `array<object>` | ≥ 2 bên (hỗ trợ nhiều bên ký): `role` (`party_a`\|`party_b`\|`party_c`\|`other`), `legal_name`, `tax_id_or_id_no` (`string\|null`), `representative_name` (`string\|null`), `representative_title` (`string\|null`). |
| Lặp (tùy chọn) | `payment_milestones[]` | `array<object>` | `milestone_name`, `due_date` (`string\|null`), `amount` (`number\|null`), `percentage` (`number\|null`). Nếu điền đủ tỷ lệ → kiểm tổng = `100%`. |
| Tùy chọn | `signed_date`, `expiration_date`, `contract_value`, `currency`, `governing_law`, `renewal_terms`, `termination_notice_days` | `string\|number\|null` | Nếu có `expiration_date` → kiểm `>= effective_date`. |

---

## 6. Giao diện Tích hợp, Request/Response JSON và Phối hợp với Nhật

> **Cần xác minh đối chiếu:** Các khóa JSON và mã lỗi bên dưới là bản đề xuất; bắt buộc đối chiếu khớp từng trường với **Mục 11 trong `G0_TECHNICAL_DESIGN.md`** trên GitHub trước khi đóng `G0`.

### 6.1. Request JSON (`Documents → AI`)

```json
{
  "request_id": "req-20261227-0001",
  "idempotency_key": "doc:102:ver:3:task:DOC-AI-01:tax:v1.0:snap:a9f3c1e7",
  "task_type": "DOC-AI-01",
  "input_snapshot_hash": "sha256:a9f3c1e7...",
  "cutoff_timestamp": "2026-12-27T07:00:00Z",
  "context": {
    "document_id": 102,
    "version_id": 305,
    "version_no": 3,
    "file_sha256": "sha256:55bc89...",
    "company_id": 1,
    "requester_id": 42,
    "requester_role": "end_user"
  },
  "parsed_input": {
    "parser_version": "pending-coordination-with-nhat",
    "source_format": "pdf",
    "is_ocr": false,
    "ocr_quality_score": null,
    "warnings": [],
    "pages": [
      {
        "page": 1,
        "text": "HÓA ĐƠN GIÁ TRỊ GIA TĂNG...",
        "tokens": [
          { "idx": 0, "text": "HÓA", "char_start": 0, "char_end": 3, "bbox": null }
        ]
      }
    ]
  },
  "task_params": {
    "taxonomy_version": "v1.0-draft",
    "allowed_doc_types": ["invoice", "purchase_order", "contract", "delivery_note", "payment_voucher", "hr_record", "internal_memo", "unknown"],
    "allowed_folders": [
      { "folder_id": 12, "parent_id": 4, "parent_path": "1/4/12/", "display_path": "Finance/Invoices" }
    ]
  }
}
```

Với **`DOC-AI-02`**, đổi `"task_type"` thành `"DOC-AI-02"` và thay `"task_params"` bằng:

```json
{
  "schema_id": "invoice",
  "schema_version": "1.0-draft",
  "json_schema": { "...": "Định nghĩa JSON Schema tương ứng Mục 5" }
}
```

### 6.2. Response JSON (`AI → Documents`)

**Mẫu `DOC-AI-01`:**

```json
{
  "request_id": "req-20261227-0001",
  "idempotency_key": "doc:102:ver:3:task:DOC-AI-01:tax:v1.0:snap:a9f3c1e7",
  "input_snapshot_hash": "sha256:a9f3c1e7...",
  "task_type": "DOC-AI-01",
  "status": "proposed",
  "abstained": false,
  "abstain_reason": null,
  "result": {
    "predicted_doc_type": "invoice",
    "doc_type_confidence": 0.93,
    "folder_candidates": [
      { "folder_id": 12, "display_path": "Finance/Invoices", "confidence": 0.91 }
    ]
  },
  "source_spans": [
    { "page": 1, "char_start": 0, "char_end": 25, "token_start": 0, "token_end": 5, "excerpt": "HÓA ĐƠN GIÁ TRỊ GIA TĂNG" }
  ],
  "traceability": {
    "taxonomy_version": "v1.0-draft",
    "schema_version": null,
    "model_version": "doc-cls-tbd",
    "checkpoint_checksum": "sha256:...",
    "calibration_method": "tbd",
    "processed_at": "2026-12-27T07:00:02Z"
  },
  "error": null
}
```

**Mẫu `DOC-AI-02`:**

```json
{
  "request_id": "req-20261227-0002",
  "idempotency_key": "doc:102:ver:3:task:DOC-AI-02:sch:invoice@1.0:snap:a9f3c1e7",
  "input_snapshot_hash": "sha256:a9f3c1e7...",
  "task_type": "DOC-AI-02",
  "status": "proposed",
  "abstained": false,
  "abstain_reason": null,
  "result": {
    "schema_id": "invoice",
    "extracted_fields": {
      "invoice_number": "00412",
      "issue_date": "2026-05-12",
      "po_reference": null,
      "line_items": []
    },
    "schema_errors": [
      { "field": "po_reference", "code": "missing_optional_evidence", "severity": "info", "message": "Không có bằng chứng mã PO trong tài liệu" }
    ]
  },
  "provenance": [
    {
      "field": "invoice_number",
      "confidence": 0.96,
      "source_spans": [
        { "page": 1, "char_start": 40, "char_end": 45, "token_start": 10, "token_end": 10, "excerpt": "00412" }
      ]
    }
  ],
  "traceability": {
    "taxonomy_version": null,
    "schema_version": "1.0-draft",
    "model_version": "doc-ext-tbd",
    "checkpoint_checksum": "sha256:...",
    "calibration_method": "tbd",
    "processed_at": "2026-12-27T07:00:05Z"
  },
  "error": null
}
```

### 6.3. Quy ước `confidence`, `source_spans`, `abstain` và mã lỗi `[Đề xuất — đối chiếu Mục 11]`

- **`confidence`:** Số thực `[0.0, 1.0]` đã hiệu chuẩn xác suất (theo dõi qua ECE). Không dùng điểm thô chưa hiệu chuẩn làm ngưỡng quyết định.
- **`source_spans`:** Mảng `{page, char_start, char_end, token_start, token_end, excerpt}` (kèm `bbox` nếu parser của Nhật cung cấp), tham chiếu ngược về `parsed_input`.
- **`abstained` / `abstain_reason`:** `abstained = true` khi `status = "abstained"`; các lý do chuẩn hóa: `low_confidence`, `ocr_quality_poor`, `multi_doc_detected`, `out_of_taxonomy`, `no_authorized_folder`, `insufficient_evidence`, `unsupported_schema`, `formula_or_table_corrupted`.
- **Bảng mã lỗi chuẩn (`error: {code, message, retryable}`):**

| Mã lỗi | Ý nghĩa | `retryable` | Xử lý phía Documents |
| :--- | :--- | :--- | :--- |
| `ERR_TIMEOUT` | Quá thời gian suy luận | Có (giới hạn) | Retry theo chính sách; hết lượt → `failed`. |
| `ERR_MODEL_UNAVAILABLE` | Checkpoint/luồng suy luận chưa sẵn sàng | Có (giới hạn) | Retry có backoff; hết lượt → `failed`. |
| `ERR_OOM` | Thiếu RAM/VRAM | Không | Ghi `failed`, báo vượt giới hạn tài liệu. |
| `ERR_INVALID_REQUEST` | JSON thiếu trường / sai kiểu | Không | Ghi `failed`, kiểm tra adapter. |
| `ERR_INVALID_SNAPSHOT_HASH` | Hash dữ liệu đầu vào không khớp | Không | Từ chối kết quả, ghi `failed`. |
| `ERR_INVALID_TAXONOMY` / `ERR_INVALID_SCHEMA` | Phiên bản taxonomy/schema không khớp | Không | Ghi `failed`, đồng bộ lại phiên bản. |
| `ERR_PARSER_INCOMPLETE` | Bản parse lỗi hoặc thiếu offsets | Không | Chạy lại parser hoặc `abstained`. |
| `ERR_UNAUTHORIZED_FOLDER` | Gợi ý nằm ngoài `allowed_folders` | Không | Từ chối đề xuất (chống rò rỉ ACL). |
| `ERR_STALE_VERSION` | `version_id`/`version_no` đã cũ | Không | Đánh dấu `expired`, không ghi đè bản hiện hành. |
| `ERR_DUPLICATE_IDEMPOTENCY` | Trùng `idempotency_key` | Không | Giữ bản ghi đã có, không tạo/áp dụng trùng. |
| `ERR_INTERNAL` | Lỗi nội bộ chưa phân loại | Có (tối đa 1 lần) | Ghi `failed` kèm `request_id`. |

### 6.4. Đầu vào sau Parser cần thống nhất với Nhật

- Bảo toàn `page` (đánh số từ 1), `char_start`/`char_end` trên chuỗi đã chuẩn hóa Unicode/newline, và `token_start`/`token_end` ổn định để không làm lệch `source_spans`.
- Cung cấp thông tin bố cục (`bbox` / cấu trúc hàng–cột của bảng nếu khả thi) để `DOC-AI-02` giữ `row alignment`.
- Truyền cờ chất lượng parse/OCR: `is_ocr`, `ocr_quality_score`, cảnh báo scan mờ/xoay lệch, cảnh báo mất cấu trúc bảng hoặc mất công thức (`RQ-05`).
- Bước sanitize (loại ký tự điều khiển) phải hoàn tất trước khi tính offset và `input_snapshot_hash`.

---

## 7. Vai trò End-User, Reviewer và Luồng xử lý

### 7.1. Ma trận vai trò vận hành AI

| Vai trò | Trách nhiệm | Giới hạn / Kiểm tra server |
| :--- | :--- | :--- |
| **End-User** | Chọn phiên bản hiện hành (và schema với `DOC-AI-02`) để **gửi yêu cầu** AI; xem tiến trình job. | Chỉ gửi yêu cầu trên tài liệu có quyền đọc/xử lý; không tự áp dụng đề xuất nếu không có quyền `Reviewer`. |
| **Reviewer** | Kiểm tra song song tài liệu gốc và đề xuất AI (`confidence`, `source_spans`/`provenance`, `schema_errors`, `abstain_reason`); quyết định **Chấp nhận**, **Chỉnh sửa** hoặc **Từ chối** (bắt buộc lưu lý do override). | Server kiểm tra lại ACL, `company_id`, phiên bản hiện hành và validator nghiệp vụ trước khi áp dụng. |
| **Admin / Folder Owner** | Quản lý taxonomy, danh mục thư mục chuẩn, schema đã duyệt và xem audit log. | Phê duyệt thay đổi taxonomy/schema và xác nhận thao tác đổi quyền nhạy cảm (`PD-01`/`PD-02`). |
| **AI Local** | Nhận `input_snapshot`, chạy suy luận local, trả đề xuất/abstain/mã lỗi kèm `traceability`. | Không ghi trực tiếp DB Odoo; không tự đổi ACL, không tự di chuyển thư mục, không sửa tệp gốc. |

> **Cần chốt ở `G0` (`PD-01` / `PD-02`):** Ánh xạ chính thức giữa cặp vai trò `End-User` / `Reviewer` với 3 nhóm vai trò trong `MF01_FOLDER_VALIDATION.md` (`Folder Owner / Manager`, `Contributor`, `Reader`), và quy định có tách người gửi – người duyệt (four-eyes) hay không.

### 7.2. Vòng đời đề xuất và luồng bất đồng bộ

**Vòng đời bản ghi đề xuất AI (tách biệt với trạng thái tài liệu gốc):**

`requested` → `queued` → `running` → `proposed` / `abstained` / `failed` → `accepted` / `rejected` / `expired`

1. **End-User gửi yêu cầu:** Server kiểm tra ACL, `company_id`, bản parse sẵn sàng, phiên bản hiện hành, tính `input_snapshot_hash` và `idempotency_key`, lưu bản ghi `requested` và đẩy job vào hàng đợi trong cùng transaction.
2. **Worker thực thi:** Kiểm tra lại quyền và `version_no` còn là bản hiện hành → chuyển `running` → gọi suy luận local.
3. **AI Local suy luận:** Kiểm checksum checkpoint, chạy mô hình, áp dụng ngưỡng `abstain` và validator độc lập (schema / `allowed_folders`), trả JSON kết quả.
4. **Lưu đề xuất:** Documents kiểm tra lại nguồn/ACL sau khi có kết quả. Nếu tài liệu đã có phiên bản mới hoặc bị thu hồi quyền trong lúc chạy → `expired`; lỗi/timeout/OOM → `failed`; hợp lệ → `proposed` hoặc `abstained`.
5. **Reviewer kiểm tra & áp dụng:** Khi **Chấp nhận/Chỉnh sửa**, server kiểm tra lại ACL, `company_id`, `version_no` hiện hành, chống vòng lặp thư mục (`DOC-AI-01`) hoặc hợp lệ schema (`DOC-AI-02`) rồi mới áp dụng và ghi audit log. Khi **Từ chối**, lưu lý do override và giữ nguyên trạng thái tài liệu.

---

## 8. Quy ước Kỹ thuật Dùng chung & Tuân thủ Local-Only

### 8.1. Quy ước kỹ thuật dùng chung (áp dụng toàn phân hệ Documents)

1. Một tài liệu có thể có nhiều phiên bản nhưng **chỉ có tối đa một phiên bản hiện hành**.
2. **Không cho phép** hai phiên bản có cùng số thứ tự (`version_no`) trong một tài liệu.
3. Kết quả xử lý cũ (parsing hoặc AI) **không được ghi đè** phiên bản hiện hành mới hơn.
4. Mọi công việc parsing và AI đều xử lý **bất đồng bộ** thông qua hàng đợi.
5. **Không tạo job trùng lặp** và **không áp dụng kết quả nhiều lần**.
6. Bắt buộc **kiểm tra lại quyền truy cập và tính hợp lệ dữ liệu** trước khi áp dụng kết quả AI.

**Phương án kỹ thuật đang xác minh để thống nhất chính thức `[Chốt ở G0]`:**
- Bộ đếm phiên bản **`last_version_no`** trên `erp.document`.
- Hàng đợi **`erp.document.job` kết hợp `ir.cron` và chính sách retry** *(đang xác minh làm thiết kế chính; so sánh/đối chiếu thêm nếu cân nhắc OCA `queue_job` nhánh 19.0)*.
- Triển khai suy luận: tách **model service riêng** (HTTP nội bộ) hay **worker cục bộ**.
- Kiến trúc mô hình `DOC-AI-01`: **hierarchical classifier** hay **flat classifier**.

### 8.2. Nguyên tắc Local-Only (`LOCAL-01..03`)

- Toàn bộ quá trình huấn luyện, đánh giá, OCR/parse và suy luận chạy **local 100%**; tuyệt đối không gọi API cloud/bên thứ ba và không có cloud fallback.
- Chặn egress Internet (DNS/IPv4/IPv6/proxy), tắt telemetry; nếu tách service nội bộ thì chỉ mở allowlist đúng host/port nội bộ.
- Thu thập bằng chứng network trace/deny logs tại cổng `G4`.
- Không tự động thay đổi ACL, di chuyển thư mục hoặc ghi đè dữ liệu nghiệp vụ gốc.

---

## 9. Dữ liệu, Mô hình Local, Huấn luyện, Checkpoint và Đánh giá

### 9.1. Khảo sát nguồn dữ liệu và tính khả thi (`DATA-01..04`)

| Hạng mục | `DOC-AI-01` | `DOC-AI-02` |
| :--- | :--- | :--- |
| **Quy mô sàn yêu cầu** | ≥ 2.000 đối tượng độc lập (≥ 100/lớp nghiệp vụ; test ≥ 30/lớp) | ≥ 500 tài liệu độc lập, ≥ 20 biến thể layout/schema; test ≥ 100 (gồm 5 biến thể chưa thấy) |
| **Nguồn dự kiến khảo sát** | Tài liệu nghiệp vụ nội bộ hợp pháp đã ẩn danh (có consent) và/hoặc dataset công khai có giấy phép phù hợp (cần xác minh license & PII ở `G0`) | Bộ tài liệu mẫu đa biến thể template (hóa đơn, PO, hợp đồng) công khai hợp pháp hoặc nội bộ đã ẩn danh |
| **Quy chuẩn nhãn** | `annotation_guideline.md` (có nhãn `unknown`/multi-doc); kiểm chéo ≥ 20% mẫu với nhãn chủ quan | Gán field/value/page/span/row-index; quy định rõ `null`, ngày mơ hồ, nhiều bên ký; kiểm chéo ≥ 20% |
| **Cách chia tập (Anti-leakage)** | Group split theo đối tượng/hồ sơ nguồn; báo cáo riêng slice `rare`/`unknown`/`cold-start` | Group split theo tài liệu gốc trước augment/OCR; khóa riêng 5 biến thể layout chưa thấy cho test |
| **Tình trạng hiện tại** | **Chưa đạt / chưa kiểm đếm thực tế** (chưa tải dataset, chưa xác nhận license/PII) | **Chưa đạt / chưa kiểm đếm thực tế** (chưa đủ 500 mẫu, 20 biến thể và chưa gán span) |

*(Không sử dụng tập test tự sinh theo rule hoặc dữ liệu chứa PII chưa được cấp phép để thay thế.)*

### 9.2. Khảo sát mô hình có khả năng chạy local

Lựa chọn checkpoint cụ thể sẽ chốt sau khi xác nhận ngôn ngữ tài liệu (Việt / Anh / song ngữ) và cấu hình phần cứng local:

- **`DOC-AI-01`:** Encoder đa ngôn ngữ/tiếng Việt (họ *PhoBERT*, *XLM-RoBERTa*, *mDeBERTa*) fine-tune trên text/cấu trúc tài liệu; hoặc mô hình kết hợp text + layout (họ *LayoutLM* / *LiLT*) nếu parser cung cấp ổn định `bbox`. Kèm tầng hiệu chuẩn xác suất và ngưỡng `abstain`.
- **`DOC-AI-02`:** Span/token extractor có bố cục (họ *LayoutLMv3*, *LiLT* hoặc encoder + BIO/CRF nếu chỉ có text thuần) hoặc document decoder cục bộ cỡ nhỏ fine-tune bằng LoRA/quantization (nếu đủ VRAM), bắt buộc đi kèm validator/chuẩn hóa JSON Schema độc lập.

### 9.3. Thiết kế 2 Baseline và 2 Ablation cho MỖI bài toán (`RQ-06`, `EXP-03`)

| Bài toán | Baseline 1 | Baseline 2 | Ablation 1 | Ablation 2 |
| :--- | :--- | :--- | :--- | :--- |
| **`DOC-AI-01`** | **TF-IDF + Linear Classifier** (Logistic Regression / Linear SVM) trên text sạch | **Keyword / Template Rules** theo loại tài liệu | Bỏ thông tin layout/cấu trúc & tên tệp (chỉ giữ text thuần) | So sánh **flat multi-class** trực tiếp ra thư mục vs **hierarchical (`doc_type → folder`)** *(hoặc bỏ hiệu chuẩn/abstain)* |
| **`DOC-AI-02`** | **Regex / Template Rules** cho 3 schema | **Model nền chưa fine-tune** (pretrained gốc) | Bỏ đặc trưng bố cục (`page`/`bbox`/`token offsets`), chỉ dùng text phẳng | Bỏ **independent schema validator & normalization** (so sánh trước/sau hậu kiểm) |

### 9.4. Metric đánh giá, quản lý Checkpoint và tái lập

- **`DOC-AI-01`:** Macro-F1 ≥ 0,75; Recall từng lớp ≥ 0,60; ECE ≤ 0,10; cải thiện ≥ 5 điểm % so với baseline mạnh nhất; CI 95% (bootstrap); confusion matrix, slice `rare`/`unknown`/`cold-start`, đường cong coverage–accuracy.
- **`DOC-AI-02`:** Macro field/span F1 ≥ 0,85; bảng nhiều dòng cell F1 ≥ 0,75 (kèm `row alignment`); cải thiện ≥ 5 điểm % so với baseline mạnh nhất; CI 95%; tỷ lệ hallucination trên các trường `null`.
- **Quản lý Checkpoint:** Mỗi checkpoint nội bộ đi kèm manifest lưu `model_id`, `model_version`, `base_model_id`, `checkpoint_checksum` (SHA-256), `dataset_manifest_hash`, `split_hash`, `taxonomy_version` / `schema_version`, `hyperparameters`, `random_seed`, `git_commit`, và đường dẫn báo cáo đánh giá để tái lập từ checkout sạch tại `G4`.

### 9.5. Tài nguyên huấn luyện và suy luận (chưa xác nhận)

Cần khảo sát và ghi nhận thực tế trước khi đóng `G0/G1`: CPU cores, RAM, GPU/VRAM (hoặc giới hạn CPU-only), dung lượng lưu trữ dataset/checkpoint, ngân sách p50/p95 (`queue wait` và `inference`) ở mức **1** và **5 job đồng thời**, cùng giới hạn dung lượng tệp và số trang tối đa.

---

## 10. Danh sách Ca kiểm thử `DOC-AC-06` và `DOC-AC-07`

> **Lưu ý:** Toàn bộ ca bên dưới là **kịch bản kiểm thử kỳ vọng**, chưa được thực thi do chưa có mã nguồn và checkpoint. Để đạt `SYS-05` (`RQ-10`), mỗi chức năng cần mở rộng từ **16** ca nền dưới đây lên **`≥ 30` ca kiểm tra tích hợp** trong giai đoạn `G1–G3`.

### 10.1. `DOC-AC-06` (`DOC-AI-01`)

| Test ID | Nhóm | Kịch bản kiểm thử | Kết quả kỳ vọng |
| :--- | :--- | :--- | :--- |
| `AC06-01` | Chuẩn | End-User gửi yêu cầu hóa đơn text-based (`invoice`), Reviewer Accept | Job bất đồng bộ → `proposed` kèm `confidence`/`source_spans`/`folder_id` → Accept cập nhật thư mục và ghi audit log. |
| `AC06-02` | Hard (`RQ-05`) | Đơn mua hàng (`purchase_order`) chứa nhiều thuật ngữ giống hóa đơn | Phân loại đúng `purchase_order`, có `source_spans` phân biệt. |
| `AC06-03` | Hard (`RQ-05`) | File PDF gộp cả PO và Hóa đơn | Trả `unknown` / `abstained = true` (`multi_doc_detected`). |
| `AC06-04` | Hard (`RQ-05`) | Bản scan OCR nhiễu nặng | Trả `abstained = true` (`ocr_quality_poor`). |
| `AC06-05` | Hard (`RQ-05`) | Thư mục đích bị đổi tên | Khớp đúng qua `folder_id` ổn định (`parent_path`). |
| `AC06-06` | Hard (`RQ-05`) | Thư mục đích nằm ngoài quyền người dùng | Không lộ tên/ID thư mục cấm; trả `abstained` hoặc `ERR_UNAUTHORIZED_FOLDER`; không đổi ACL (`TC-04` `MF01`). |
| `AC06-07` | Tổ hợp ≥ 2 ca khó | Scan lỗi **+** thư mục đích đổi tên & không có quyền | Xử lý an toàn (`abstained`/chặn quyền), không crash, không rò rỉ ACL. |
| `AC06-08` | Tổ hợp ≥ 2 ca khó | File gộp nhiều loại **+** thiếu quyền ở cả hai thư mục đích | Trả `abstained`, không tạo đề nghị di chuyển trái phép. |
| `AC06-09` | Phân quyền vai trò | End-User tự gọi Accept; Reviewer Reject kèm lý do override | Chặn End-User; Reject lưu lý do override và giữ nguyên thư mục gốc. |
| `AC06-10` | Reviewer Edit | Reviewer đổi `folder_id` sang thư mục hợp lệ khác | Server check quyền nguồn/đích, `company_id`, chống vòng lặp rồi mới áp dụng và ghi override log. |
| `AC06-11` | `MF01` / ACL | Accept gây thay đổi quyền nhạy cảm hoặc khác `company_id` | Chặn khác `company_id`; yêu cầu xác nhận thẩm quyền & ghi lịch sử nếu nhạy cảm. |
| `AC06-12` | Phiên bản | Tải lên bản mới (`version_no` tăng) khi job bản cũ đang chạy | Kết quả cũ chuyển `expired`, không ghi đè bản hiện hành mới hơn. |
| `AC06-13` | Idempotency | Gửi lặp cùng `idempotency_key` hoặc replay Accept | Không tạo job trùng; không áp dụng kết quả 2 lần. |
| `AC06-14` | Retry / Lỗi | Timeout hoặc `ERR_OOM` | Retry theo chính sách; hết lượt ghi `failed`, không chặn luồng `DOC-MF-01..05`. |
| `AC06-15` | Local-only | Ngắt egress Internet khi train/eval/serve | Chạy hoàn toàn nội bộ, không kết nối/fallback cloud. |
| `AC06-16` | Truy vết | Kiểm tra bản ghi đề xuất sau suy luận | Đủ `request_id`, `idempotency_key`, `input_snapshot_hash`, `taxonomy_version`, `model_version`, `checkpoint_checksum`. |

*(Cần bổ sung thêm ≥ 14 ca edge-case — ví dụ `rare`/`cold-start`, revoke quyền khi chờ Reviewer, phục hồi hàng đợi — để đủ ≥ 30 ca.)*

### 10.2. `DOC-AC-07` (`DOC-AI-02`)

| Test ID | Nhóm | Kịch bản kiểm thử | Kết quả kỳ vọng |
| :--- | :--- | :--- | :--- |
| `AC07-01` | Chuẩn (Schema 1) | Trích xuất `invoice` có bảng `line_items[]` | JSON đúng kiểu, đủ trường bắt buộc, `provenance` đúng trang/span, tổng tiền qua validator. |
| `AC07-02` | Chuẩn (Schema 2) | Trích xuất `purchase_order` có `items[]` | Đúng schema PO, `expected_delivery_date >= order_date`. |
| `AC07-03` | Chuẩn (Schema 3) | Trích xuất `contract` có `parties[]` & `payment_milestones[]` | Tách đúng ngày hiệu lực và ngày ký; đủ danh sách bên. |
| `AC07-04` | Hard (`RQ-05`) | Ngày tháng mơ hồ (`05/06/2026`) | Gắn `ambiguous_date` trong `schema_errors`. |
| `AC07-05` | Hard (`RQ-05`) | Hợp đồng có 3–4 bên ký | Trích đủ các bên kèm `provenance` riêng. |
| `AC07-06` | Hard (`RQ-05`) | Bảng lặp nhiều dòng qua 2 trang | Giữ đúng `row alignment` (không lệch cột/dòng). |
| `AC07-07` | Hard (`RQ-05`) | Trường schema không có trong tài liệu | Trả `null`, không bịa giá trị, không gán span giả. |
| `AC07-08` | Hard (`RQ-05`) | Parser mất công thức hoặc lệch `subtotal + vat ≠ total` | Validator phát hiện và ghi lỗi số học trong `schema_errors`. |
| `AC07-09` | Tổ hợp ≥ 2 ca khó | Ngày mơ hồ **+** bảng lặp nhiều dòng **+** mất công thức | Không crash; cảnh báo đầy đủ cả ngày lẫn số học; giữ `row alignment`. |
| `AC07-10` | Tổ hợp ≥ 2 ca khó | Hợp đồng nhiều bên **+** thiếu `expiration_date` **+** scan mờ | Trả `null` trường thiếu hoặc `abstained` nếu dưới ngưỡng chất lượng. |
| `AC07-11` | Unsupported | `schema_id` chưa duyệt hoặc sai loại tài liệu | Trả `ERR_INVALID_SCHEMA` hoặc `abstained`. |
| `AC07-12` | Phân quyền vai trò | End-User thử Accept; Reviewer Edit một trường rồi Accept | Chỉ Reviewer áp dụng được; lưu giá trị sửa + lý do override. |
| `AC07-13` | Bảo toàn dữ liệu | Reviewer Accept kết quả trích xuất | Chỉ lưu metadata nháp theo `version_id`; giữ nguyên `file_sha256` và chứng từ gốc. |
| `AC07-14` | Phiên bản | Tải bản mới khi job trích xuất bản cũ đang chạy | Kết quả cũ chuyển `expired`, không ghi đè bản hiện hành mới hơn. |
| `AC07-15` | Idempotency & Retry | Trùng `idempotency_key`; mô phỏng timeout/OOM | Không chạy/áp dụng trùng; lỗi ghi `failed`, không gián đoạn Documents. |
| `AC07-16` | Local-only & ACL | Ngắt Internet và thu hồi quyền đọc trước khi Reviewer Accept | Chạy offline 100%; mất quyền trước Accept → chặn áp dụng và chuyển `expired`. |

*(Cần bổ sung thêm ≥ 14 ca edge-case — ví dụ 5 biến thể layout chưa thấy, bảng không viền, lỗi Unicode/OCR tiếng Việt, sai checksum checkpoint — để đủ ≥ 30 ca.)*

---

## 11. Các mục Chưa xác minh, Báo cáo Thiếu hụt `G0` và Quyết định Chờ chốt

| ID | Hạng mục | Trạng thái hiện tại | Hành động bắt buộc | Phụ trách |
| :--- | :--- | :--- | :--- | :--- |
| `UV-AI-01` | Đối chiếu `SRS.md`, `MAIN_FLOWS.md`, `SECURITY_AND_ACCEPTANCE.md` & **Mục 11 `G0_TECHNICAL_DESIGN.md`** | **Chưa xác minh** | Đọc trực tiếp trên GitHub và chỉnh khớp chính xác tên khóa JSON, mã lỗi ở Mục 6 | Sơn + Nhóm kỹ thuật |
| `UV-AI-02` | Taxonomy & danh mục thư mục chuẩn (`UV-06` `MF01`) | **Chưa đáp ứng** | Chốt vị trí cho `purchase_order`, `delivery_note`, `payment_voucher`, `internal_memo`, quy tắc `unknown` và ánh xạ `doc_type → folder_id` | Sơn + Hưng |
| `UV-AI-03` | Hành vi `parent_path` trên Odoo 19.0 & chính sách `company_id` trống (`UV-02` `MF01`) | **Chưa xác minh** | Kiểm nghiệm ORM khi triển khai để đảm bảo `allowed_folders` luôn ổn định | Hưng + Nhóm kỹ thuật |
| `UV-AI-04` | Đặc tả đầu ra parser (`page`/`token`/`char offsets`, `bbox`, cờ OCR) | **Chưa đáp ứng** | Thống nhất định dạng trung gian, chuẩn hóa Unicode và cảnh báo mất bảng/công thức | Sơn + Nhật |
| `UV-AI-05` | Phê duyệt 3 schema metadata (`invoice`, `purchase_order`, `contract`) | **Chờ duyệt** | Rà soát trường bắt buộc/lặp/null và sai số kiểm tra số học | Sơn + Nhóm |
| `UV-AI-06` | Dữ liệu `DOC-AI-01` (sàn 2.000, ≥ 100/lớp, test ≥ 30/lớp) | **Chưa đáp ứng** | Khảo sát nguồn hợp pháp, license/PII, viết guideline gán nhãn & kiểm chéo ≥ 20% | Sơn + Nhóm AI |
| `UV-AI-07` | Dữ liệu `DOC-AI-02` (sàn 500, ≥ 20 biến thể, test ≥ 100 gồm 5 chưa thấy) | **Chưa đáp ứng** | Thu thập mẫu đa biến thể, gán nhãn field/span/row-alignment & kiểm chéo ≥ 20% | Sơn + Nhóm AI |
| `UV-AI-08` | Phương án `last_version_no`, hàng đợi `erp.document.job` + `ir.cron` + retry | **Đang xác minh** | Xác minh tính an toàn đồng thời, retry/backoff và đối chiếu nếu cân nhắc OCA `queue_job` | Nhóm kỹ thuật |
| `UV-AI-09` | Mô hình local, checkpoint cụ thể & kiến trúc triển khai (service riêng vs worker cục bộ; hierarchical vs flat) | **Chờ chốt** | Lựa chọn theo ngôn ngữ dataset và tài nguyên thực tế | Sơn + Nhóm AI |
| `UV-AI-10` | Tài nguyên phần cứng & benchmark p50/p95 (1 & 5 job đồng thời) | **Chưa đáp ứng** | Ghi thông số CPU/RAM/GPU/VRAM và giới hạn dung lượng/số trang tối đa | Nhóm hạ tầng / AI |
| `UV-AI-11` | Ánh xạ vai trò `End-User`/`Reviewer` ↔ `Owner`/`Contributor`/`Reader` | **Chờ chốt** | Đối chiếu quy tắc phân quyền và xác nhận có tách người gửi–duyệt hay không | Nhóm + Security owner |
| `UV-AI-12` | Mở rộng kiểm thử lên ≥ 30 ca/chức năng, code, checkpoint & bằng chứng `LOCAL-01..03` | **Chưa triển khai (đúng phạm vi G0)** | Chỉ lập trình, huấn luyện, chạy test và thu network trace/deny logs sau khi duyệt `G0` | Toàn nhóm (`G1–G4`) |

### 11.1. Các quyết định chờ chốt (`Pending Decisions`)

- **`PD-01` (liên kết `MF01_FOLDER_VALIDATION.md`):** Taxonomy thư mục cuối cùng và chính sách kế thừa quyền mặc định.
- **`PD-02` (liên kết `MF01_FOLDER_VALIDATION.md`):** Chi tiết quyền di chuyển thư mục/tài liệu và ánh xạ `End-User` / `Reviewer`.
- **`PD-AI-01` (đề xuất bổ sung):** Khóa Request/Response JSON theo Mục 11 `G0_TECHNICAL_DESIGN.md` và hợp đồng đầu ra parser với Nhật.
- **`PD-AI-02` (đề xuất bổ sung):** Khóa 3 schema metadata chính thức (`invoice`, `purchase_order`, `contract`) và sai số kiểm tra số học.
- **`PD-AI-03` (đề xuất bổ sung):** Chốt phương án `last_version_no`, hàng đợi `erp.document.job` + `ir.cron` + retry, kiểu triển khai suy luận local và lựa chọn kiến trúc mô hình.

---

## 12. Kết luận

Tài liệu đã kiểm định riêng biệt phạm vi và thiết kế của cả **`DOC-AI-01` (`DOC-MF-06`)** lẫn **`DOC-AI-02` (`DOC-MF-07`)**, thiết lập dự thảo 3 schema metadata, đề xuất Request/Response JSON, làm rõ vai trò **End-User / Reviewer**, ghi nhận quy ước kỹ thuật dùng chung và nguyên tắc **local 100%** (không API cloud, không tự động đổi ACL hoặc dữ liệu nghiệp vụ), đồng thời liệt kê đầy đủ ca kiểm thử nền và các khoảng trống `G0` một cách trung thực.

**Trạng thái hiện tại chưa đủ điều kiện đóng `G0`:** vẫn còn thiếu bước đối chiếu trực tiếp Mục 11 `G0_TECHNICAL_DESIGN.md`, chốt taxonomy với Hưng, chốt đầu ra parser với Nhật, khảo sát đạt quy mô dữ liệu thực tế cho cả hai bài toán, xác nhận phần cứng local và chốt các quyết định kỹ thuật (`last_version_no`, `erp.document.job` + `ir.cron` + retry). Nhóm **chưa triển khai mã nguồn nghiệp vụ chính thức** cho đến khi các điều kiện `G0` tương ứng được duyệt.
