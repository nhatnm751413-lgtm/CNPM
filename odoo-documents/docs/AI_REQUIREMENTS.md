# Phân tích Yêu cầu và Tích hợp AI

- **Phân hệ:** Tài liệu (Documents) — Add-on dự kiến: `erp_documents_student`
- **Nền tảng mục tiêu:** Odoo 19.0 self-hosted + PostgreSQL (`depends: base, mail`)
- **Giai đoạn:** Phân tích yêu cầu và chốt phạm vi tích hợp (Cổng `G0` — chưa thực hiện lập trình hay huấn luyện mô hình trong Task này)
- **Nguyên tắc bắt buộc:** 100% mô hình tự huấn luyện/fine-tune và vận hành nội bộ; tuyệt đối không gọi API AI bên thứ ba (`LOCAL-01..03`).

---

## 1. Mục tiêu, Vai trò và Phạm vi ứng dụng AI trong Documents

Trong phân hệ Documents, AI đóng vai trò hỗ trợ ra quyết định có kiểm soát của con người (**Human-in-the-Loop**), tuyệt đối không tự động thay đổi cấu trúc cây thư mục, không tự sửa tệp gốc và không tự thay đổi quyền truy cập (ACL).

### Chức năng AI triển khai trong increment đầu tiên

- **DOC-AI-01** (`DOC-FR-06` / `DOC-MF-06` / `DOC-AC-06`): Phân loại tài liệu và đề xuất vị trí lưu trữ trong cây thư mục. Tham khảo hành vi từ `ODOO-SORT` (Odoo 19 Documents / AI — AI document sort).
- **Cung cấp nguồn cho phân hệ AI / Knowledge:** Documents quản lý phiên bản tệp, bản Markdown dẫn xuất và quyền ACL để cấp nguồn có truy vết cho phân hệ AI/Knowledge, đồng thời đồng bộ sự kiện đổi phiên bản hoặc thu hồi quyền.

### Chức năng AI bắt buộc triển khai trong increment tiếp theo

- **PFR-07 / DOC-AI-02** (`DOC-FR-07` / `DOC-MF-07` / `DOC-AC-07`): _Trích xuất metadata theo schema_ là chức năng AI bắt buộc trong phạm vi cuối cùng. Chức năng này được triển khai sau DOC-AI-01 nhưng phải hoàn thành G0 về schema, dữ liệu, nhãn, baseline, metric và tài nguyên huấn luyện trước khi code hoặc train.

---

## 2. Phân tích các yêu cầu RQ-AI liên quan

Cả **DOC-AI-01** và **DOC-AI-02** đều phải tuân thủ đầy đủ các nhóm yêu cầu tương ứng (`RQ-01..10`) và bộ chuẩn chung (`DATA-01..04`, `EXP-01..04`, `SYS-01..05`, `LOCAL-01..03`). DOC-AI-01 được ưu tiên triển khai trước; DOC-AI-02 được triển khai sau khi hoàn thành G0 về schema, dữ liệu và tính khả thi huấn luyện.

| Nhóm RQ                          | DOC-AI-01 (Phân loại & đề xuất thư mục)                                                                                                                                             |
| :------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **RQ-01: Dữ liệu & Nhãn**        | Input là text/layout phiên bản file, taxonomy và cây thư mục được phép quản lý. Ground truth là loại tài liệu và folder đích do quản trị xác nhận (có nhãn `unknown`).              |
| **RQ-02: Mô hình tự học**        | Fine-tune mô hình phân loại tự học hỗ trợ tách taxonomy mới và ngưỡng từ chối (`reject`/`abstain`); **đề xuất:** _hierarchical classifier_ (loại tài liệu → thư mục) `[Chốt ở G0]`. |
| **RQ-03: Quy mô & Split**        | Sàn 2.000 đối tượng độc lập (≥ 100/lớp nghiệp vụ; ≥ 30/lớp trong test). Group split theo đối tượng nguồn; báo cáo slice rare/unknown/cold-start.                                    |
| **RQ-04: Output & Giải thích**   | Loại tài liệu, `folder_candidates`, `confidence`, `source_spans`, `unknown_reason`; kèm `input_snapshot`, `cutoff`, `model_version`, `abstained`.                                   |
| **RQ-05: Ca khó bắt buộc**       | File chứa nhiều loại; bản scan lỗi; folder đổi tên; nhầm hóa đơn–đơn mua; không có quyền thư mục đích. Phải kiểm thử tổ hợp ≥ 2 ca khó đồng thời.                                   |
| **RQ-06: Baseline & Ablation**   | Tối thiểu 2 baseline: TF-IDF classifier và Keyword/template rules; tối thiểu 2 ablation (`EXP-03`).                                                                                 |
| **RQ-07: Chất lượng định lượng** | **Nhóm Classification:** Macro-F1 ≥ 0,75; Recall từng lớp ≥ 0,60; ECE ≤ 0,10; cải thiện ≥ 5 điểm % so với baseline mạnh nhất; báo cáo CI 95%.                                       |
| **RQ-08: Gắn nghiệp vụ**         | Gắn tại `DOC-MF-01/02`: chỉ tạo đề nghị di chuyển có preview và kiểm tra quyền đích; không tự di chuyển/chia sẻ/đổi ACL.                                                            |
| **RQ-09: Vận hành nội bộ**       | Chạy nội bộ 100%, không gọi API ngoài; có queue bất đồng bộ, idempotency, retry/timeout/failed state, model registry/checksum; đổi nguồn/ACL làm hết hiệu lực đề nghị cũ.           |
| **RQ-10: Nghiệm thu**            | ≥ 30 ca kiểm tra tích hợp (`SYS-05`), phân tích ≥ 20 lỗi thực tế, dữ liệu test độc lập, tái lập từ checkout sạch, qua đủ cổng `G0–G4`.                                              |

---

## 3. Danh sách yêu cầu AI đề xuất triển khai

Các mã `AI-DESIGN-01..07` dưới đây là quyết định thiết kế nội bộ của nhóm, không thay thế các mã yêu cầu gốc `DOC-AI-01-RQ-01..10` và `DOC-AI-02-RQ-01..10` trong tài liệu giảng viên.

### 3.1. Yêu cầu chức năng AI

- **AI-DESIGN-01 (Phân loại & gợi ý vị trí):** Cho phép người dùng kích hoạt gợi ý phân loại và thư mục đích cho một phiên bản tài liệu tại luồng tổ chức/tải lên (`DOC-MF-01/02`), hiển thị xem trước (preview) trước khi xác nhận di chuyển.
- **AI-DESIGN-02 (Quản lý vòng đời đề xuất):** Tách biệt trạng thái đề xuất AI khỏi trạng thái tài liệu gốc theo vòng đời chuẩn:
  `requested` → `queued` → `running` → `proposed` / `abstained` / `failed` → `accepted` / `rejected` / `expired`.
- **AI-DESIGN-03 (Xác nhận và phản hồi của người dùng):** Giao diện hiển thị song song dữ liệu gốc, đề xuất AI, độ tin cậy và bằng chứng; cho phép người dùng Chấp nhận, Chỉnh sửa hoặc Từ chối (bắt buộc lưu lý do override để cải tiến dữ liệu ở phiên bản sau).
- **AI-DESIGN-04 (Xử lý bất định & Abstain):** Khi tài liệu thiếu căn cứ, chất lượng scan kém, mâu thuẫn dữ kiện hoặc rơi ngoài taxonomy, hệ thống trả về trạng thái `abstained` kèm lý do thay vì bịa kết quả.

### 3.2. Yêu cầu phi chức năng, bảo mật và vận hành

- **AI-DESIGN-05 (Tuyệt đối không gọi API bên thứ ba — `LOCAL-01..03`):** Toàn bộ quá trình huấn luyện, suy luận, OCR/parse và đánh giá chạy trên hạ tầng nội bộ; áp dụng allowlist kết nối nội bộ, chặn egress ra Internet (DNS/IPv4/IPv6/proxy), tắt telemetry và không có cơ chế cloud fallback.
- **AI-DESIGN-06 (Kiểm soát quyền và phiên bản nhất quán — `SYS-02`):** Kiểm tra quyền ACL tại 3 thời điểm: tạo yêu cầu, worker thực thi và trước khi áp dụng kết quả. Nếu tài liệu có phiên bản mới hoặc quyền thư mục nguồn/đích bị thu hồi, đề xuất cũ tự động chuyển `expired`.
- **AI-DESIGN-07 (Bất đồng bộ, chống trùng & chịu lỗi — `SYS-04`):** Chạy suy luận qua hàng đợi nền trong cùng transaction ORM với `idempotency_key` (**đề xuất:** dùng OCA `queue_job` nhánh 19.0 hoặc cơ chế hàng đợi nội bộ tương đương `[Chốt ở G0]`); khi suy luận lỗi/timeout/OOM, ghi nhận trạng thái `failed` và không làm gián đoạn các luồng quản lý tài liệu gốc (`DOC-MF-01..05`).

---

## 4. Đặc tả Dữ liệu, Taxonomy và Dữ liệu mẫu (`DOC-AI-01`)

### 4.1. Đặc tả Dữ liệu Đầu vào và Kết quả Đầu ra

- **Dữ liệu đầu vào (Input Snapshot):**
  - `document_id`, `version_id`, `file_sha256` (bản bất biến của tệp).
  - Nội dung văn bản và thông tin bố cục (`text`/`layout`) đã được parse và làm sạch (sanitize).
  - `taxonomy_version` và danh sách loại tài liệu hợp lệ (bao gồm `unknown`).
  - Cây thư mục hợp lệ (`allowed_folders`: `folder_id`, `parent_id`, `path`) đã lọc theo đúng quyền quản lý của người yêu cầu tại thời điểm `cutoff`.
  - Thông tin ngữ cảnh: `requester_id`, `company_id`, `cutoff_timestamp`, `idempotency_key`.
- **Kết quả đầu ra (Output Proposal):**
  - `status`: `proposed` | `abstained` | `failed`.
  - `predicted_doc_type`: Loại tài liệu dự đoán (hoặc `unknown`).
  - `folder_candidates`: Danh sách `folder_id` đích đề xuất kèm điểm xác suất đã hiệu chuẩn (`confidence`).
  - `source_spans`: Các đoạn văn bản bằng chứng làm căn cứ phân loại.
  - `unknown_reason`: Lý do từ chối/chưa rõ (nếu `abstained` hoặc `unknown`).
  - **Metadata truy vết:** `input_snapshot_hash`, `model_version`, `checkpoint_checksum`, `taxonomy_version`, `processed_at`.

> **Lưu ý:** `PFR-07 / DOC-AI-02` là yêu cầu bắt buộc của phạm vi cuối cùng. Việc triển khai sau DOC-AI-01 chỉ thể hiện thứ tự thực hiện. Trước khi code hoặc train, nhóm phải đặc tả đầy đủ input, output, tối thiểu ba schema metadata, dữ liệu và nhãn, hai baseline, hai ablation, metric đánh giá và tiêu chí nghiệm thu.

### 4.2. Danh sách loại tài liệu hỗ trợ (Taxonomy dự kiến — KAN-26)

- **Định dạng tệp hỗ trợ:** `.pdf` (text-based và scan đã qua OCR), `.docx`, `.md`, `.txt`.
- **Danh sách nhãn loại tài liệu (`taxonomy_version: v1.0` — `[Chốt ở G0]`):**

| Mã nhãn (`doc_type`) | Tên tiếng Việt             | Mô tả / Dấu hiệu nhận diện chính                                                                      | Thư mục mặc định gợi ý |
| :------------------- | :------------------------- | :---------------------------------------------------------------------------------------------------- | :--------------------- |
| `invoice`            | Hóa đơn                    | Hóa đơn GTGT/bán hàng, có mã số thuế, tổng tiền, thuế suất, ký hiệu hóa đơn.                          | `/Finance/Invoices`    |
| `purchase_order`     | Đơn mua hàng (PO)          | Đơn đặt hàng gửi nhà cung cấp, có mã PO, danh mục hàng đặt, ngày giao dự kiến.                        | `/Purchasing/Orders`   |
| `contract`           | Hợp đồng                   | Hợp đồng kinh tế, dịch vụ, lao động; có Bên A/Bên B, điều khoản và chữ ký.                            | `/Legal/Contracts`     |
| `delivery_note`      | Phiếu giao hàng / Bàn giao | Phiếu xuất kho, biên bản giao nhận hàng hóa, xác nhận số lượng thực nhận.                             | `/Operations/Delivery` |
| `payment_voucher`    | Chứng từ thanh toán        | Ủy nhiệm chi, phiếu thu/chi, sao kê xác nhận chuyển khoản.                                            | `/Finance/Payments`    |
| `hr_record`          | Hồ sơ nhân sự              | CV, quyết định tuyển dụng/bổ nhiệm, đơn xin nghỉ phép, đánh giá nhân sự.                              | `/HR/Records`          |
| `internal_memo`      | Tài liệu nội bộ            | Thông báo, quy trình, biên bản họp, báo cáo nội bộ công ty.                                           | `/Internal/General`    |
| `unknown`            | Không xác định             | Tài liệu ngoài taxonomy, gộp nhiều loại không tách được hoặc bản scan quá mờ (kích hoạt `abstained`). | _(Không đề xuất)_      |

### 4.3. Bảng dữ liệu mẫu (Đầu vào – Nhãn – Thư mục đích — KAN-26)

| ID       | Tệp đầu vào & Nội dung trích xuất tóm tắt (`Input`)                                                            | Nhãn (`Ground Truth`) | Thư mục đích (`Target Folder`) | Ghi chú / Ca kiểm thử                     |
| :------- | :------------------------------------------------------------------------------------------------------------- | :-------------------- | :----------------------------- | :---------------------------------------- |
| `SMP-01` | `HD_GTGT_00412.pdf` — _"HÓA ĐƠN GIÁ TRỊ GIA TĂNG... MST: 0312... Tổng tiền thanh toán: 45.000.000 VNĐ"_        | `invoice`             | `/Finance/Invoices`            | Ca chuẩn (hóa đơn text-based).            |
| `SMP-02` | `PO_2026_089.docx` — _"ĐƠN ĐẶT HÀNG (PO#089)... Đề nghị quý công ty cung cấp 50 màn hình... Ngày giao: 25/05"_ | `purchase_order`      | `/Purchasing/Orders`           | Phân biệt với `invoice` (`RQ-05`).        |
| `SMP-03` | `HDLD_NguyenVanA.pdf` — _"HỢP ĐỒNG LAO ĐỘNG... Bên A: Công ty X... Điều 1: Thời hạn và công việc..."_          | `contract`            | `/Legal/Contracts`             | Có nhiều bên ký, nhiều trang.             |
| `SMP-04` | `BBBG_ThietBi_Q1.pdf` — _"BIÊN BẢN BÀN GIAO HÀNG HÓA... Số lượng thực nhận: 10 bộ... Đại diện bên giao/nhận"_  | `delivery_note`       | `/Operations/Delivery`         | Chứng từ kho/vận hành.                    |
| `SMP-05` | `UNC_Vietcombank_1102.pdf` — _"ỦY NHIỆM CHI... Tài khoản ghi nợ... Số tiền chuyển: 45.000.000 VNĐ"_            | `payment_voucher`     | `/Finance/Payments`            | Chứng từ thanh toán kèm số tiền.          |
| `SMP-06` | `QD_BoNhiem_TranB.docx` — _"QUYẾT ĐỊNH BỔ NHIỆM... Bổ nhiệm ông Trần B giữ chức vụ Trưởng nhóm..."_            | `hr_record`           | `/HR/Records`                  | Cần kiểm soát quyền thư mục `/HR`.        |
| `SMP-07` | `BienBanHop_Sprint04.md` — _"Biên bản họp tuần 4... Thành phần tham dự... Action items..."_                    | `internal_memo`       | `/Internal/General`            | Định dạng Markdown nội bộ.                |
| `SMP-08` | `Scan_Mo_09.pdf` — _"H..a đ..n ... [ký tự nhiễu OCR > 60%] ... 12/03/202..."_                                  | `unknown`             | _(Abstained)_                  | Ca khó: bản scan lỗi (`RQ-05`).           |
| `SMP-09` | `Gop_PO_va_HoaDon.pdf` — _Trang 1: Đơn đặt hàng PO#102; Trang 2: Hóa đơn GTGT #00511_                          | `unknown`             | _(Abstained)_                  | Ca khó: 1 file chứa nhiều loại (`RQ-05`). |

---

## 5. Đề xuất Luồng tích hợp Documents với phân hệ AI

### 5.1. Luồng gọi suy luận AI từ Documents (`DOC-MF-06`)

1. **Khởi tạo & Chốt Snapshot (Documents):** Người dùng bấm yêu cầu phân loại và gợi ý thư mục trên một phiên bản tài liệu. Server Documents kiểm tra quyền ACL, xác nhận bản parse sẵn sàng, tạo bản ghi đề xuất (`erp.document.ai.proposal`) ở trạng thái `requested`, lưu `input_snapshot`, `cutoff` và `idempotency_key`.
2. **Đẩy hàng đợi nền (Documents):** Trong cùng transaction ORM, Documents đẩy job vào hàng đợi bất đồng bộ (**đề xuất:** OCA `queue_job` `[Chốt ở G0]`) và chuyển trạng thái sang `queued`, trả mã theo dõi cho UI.
3. **Kiểm tra lại & Gọi suy luận nội bộ (Documents Adapter → Phân hệ AI):** Worker kiểm tra lại quyền hiện hành và xác nhận `version_id` chưa bị thay thế. Nếu hợp lệ, chuyển trạng thái `running` và gửi yêu cầu suy luận tới phân hệ AI (**đề xuất:** gọi HTTP endpoint nội bộ đã allowlist của một _model service riêng_ `[Chốt ở G0]`).
4. **Suy luận & Hậu kiểm (Phân hệ AI):** Phân hệ AI nạp đúng checkpoint nội bộ, chạy mô hình `DOC-AI-01`, áp dụng ngưỡng `abstain` và kiểm tra hợp lệ `folder_candidates` trong tập `allowed_folders`, trả về JSON kết quả kèm `model_version`, `confidence` và `source_spans`.
5. **Lưu đề xuất (Documents):** Documents nhận phản hồi, kiểm tra lại lần nữa xem nguồn/ACL có thay đổi trong lúc chạy không. Nếu hợp lệ, lưu trạng thái `proposed` (hoặc `abstained`); nếu timeout/lỗi, ghi `failed` kèm mã lỗi.
6. **Xác nhận của người dùng & Áp dụng (Documents):** Người dùng xem đối chiếu (preview) trên UI và chọn Chấp nhận, Sửa hoặc Từ chối. Khi chấp nhận, server Documents kiểm tra lại quyền, phiên bản hiện hành và validator nghiệp vụ (chống vòng lặp cây thư mục, không mở rộng ACL) rồi mới thực hiện di chuyển và ghi audit log.

### 5.2. Luồng đồng bộ nguồn và thu hồi quyền (Documents → AI / Knowledge)

- Khi có phiên bản mới (`DOC-MF-03`), thay đổi quyền chia sẻ (`DOC-MF-04`) hoặc lưu trữ/thu hồi/xóa tài liệu (`DOC-MF-05`), Documents đánh dấu các đề xuất AI chưa áp dụng của bản cũ thành `expired`, đồng thời phát sự kiện (kèm `document_id`, `version_id`, `event_id` chống trùng) để phân hệ AI/Knowledge cập nhật hoặc vô hiệu hóa chỉ mục.
- Ngay cả khi tác vụ dọn chỉ mục vector bị trễ hoặc lỗi, truy xuất từ phía AI vẫn phải đối chiếu quyền trực tiếp với hồ sơ gốc tại Documents để không làm lộ tên hay nội dung tài liệu ngoài quyền.

---

## 6. Phân định trách nhiệm giữa Documents và phân hệ AI

| Hạng mục                          | Trách nhiệm của phân hệ Documents (`erp_documents_student`)                                                                                                         | Trách nhiệm của phân hệ AI (Model / Inference — _đề xuất tách service riêng `[Chốt ở G0]`_)                                                      |
| :-------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :----------------------------------------------------------------------------------------------------------------------------------------------- |
| **Quản lý tài liệu & Phiên bản**  | Lưu file gốc bất biến, tính SHA-256, quản lý cây thư mục, phiên bản (version), bản Markdown dẫn xuất và cảnh báo parser.                                            | Không lưu trữ file gốc làm nguồn sự thật; chỉ tiếp nhận nội dung/layout theo snapshot hợp lệ để suy luận.                                        |
| **Quyền truy cập (ACL)**          | Quản lý và thực thi ACL/record rules cho thư mục, tệp, chia sẻ, tìm kiếm và kiểm tra quyền tại 3 bước (tạo job, chạy, áp dụng).                                     | Không tự quyết định hay sửa đổi ACL; chỉ gợi ý trong tập `allowed_folders` được Documents truyền sang.                                           |
| **Dữ liệu & Huấn luyện**          | Cung cấp taxonomy, cấu trúc thư mục và cơ chế xuất dữ liệu đã ẩn danh/có consent (nếu dùng dữ liệu nội bộ).                                                         | Quản lý manifest dữ liệu, chia split chống rò rỉ, huấn luyện/fine-tune checkpoint, chạy 2 baseline, 2 ablation, hiệu chuẩn và báo cáo metric/CI. |
| **Suy luận & Hậu kiểm AI**        | Gọi suy luận bất đồng bộ qua hàng đợi (**đề xuất:** `queue_job` + endpoint nội bộ `[Chốt ở G0]`), quản lý `idempotency_key`, timeout, retry và trạng thái `failed`. | Vận hành luồng suy luận nội bộ, nạp checkpoint có checksum, tính `confidence`/`abstain` và trích `source_spans`.                                 |
| **Giao diện & Áp dụng nghiệp vụ** | Hiển thị đối chiếu, preview di chuyển, ghi nhận quyết định chấp nhận/sửa/từ chối, lưu lý do override, thực thi validator nghiệp vụ và ghi audit log.                | Không trực tiếp ghi dữ liệu vào database Odoo và không thay đổi trạng thái chứng từ gốc.                                                         |
| **Tuân thủ `LOCAL-01..03`**       | Chỉ cấu hình allowlist kết nối nội bộ trong adapter Odoo; không bật AI field/provider gọi cloud.                                                                    | Đảm bảo môi trường train/eval/serve chạy offline (deny-egress Internet), tắt telemetry và cung cấp bằng chứng network trace/deny logs.           |

---

## 7. Nội dung cần trao đổi và thống nhất với nhóm phụ trách AI (Cổng G0)

### 7.1. G0 cho DOC-AI-01

1. **Chốt các đề xuất kiến trúc kỹ thuật `[Chốt ở G0]`:**
   - **Kiến trúc triển khai mô hình:** Tách _model service riêng_ (HTTP nội bộ) hay chạy worker cục bộ.
   - **Cơ chế hàng đợi bất đồng bộ:** Dùng OCA `queue_job` (nhánh 19.0) hay cơ chế hàng đợi nội bộ khác.
   - **Kiến trúc mô hình phân loại:** Dùng _hierarchical classifier_ (loại tài liệu → thư mục) hay phương án phân loại khác.
2. **Hợp đồng giao tiếp nội bộ (API / Interface Contract):** Thống nhất định dạng request/response JSON cho `DOC-AI-01`, mã lỗi chuẩn (`timeout`, `invalid_taxonomy`, `abstained`, `model_unavailable`), trường `idempotency_key`, và cơ chế truyền `text`/`layout` giữa parser của Documents và đầu vào của AI.
3. **Taxonomy & Cây thư mục chuẩn:** Chốt danh sách nhãn loại tài liệu (mục 4.2, gồm `unknown`) và cách biểu diễn/ánh xạ cây thư mục khi tên thư mục thay đổi.
4. **Tính khả thi dữ liệu (`DATA-04`):** Xác nhận nguồn dữ liệu công khai/nội bộ hợp pháp để đạt mức sàn 2.000 mẫu cho `DOC-AI-01` (≥ 100 mẫu/lớp nghiệp vụ; ≥ 30 mẫu/lớp trong test), hướng dẫn gán nhãn (có kiểm chéo ≥ 20% mẫu với nhãn chủ quan) và quy tắc xử lý trường hợp chưa đủ dữ liệu tại `G0`.
5. **Ngưỡng chất lượng & Ngân sách vận hành:** Thống nhất `experiment_protocol.md`, ngưỡng `abstain`, ngân sách thời gian phản hồi (p50/p95 queue wait và inference), giới hạn kích thước tài liệu/số trang tối đa và cấu hình phần cứng chạy song song (1 và 5 job đồng thời).
6. **Kiến trúc mạng nội bộ & Bằng chứng LOCAL:** Thống nhất tên service/port nội bộ đưa vào allowlist (nếu tách service riêng), quy trình kiểm thử ngắt mạng Internet và phân công thu thập log chặn kết nối ra ngoài cho cổng `G4`.
7. **Cơ chế đồng bộ vòng đời dữ liệu:** Thống nhất giao thức thông báo khi tài liệu bị đổi phiên bản hoặc thu hồi quyền để phục vụ tích hợp Documents – AI/Knowledge.

### 7.2. G0 cho DOC-AI-02

Trước khi code hoặc huấn luyện `DOC-AI-02`, nhóm phải chốt các nội dung sau:

1. **Schema metadata:** Tối thiểu ba schema theo loại tài liệu, có trường bắt buộc, trường lặp, trường có thể thiếu và quy tắc chuẩn hóa kiểu dữ liệu.
2. **Dữ liệu và nhãn:** Input gồm PDF, DOCX hoặc Markdown đã parse cùng page/token offsets; ground truth gồm field, value và source span do người gán nhãn xác nhận.
3. **Tính khả thi dữ liệu:** Mức sàn ban đầu là 500 tài liệu độc lập, ít nhất 20 biến thể layout/schema/context và 100 tài liệu test, trong đó có tối thiểu 5 biến thể chưa xuất hiện trong train.
4. **Model và checkpoint:** Fine-tune span/layout extractor hoặc schema-conditioned decoder; phải lưu cấu hình, seed, artifact checksum và checkpoint/adapter đã học.
5. **Baseline và ablation:** Tối thiểu hai baseline gồm regex/template và model nền chưa fine-tune; thực hiện ít nhất hai ablation có lý do.
6. **Metric và ngưỡng:** Đánh giá Macro field/span F1, kết quả theo từng schema và ca khó; ngưỡng ban đầu Macro field/span F1 ≥ 0,85, chỉ được thay đổi khi G0 phê duyệt trước train.
7. **Nghiệm thu tích hợp:** Có ít nhất 30 ca tích hợp, phân tích ít nhất 20 lỗi model, kiểm tra quyền, phiên bản, `abstained`, model timeout/down và xác nhận của người dùng.
8. **Giới hạn triển khai:** Chạy nội bộ, không gọi API bên thứ ba; kết quả chỉ là metadata nháp gắn với đúng phiên bản tài liệu, không tự sửa file gốc hoặc suy diễn trường không có nguồn.

## Nếu chưa có nguồn dữ liệu hợp pháp hoặc không đáp ứng tính khả thi, nhóm phải ghi nhận `chưa đủ điều kiện huấn luyện` tại G0, không tự sinh tập test theo rule để tuyên bố đạt.

## 8. Các phụ thuộc và hạn chế kỹ thuật

- **Khác biệt phiên bản Odoo 19.0 Community:** Ứng dụng `documents` không nằm trong kho public Community đã kiểm tra; nhóm phải chốt ở `G0` phương án sử dụng bản Enterprise (nếu có quyền hợp lệ) hoặc tự xây dựng `erp.document.folder` và `erp.document.version` kế thừa trên `base`, `mail` và `ir.attachment`.
- **Phụ thuộc vào chất lượng Parser / OCR:** Độ chính xác của `DOC-AI-01` phụ thuộc chặt chẽ vào bước trích xuất văn bản và bố cục ở `DOC-MF-02`. Tài liệu scan mờ, xoay lệch hoặc mất cấu trúc sẽ làm tăng tỷ lệ `abstained` hoặc phân loại sai.
- **Phụ thuộc cơ chế hàng đợi bất đồng bộ:** Yêu cầu không gọi mô hình đồng bộ trong request Odoo đòi hỏi cấu hình ổn định hàng đợi nền (đề xuất OCA `queue_job` nhánh 19.0 `[Chốt ở G0]`) với worker, channel, timeout và cơ chế rollback transaction chính xác.
- **Hạn chế phần cứng khi vận hành nội bộ:** Ràng buộc không dùng API bên thứ ba (`LOCAL-01..03`) khiến tốc độ suy luận và khả năng fine-tune bị giới hạn bởi tài nguyên RAM/VRAM/CPU của máy chủ nội bộ.
- **Rủi ro dữ liệu và rò rỉ (Data Leakage):** Việc thu thập đủ quy mô sàn (2.000 tài liệu phân loại độc lập) có thể gặp khó khăn; không được phép dùng tập test tự sinh theo rule hoặc dữ liệu chứa PII chưa được cấp phép để thay thế.
- **Chưa có runtime triển khai ở thời điểm hiện tại:** Toàn bộ hệ thống hiện đang ở giai đoạn đặc tả/phân tích yêu cầu (chưa cài add-on Odoo, chưa có dữ liệu demo và chưa có checkpoint huấn luyện); mọi ngưỡng chất lượng và hiệu năng cần được xác minh thực tế ở các cổng `G1–G4`.
