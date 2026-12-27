# MF06 & MF07 – AI Integration Design Validation

- **Dự án:** Odoo Documents
- **Mã Task Jira:** KAN-38 *(Liên quan: `KAN-26` — loại tài liệu & dữ liệu mẫu; `KAN-27` — bảo mật & AC; `KAN-32` — SRS/Main Flows/G0; `KAN-34` — quản lý thư mục)*
- **Người phụ trách:** Nguyễn Trọng Sơn
- **Luồng chính:** `DOC-MF-06` (`DOC-AI-01`, Increment 1 — MVP) & `DOC-MF-07` (`DOC-AI-02`, Increment 2 — bắt buộc trong phạm vi cuối cùng)
- **Yêu cầu chức năng:** `DOC-FR-06` (`DOC-AI-01-RQ-01..10`), `DOC-FR-07` (`DOC-AI-02-RQ-01..10`)
- **Tiêu chí nghiệm thu:** `DOC-AC-06`, `DOC-AC-07`
- **Nền tảng mục tiêu:** Odoo 19.0 Community + PostgreSQL 15 + Docker Compose
- **Add-on tùy chỉnh:** `custom_addons/erp_documents_student` (`version: 19.0.1.0.0`, `license: LGPL-3`, `depends: base, mail`)
- **Trạng thái:** **`Design validation draft – chưa đủ bằng chứng feasibility`** *(khớp `G0-09`, `G0-10`, `IMPLEMENTATION_AUDIT.md`, `CUSTOMIZATION.md`: **`BLOCKED FOR TRAINING`**; chưa lập trình/cài đặt add-on và chưa train hai model)*

---

## 1. Mục tiêu và Phạm vi

Tài liệu này là hồ sơ kiểm định thiết kế cho **`DOC-MF-06` (`DOC-AI-01`)** và **`DOC-MF-07` (`DOC-AI-02`)**. Mục tiêu là đối chiếu đầy đủ thiết kế AI với bộ tài liệu nhóm (`SRS.md`, `MAIN_FLOWS.md`, `G0_TECHNICAL_DESIGN.md`, `SECURITY_AND_ACCEPTANCE.md`, `AI_REQUIREMENTS.md`, `MF01_FOLDER_VALIDATION.md`) và **trọn bộ 10/10 tài liệu Markdown chuẩn gốc & cấp phân hệ** (`REQUIREMENTS.md` mục lục gốc, `AI_REQUIREMENTS_STANDARD.md`, `CUSTOMIZATION_GUIDE.md`, `REFERENCE_SOURCES.md`, `IMPLEMENTATION_AUDIT.md`, `PULL_REQUEST_TEMPLATE.md`, `Documents/README.md`, `Documents/REQUIREMENTS.md`, `Documents/CUSTOMIZATION.md`, `Documents/EXAMPLES.md`), thống nhất tên trường và hợp đồng JSON, đồng thời **báo cáo trung thực các bằng chứng khả thi và tài liệu còn thiếu** trước khi xin duyệt Cổng `G0`.

**Phạm vi bắt buộc cuối cùng (cả hai chức năng):**

- **`DOC-AI-01` (`DOC-MF-06` / `DOC-FR-06` / `DOC-AC-06`):** Phân loại tài liệu và đề xuất vị trí trong cây thư mục trong phạm vi quyền được phép (Increment 1 — MVP; tham khảo hành vi **`ODOO-SORT`**: Odoo 19 Documents / AI — AI document sort).
- **`DOC-AI-02` (`DOC-MF-07` / `DOC-FR-07` / `DOC-AC-07`):** Trích xuất metadata có cấu trúc theo tối thiểu 3 schema tài liệu đã duyệt (Increment 2 — vẫn bắt buộc trong phạm vi nghiệm thu cuối cùng; tham khảo hành vi **`SAP-DOC`**: SAP Document AI — Schema Configuration).
- **Cung cấp nguồn cho phân hệ liên quan:** Quản lý phiên bản, bản Markdown dẫn xuất và ACL cho **AI / Knowledge** (kèm thông báo đổi phiên bản/thu hồi), **Sign** (cấp đúng phiên bản file cần ký, lưu kết quả dưới phiên bản mới), và **Project / Employees / Discuss** (liên kết hồ sơ với file, không tự mở quyền qua liên kết).

**Nguyên tắc bắt buộc (đồng bộ bộ chuẩn 16/12/2026):**

- Kiến trúc model, quy mô dữ liệu sàn và ngưỡng chất lượng là **tiêu chuẩn bài tập do bộ Odoo sinh viên đặt ra**, không phải thuật toán, kết quả đo hay SLA của vendor.
- Phiếu `Phieu_SP27SE047.docx` (mục 3.2(c), 3.2(d), 3.2(f)) chỉ tham khảo cách tách tác nhân/chức năng/phi chức năng/tính nhất quán/đầu ra; không coi nghiệp vụ game/IoT hoặc stack Cronks là yêu cầu ERP.
- Kế thừa native models/actions (`base, mail`), bổ sung phần custom (`ir.attachment; erp.document.folder/version...`, do app `documents` **không có trong kho public đã kiểm tra**), **không ghi đè chứng từ chuẩn bằng bảng song song** và **tự build hai model** riêng (đủ 6 tiêu chí ở Mục 9.3; **không đạt** nếu chỉ gọi API, tải model/prompt nguyên trạng, embedding đóng băng, RAG có sẵn, regex/if-else, trung bình, notebook fit vài chục dòng, chatbot hoặc output ghi cứng).
- Bật app AI thương mại hoặc native AI field/provider/automation không thay yêu cầu tự train; tuyệt đối không gọi API AI bên thứ ba (`NFR-09`, `LOCAL-01..03`).
- Nguồn nghiệp vụ 18.0 (`productivity/documents`, commit `e5907f140835a081568eaf09e432d5ac4da7cae1`) được giữ theo giới hạn đã nêu; điểm mở rộng và cú pháp code phải đối chiếu **Odoo 19.0** (xem developer mode/source đúng 19.0, **không đoán XML ID từ tên màn hình**). Markdown/OCR là yêu cầu kỹ thuật ERP.Core, không gán mọi khả năng parse cho Documents tham khảo.
- **Không tự đặt approval, thuế, SLA, số ngày retention hoặc điều kiện pháp lý** khi chưa có dẫn chứng hoặc chốt `G0`. Chốt storage, phiên bản và retention trước code.
- **Tạm ngưng feature custom** phải chặn thao tác mới theo cấu hình/quyền (feature flag/group); **không dùng uninstall app** để ẩn tính năng hoặc như rollback dữ liệu; tác vụ đang xử lý phải có trạng thái truy vết.
- AI không tự động di chuyển tài liệu, không tự sửa tệp gốc/metadata đã xác nhận, không tạo bản shadow của chứng từ native, không tự thay đổi ACL và không lấy `access_token`/public attachment làm ACL nội bộ.
- Các JSON mẫu trong `Documents/EXAMPLES.md` chỉ là **fixture logic**, **không** phải payload đáng tin từ client hoặc dataset đủ để train AI.
- Chỉ **Leader** được push/merge/tag trên repository gốc; sinh viên làm trên fork và gửi PR theo `PULL_REQUEST_TEMPLATE.md`.
- Không coi tài liệu này là bằng chứng mô hình đã chạy được, dataset đã đạt chuẩn hoặc `G0` đã được duyệt.

---

## 2. Ma trận Truy vết (Traceability Matrix)

### 2.1. Đối chiếu trực tiếp với các tài liệu đã kiểm tra

| Tài liệu nguồn | Phiên bản / Ngày / Chủ sở hữu | Các mục đã đối chiếu | Mục tương ứng trong tài liệu này | Trạng thái đối chiếu |
| :--- | :--- | :--- | :--- | :--- |
| **`Documents/REQUIREMENTS.md`** *(tệp `REQUIREMENTS_2.md`)* | 16/12/2026 — Odoo 19.0 | Mục 1–10 (`DOC-FR-01..07`, `DOC-MF-01..05`, `Phieu_SP27SE047.docx`, liên phân hệ, hiệu năng tham khảo `90% / 5s / 100 user`, feature suspend), Mục 11 (Odoo 18 Documents & điểm G0), Mục 12 (`DOC-RQ-CORE-01..05`), Mục 13 (`DOC-AI-01-RQ-01..10` + `DOC-MF-06`, `DOC-AI-02-RQ-01..10` + `DOC-MF-07`), Mục 14 (ánh xạ Odoo) | Mục 1, 2.2, 3, 7, 8, 9, 10, 11 | **Đã đối chiếu trực tiếp — Đóng hoàn toàn `CON-05`** *(phát hiện `CON-12`)* |
| **`Documents/CUSTOMIZATION.md`** | 16/12/2026 — Odoo 19.0 | Mục 1 (native/custom/edition, cấm bảng song song, `documents` không có trong kho public), Mục 2 (manifest khởi điểm & thứ tự nạp XML), Mục 3 (khai báo trước code: `erp.documents.ai.proposal/run`, `group_student`, `expected version`, job/channel/runner, cấm đoán XML ID, cấm uninstall như rollback), Mục 4 (2 task AI), Mục 5 (bằng chứng Leader review: rollback, queue delivery lặp, offline/redirect/fallback/telemetry) | Mục 1, 2.2, 3, 6.2, 7.1, 8.1, 9.4, 10, 11 | **Đã đối chiếu trực tiếp — Phát hiện `CON-13`, tăng căn cứ `CON-07`** |
| **`Documents/EXAMPLES.md`** | 16/12/2026 — Odoo 19.0 | Mục 1 (fixture cây hợp lệ `root → research → papers`, `queue_job` rollback không để job mồ côi), Mục 2 (fixture vòng lặp 2 nút `root ↔ papers`, assert state/quan hệ không bị thay sai), Mục 3 (6 bước version/quyền/đồng thời, user B cùng group owner-only, gửi lại business key, thu hồi quyền khi job đang chạy), Mục 4 (giới hạn AI & không dùng kết quả ERP.Core gốc) | Mục 1, 2.2, 4.1, 8.1, 10.1–10.2, 11 | **Đã đối chiếu trực tiếp — Tăng căn cứ `CON-07`, bổ sung test assertions** |
| **`Documents/README.md`** | 16/12/2026 — Odoo 19.0 | Chỉ mục trọn bộ 4 tài liệu module + 3 tài liệu gốc, baseline `erp_documents_student` (`base, mail`), cảnh báo `access_token`/public attachment, chốt storage/phiên bản/retention & Leader merge | Mục 1, 2.1, 11 (`UV-AI-12`), 12 | **Đã đối chiếu trực tiếp — Khép kín 4/4 tài liệu cấp phân hệ** |
| **`CUSTOMIZATION_GUIDE.md`** | 16/12/2026 — Odoo 19.0 | Mục 1–8 (quy trình fork/PR, manifest `19.0.1.0.0`/`LGPL-3`, `res.groups.privilege_id`, `models.Constraint`, không `attrs/states`/`<tree>`, không `env.cr.commit()`, OCA `queue_job` 19.0, `currency`/rounding & timezone/DST, Local AI, test `-i`/`-u`, không `sudo()` trong test, không hard-code mật khẩu XML, feature flag thay uninstall) | Mục 1, 2.2, 5, 8, 9.4, 10, 11 | **Đã đối chiếu trực tiếp — Tăng căn cứ `CON-07`, phát hiện `CON-11`** |
| **`REFERENCE_SOURCES.md`** | Rà soát 15/12/2026 | Mục 1 (quy tắc truy vết), Mục 2 (`ODOO-SORT`, `SAP-DOC`, `ODOO-AGENT`), Mục 3 (78 trang RST Odoo 18, commit `e5907f140835a081568eaf09e432d5ac4da7cae1`, `productivity/documents`), Mục 4 (nguồn Odoo 19.0, `res.groups`, OCA `queue_job` 19.0) | Mục 1, 2.2, 3, 8.1, 11 | **Đã đối chiếu trực tiếp — Khớp** |
| **`IMPLEMENTATION_AUDIT.md`** | 16/12/2026 | Hiện trạng 24 bộ (96 file Markdown, 168 MF, 48 task AI, 120 RQ-CORE, 480 RQ-AI); chưa cài add-on/DB/users/chưa train model; xác nhận `privilege_id` & `hr_contract` vắng mặt ở public 19.0; nhắc `sources/*.json` | Mục 1, 2.2, 9.1, 11 | **Đã đối chiếu trực tiếp — Khớp** |
| **`PULL_REQUEST_TEMPLATE.md`** | Mẫu PR chung | 10 mục bắt buộc + 5 checkbox nghiệm thu PR từ fork | Mục 9.4 | **Đã đối chiếu trực tiếp — Khớp** |
| **`AI_REQUIREMENTS_STANDARD.md`** | Odoo 19.0 · 16/12/2026 | Mục 1–8 (6 tiêu chí tự build, `DATA-01..04`, `EXP-01..04`, Ngưỡng Classification/Extraction, `SYS-01..05`, `LOCAL-01..03`, `G0–G4` & bộ bàn giao) | Mục 1, 2.2, 3, 6, 7.2, 8.2, 9, 10, 11 | **Đã đối chiếu trực tiếp — Khớp** *(ghi nhận `CON-10`)* |
| **`REQUIREMENTS.md`** *(mục lục gốc 24 phân hệ)* | 16/12/2026 | Dòng `Documents` (`base, mail`; 2 task AI), quy tắc chung Odoo 19.0, tự train 2 model, xác minh edition/tự xây, không API ngoài | Mục 1, 2.2, 5, 8, 9, 11 | **Đã đối chiếu trực tiếp — Khớp** |
| **Tệp JSON metadata chưa đính kèm** | `sources/source_manifest.json`, `sources/platform_manifest.json`, `sources/validation.json` | Hash nguồn/nền tảng và báo cáo kiểm tra cấu trúc/links/syntax | Mục 2.2 (`CON-09`), 11 (`UV-AI-12`) | **Chưa đính kèm — Kiểm tra đối soát hash trước khi đóng `G0`** |
| **`SRS.md`** | `v1.0` (24/12/2026) — `KAN-32` — Trương Anh Tuấn (`Draft – Pending Review`) | Mục 2.2, 2.4–2.5, 3.1, 4.1–4.2, 5.1–5.3, 6 (`NFR-01..09`), 7.1–7.2, 8.1–8.3, 9, 10 | Mục 1, 3, 7, 8, 9, 10 | **Đã đối chiếu — Khớp** *(lưu ý `CON-01`)* |
| **`MAIN_FLOWS.md`** | `v1.0` (24/12/2026) — `KAN-32` | Mục 3, 6.8, 9.1–9.7 (`DOC-MF-06`), 10.1–10.7 (`DOC-MF-07`), 11, 12 | Mục 1, 3, 7.2, 8.1, 10 | **Đã đối chiếu — Khớp** |
| **`G0_TECHNICAL_DESIGN.md`** | `KAN-32` — Trương Anh Tuấn (`Proposed technical baseline – Pending validation`) | Mục 2, 5.1–5.9, 6–6.1, 7.1–7.4, 8.1–8.3, 9, 10, 11.1–11.5, 12–13, 14, 15–16, 17–21 | Mục 3–11 | **Đã đối chiếu — Chuẩn hóa JSON theo Mục 11** *(ghi nhận `CON-01..CON-13`)* |
| **`SECURITY_AND_ACCEPTANCE.md`** | `KAN-27` — `chuong/documents-security` | Mục 1, 2, 3.1–3.3, 4 (`SEC-R01..06`), 5, 6 (`DOC-AC-06`, `DOC-AC-07`), 7 | Mục 6.1, 7.1, 8.2, 10 | **Đã đối chiếu — Khớp** *(ghi nhận `CON-02`)* |
| **`AI_REQUIREMENTS.md`** | Giai đoạn `G0` — liên quan `KAN-26` | Mục 1, 2, 3 (`AI-DESIGN-01..07`), 4.1–4.3 (`SMP-01..09`), 5.1–5.2, 6, 7.1–7.2, 8 | Mục 1, 3, 4.2, 6.1, 6.5, 7.2, 8.1, 9.2 | **Đã đối chiếu — Phát hiện `CON-06..08`** |
| **`MF01_FOLDER_VALIDATION.md`** | `KAN-34` — Dương Vĩnh Hưng (`Design validation draft`) | Mục 3, 4, 7.3, 8, 9, `TC-04`, `UV-02`, `UV-06`, `UV-10`, `UV-11`, `PD-01`, `PD-02` | Mục 4, 7.1, 10.1 (`AC06-06`), 11 | **Đã đối chiếu — Khớp** *(chưa chốt taxonomy `UV-06` — `CON-08`)* |

### 2.2. Các điểm lệch / chưa nhất quán phát hiện giữa các tài liệu

| Mã lệch | Mô tả điểm lệch phát hiện | Nguồn liên quan | Trạng thái / Hướng xử lý chốt `G0` |
| :--- | :--- | :--- | :--- |
| **`CON-01`** | **Bộ đếm phiên bản `last_version_no`:** Nhắc trong trao đổi nội bộ nhưng **không tồn tại** trong `erp.document` của `G0_TECHNICAL_DESIGN.md` (hiện có `current_version_id`, `revision`; `erp.document.version` có `version_no`). | `G0_TECHNICAL_DESIGN.md` Mục 5.2–5.3 | **Mở** — Chốt thêm cột hay khóa trực tiếp bản ghi `erp.document` khi cấp `version_no`. |
| **`CON-02`** | **Vai trò `Retention Officer`:** Mục 1 `SECURITY_AND_ACCEPTANCE.md` ghi `[Chốt ở G0]` tách hay gộp, trong khi Mục 2 và `G0_TECHNICAL_DESIGN.md` Mục 7.1–7.2 tách nhóm riêng (`group_document_retention_officer`). | `SECURITY_AND_ACCEPTANCE.md` Mục 1–2; `G0` Mục 7.1–7.2 | **Mở** — Cập nhật lại câu `[Chốt ở G0]` ở `SECURITY_AND_ACCEPTANCE.md` Mục 1. |
| **`CON-03`** | **Trường ngữ cảnh trong HTTP Request (`G0` Mục 11.2 vs 11.5):** Mục 11.5 & `AI_REQUIREMENTS (1).md` Mục 4.1 lưu `sha256`, `parser_version`, `requester_id`, `company_id`, nhưng Mục 11.2 chỉ liệt kê 10 trường chung (+ trường riêng từng task). | `G0` Mục 5.3, 11.2, 11.5; `AI_REQ` Mục 4.1 | **Mở** — Lưu đầy đủ trong `input_snapshot` phía Odoo; chốt nếu cần gửi thêm qua HTTP. |
| **`CON-04`** | **Tên trường ORM `erp.document.ai.proposal` vs HTTP Contract:** HTTP dùng `cutoff_timestamp`, `status`, `abstained`, `unknown_reason`, `error_code`; ORM `G0` Mục 5.6 dùng `cutoff`, `state` (có thêm `applied`), chưa khai báo cột riêng `abstained`/`unknown_reason`/`error_code`, và HTTP response Mục 11.3 chưa lặp lại `source/schema version` (`parser_version`, `taxonomy_version`/`schema_version`) theo `RQ-04`. | `G0` Mục 5.5–5.6, 11.2–11.3; `Documents/REQUIREMENTS.md` Mục 13 (`RQ-04`) | **Mở** — Giữ ánh xạ rõ từng tầng ở Mục 6.1; chốt bổ sung cột riêng & trường `source/schema version`. |
| **`CON-05`** | **Ngưỡng chi tiết & bảng `RQ` của `DOC-AI-02`:** *(Trước đó thiếu `cell F1`, `+5%`, `CI 95%` và bảng `DOC-AI-02-RQ-01..10`.)* | `AI_REQUIREMENTS_STANDARD.md` Mục 3–8; `Documents/REQUIREMENTS.md` Mục 12–13 | **ĐÃ ĐÓNG** — Đã xác nhận đủ `DATA/EXP/SYS/LOCAL`, `DOC-RQ-CORE-01..05`, `DOC-AI-01-RQ-01..10`, `DOC-AI-02-RQ-01..10` và nguồn `ODOO-SORT`/`SAP-DOC`. |
| **`CON-06`** | **Tên trường & mã lỗi chưa chuẩn hóa trong `AI_REQUIREMENTS.md`:** Dùng `file_sha256`, `predicted_doc_type`, `path`, `processed_at`; Mục 7.1 gộp `abstained` vào danh sách mã lỗi. | `AI_REQ` Mục 4.1, 7.1; `G0` Mục 5.1, 5.3, 11.3–11.4 | **Mở** — Chuẩn hóa về bộ khóa `G0` ở Mục 6.1 và tách `abstained` khỏi `error_code` ở Mục 6.5. |
| **`CON-07`** | **Trạng thái `applied`, 3 vs 4 điểm ACL & cơ chế hàng đợi:** `SYS-01` không có `applied` (khớp `AI-DESIGN-02`, khác `G0` có thêm `applied`); `SYS-02` nêu 3 mốc ACL (tương đương 4 bước tách rõ ở `G0` Mục 11.5). **Tăng căn cứ về hàng đợi:** `CUSTOMIZATION_GUIDE.md` Mục 5 cảnh báo *"một cron bị LLM block lâu chưa phải queue hoàn chỉnh"* (đề xuất OCA `queue_job` 19.0, cấm `env.cr.commit()`); `CUSTOMIZATION.md` Mục 3 & 5 bắt buộc khai báo **`job function/channel/runner`**, kiểm thử **`transaction rollback`** & **`queue delivery lặp`**; `EXAMPLES.md` Mục 1 nêu *"Nếu dùng `queue_job`, job/snapshot cùng transaction; rollback không để job mồ côi."* | `AI_REQUIREMENTS_STANDARD.md` `SYS-01..02`; `CUSTOMIZATION_GUIDE.md` Mục 5; `Documents/CUSTOMIZATION.md` Mục 3, 5; `Documents/EXAMPLES.md` Mục 1; `AI_REQ` Mục 3.1–3.2, 8; `G0` Mục 2, 5.6, 10, 11.5 | **Mở** — Chốt chính thức phương án hàng đợi (đánh giá OCA `queue_job` 19.0 vs `erp.document.job` + `ir.cron`), khai báo `job function/channel/runner` và cơ chế claim không dùng `cr.commit()` tại `G0-08`. |
| **`CON-08`** | **Đường dẫn Taxonomy (`KAN-26`) vs cây minh họa `MF01` (`KAN-34`) & Edition:** Hai cây thư mục còn lệch nhánh/tên; vế Edition đã được `G0-01` + `SRS.md` Mục 2.5 + `Documents/REQUIREMENTS.md`/`CUSTOMIZATION.md`/`README.md` xác nhận tự xây trên Odoo 19.0 Community (`documents` không có trong kho public đã kiểm tra). | `AI_REQ` Mục 4.2, 8; `MF01`; `G0` Mục 2, 19; `SRS.md` Mục 2.5; `Documents/REQUIREMENTS.md`, `CUSTOMIZATION.md`, `README.md` | **Mở (vế cây thư mục)** — Chốt một cây duy nhất giữa Sơn và Hưng trước khi gán nhãn. |
| **`CON-09`** | **Lệch tên tệp tham chiếu trong `G0` Mục 21:** Toàn bộ 4/4 tệp cấp module (`README.md`, `REQUIREMENTS.md`, `CUSTOMIZATION.md`, `EXAMPLES.md`) nay **đã đính kèm và đối chiếu đủ**; chỉ còn `G0` Mục 21 thiếu danh sách các tệp cấp gốc (`CUSTOMIZATION_GUIDE.md`, `AI_REQUIREMENTS_STANDARD.md`, `REFERENCE_SOURCES.md`, `IMPLEMENTATION_AUDIT.md`, `PULL_REQUEST_TEMPLATE.md`) và 3 tệp `sources/*.json` chưa đính kèm. | `G0` Mục 21; `Documents/README.md`; `REFERENCE_SOURCES.md`; `IMPLEMENTATION_AUDIT.md` | **Thu hẹp — Mở** — Cập nhật đủ danh sách tệp cấp gốc tại `G0` Mục 21. |
| **`CON-10`** | **Hạng mục chuẩn AI & `Documents/REQUIREMENTS.md` chưa có trong `G0_TECHNICAL_DESIGN.md`:** Thiếu `tokenizer_version` (`SYS-01`), `source/schema version` ở HTTP response (`RQ-04`), test 2 người duyệt đồng thời (`SYS-02`), worker restart/OOM/rollback/model size/throughput/data drift (`SYS-04`), split `70/15/15`, dedup SHA-256, 3 seed, tách lỗi dev/test, PR-AUC/Brier/coverage (`DOC-AI-01`), `cell F1 ≥ 0,75` + `row alignment` + `+5 điểm %` + CI 95% (`DOC-AI-02`), quy tắc **`LOCAL-02/03`** (cấm URL tùy ý trong Settings, validate redirect, egress cả train/eval, ảnh Markdown/link preview/remote OCR/callback, prompt injection), quy tắc **batch chỉ chạy theo lịch/phạm vi đã duyệt**, **`feedback` chỉ vào dataset phiên bản sau khi review**, **chế độ tạm ngưng feature custom bằng feature flag/group (không uninstall)**, và dẫn chứng **`SAP-DOC`** cho `DOC-AI-02`. | `AI_REQUIREMENTS_STANDARD.md` Mục 3–8; `Documents/REQUIREMENTS.md` Mục 3, 13; `G0` Mục 5.6, 10–13, 17–18 | **Mở** — Đã đưa đủ vào bản kiểm định này; cần cập nhật ngược vào `G0_TECHNICAL_DESIGN.md` (`UV-AI-13`). |
| **`CON-11`** | **Tuân thủ cú pháp Odoo 19.0 (`CUSTOMIZATION_GUIDE.md`, `IMPLEMENTATION_AUDIT.md`, `CUSTOMIZATION.md`) chưa phản ánh trong `G0`:** (1) **`res.groups` dùng `privilege_id`** (không gắn `category_id` trực tiếp theo snippet cũ); (2) DB idempotency dùng **`models.Constraint`** (không chép `_sql_constraints` cũ); (3) **không tự `env.cr.commit()`** giữa action; (4) **không hard-code admin/password** trong XML demo public & **không dùng `sudo()`** để làm test pass; (5) **tiền theo field/currency/rounding Odoo** (không cố định 2 số lẻ mọi currency) và **thời gian theo múi giờ người dùng / test DST, qua ngày**; (6) **xem developer mode/source đúng 19.0**, không đoán XML ID từ tên màn hình; (7) **không dùng uninstall như rollback dữ liệu**. | `CUSTOMIZATION_GUIDE.md` Mục 3–7; `Documents/CUSTOMIZATION.md` Mục 3; `IMPLEMENTATION_AUDIT.md`; `PULL_REQUEST_TEMPLATE.md`; `G0` Mục 5, 7, 14 | **Mở** — Bổ sung `UV-AI-14` để rà soát toàn bộ schema/XML/test trước khi code. |
| **`CON-12`** | **Hợp đồng tích hợp liên phân hệ ngoài AI / Knowledge:** `Documents/REQUIREMENTS.md` Mục 7 yêu cầu ràng buộc tích hợp rõ cả với **Sign** (cấp đúng phiên bản file cần ký, lưu kết quả dưới phiên bản mới) và **Project / Employees / Discuss** (liên kết hồ sơ với file, không tự mở quyền qua liên kết), có mã hồ sơ nguồn, mã yêu cầu/sự kiện, phiên bản dữ liệu và chống trùng; kết quả chưa xác nhận từ hệ thống ngoài không tự coi là thành công. | `Documents/REQUIREMENTS.md` Mục 7; `G0_TECHNICAL_DESIGN.md` | **Mở** — Ghi nhận phạm vi liên phân hệ để không bỏ sót khi kiểm thử `DOC-AC-03/04/05`. |
| **`CON-13`** | **Lệch tên gợi ý model/group & khóa manifest giữa `CUSTOMIZATION.md` và `G0_TECHNICAL_DESIGN.md`:** `CUSTOMIZATION.md` Mục 2–3 gợi ý model **`erp.documents.ai.proposal/run`** (số nhiều `documents`, có `/run`), group **`erp_documents_student.group_student`**, và tệp manifest **`security/groups.xml`, `security/ir.model.access.csv`, `security/rules.xml`, `views/student_views.xml`, `demo/student_demo.xml`** *(lưu ý manifest mẫu không có `'application': False`, khác snippet Sales ở `CUSTOMIZATION_GUIDE.md`)*; trong khi `G0_TECHNICAL_DESIGN.md` dùng số ít **`erp.document.ai.proposal`** + **`erp.document.job`** và 7 group chi tiết (`group_document_user`..`group_document_admin`). | `Documents/CUSTOMIZATION.md` Mục 2–3; `CUSTOMIZATION_GUIDE.md` Mục 2; `G0_TECHNICAL_DESIGN.md` Mục 5.6, 5.9, 7.1–7.2 | **Mở** — Chốt bộ tên kỹ thuật duy nhất (`erp.document.*` vs `erp.documents.*`, `job` vs `run`, vai trò của `group_student`), khóa XML filenames/thứ tự nạp và `'application': False` trước khi code (`UV-AI-15`). |

---

## 3. Phân tích riêng từng bài toán AI

### 3.1. `DOC-AI-01` (`DOC-MF-06`) — Phân loại tài liệu và đề xuất thư mục

- **Chủ sở hữu:** Nguyễn Trọng Sơn (Increment 1 — MVP).
- **Dẫn chứng chính thức (`REFERENCE_SOURCES.md`):** **`ODOO-SORT`** — Odoo 19 Documents / AI: `AI document sort` (`https://www.odoo.com/documentation/19.0/applications/productivity/ai/document_sort.html`). *Giới hạn: nguồn chứng minh hành vi tham khảo; model tự huấn luyện, cách gán nhãn và ngưỡng là yêu cầu ERP.Core.*
- **Điểm kích hoạt (`DOC-MF-06`):** Người dùng yêu cầu gợi ý tại **`DOC-MF-01/02`**; **batch chỉ được chạy theo lịch/phạm vi đã duyệt**.
- **Đầu vào:**
  - HTTP Request (`POST /v1/classify`): `request_id`, `idempotency_key`, `ai_task` (`"classify"`), `document_id`, `version_id`, `input_snapshot_hash`, `cutoff_timestamp`, `text`, `layout`, `model_version`, `taxonomy_version`, `allowed_folders`.
  - Lưu kèm trong `input_snapshot` phía Odoo (`G0` Mục 11.5 + `SYS-01`): `sha256`, `version_no`, `parser_version`, `tokenizer_version` (`CON-10`), `requester_id`, `company_id`, `checkpoint_checksum`.
- **Đầu ra (`POST /v1/classify`):** `request_id`, `input_snapshot_hash`, `model_version`, `checkpoint_checksum`, `status`, `confidence` (`Float` `[0.0, 1.0]`), `source_spans`, `abstained` (`Boolean`), `unknown_reason`, `error_code`, `doc_type`, `folder_candidates`. *(Đề xuất chốt `CON-04`: bổ sung `taxonomy_version` & `parser_version` trong response để khớp `RQ-04` `source/schema version`.)*
- **Hướng mô hình tự học (`DOC-AI-01-RQ-02`, `CUSTOMIZATION.md` Mục 4):** Fine-tune *hierarchical classifier* cho loại/folder; tách taxonomy mới và ngưỡng reject. Kiến trúc cụ thể và backbone **chưa chốt**, đang **`BLOCKED FOR TRAINING`**.
- **Ca khó bắt buộc (`DOC-AI-01-RQ-05` + `DATA-04`):** File chứa nhiều loại; scan lỗi; folder đổi tên; nhầm hóa đơn–đơn mua; không có quyền thư mục đích; nhóm mới, nhãn hiếm, dữ liệu thiếu, thay đổi phân bố. Kiểm thử tổ hợp **≥ 2 ca khó đồng thời**.
- **Ràng buộc nghiệp vụ & feedback (`RQ-08`, `DOC-MF-06` bước 8):** Đề nghị di chuyển có preview và quyền đích; không tự chia sẻ hoặc thay ACL; giữ trạng thái đề nghị và chứng từ gốc riêng; **`feedback` chỉ đưa vào bộ dữ liệu phiên bản sau khi review**.

### 3.2. `DOC-AI-02` (`DOC-MF-07`) — Trích xuất metadata theo schema

- **Chủ sở hữu:** Nguyễn Trọng Sơn (Increment 2 — bắt buộc trong phạm vi cuối cùng).
- **Dẫn chứng chính thức (`REFERENCE_SOURCES.md`):** **`SAP-DOC`** — SAP Document AI: `Schema Configuration` (`https://help.sap.com/docs/document-information-extraction/document-information-extraction/using-schema-configuration`). *Giới hạn: chỉ tham khảo schema/hành vi trích xuất; không gọi SAP Document AI.*
- **Điểm kích hoạt (`DOC-MF-07`):** Người dùng yêu cầu gợi ý tại **`DOC-MF-02/03`**; **batch chỉ được chạy theo lịch/phạm vi đã duyệt**.
- **Đầu vào:**
  - HTTP Request (`POST /v1/extract`): `request_id`, `idempotency_key`, `ai_task` (`"extract"`), `document_id`, `version_id`, `input_snapshot_hash`, `cutoff_timestamp`, `text`, `layout`, `model_version`, `schema_version`, `schema_definition`.
  - Lưu kèm trong `input_snapshot` phía Odoo: `sha256`, `version_no`, `parser_version`, `tokenizer_version` (`CON-10`), `requester_id`, `company_id`, `checkpoint_checksum`.
- **Đầu ra (`POST /v1/extract`):** `request_id`, `input_snapshot_hash`, `model_version`, `checkpoint_checksum`, `status`, `confidence` (`Float` `[0.0, 1.0]`), `source_spans`, `abstained` (`Boolean`), `unknown_reason`, `error_code`, `extracted_fields`, `field_confidence`, `field_source_spans`, `missing_fields`, `validation_warnings`. *(Đề xuất chốt `CON-04`: bổ sung `schema_version` & `parser_version` trong response để khớp `RQ-04`.)*
- **Hướng mô hình tự học (`DOC-AI-02-RQ-02`, `CUSTOMIZATION.md` Mục 4):** Fine-tune span/layout extractor hoặc schema-conditioned decoder; normalize theo loại trường. Model cụ thể **chưa chốt**, đang **`BLOCKED FOR TRAINING`**.
- **Ca khó bắt buộc (`DOC-AI-02-RQ-05` + `DATA-04`):** Ngày mơ hồ; nhiều bên ký; bảng lặp nhiều dòng (`row alignment`); trường không tồn tại (`missing_fields` / `null`); phủ định, mâu thuẫn, đối tượng gần tên; parser làm mất công thức hoặc lệch số học. Kiểm thử tổ hợp **≥ 2 ca khó đồng thời**.
- **Ràng buộc nghiệp vụ & feedback (`RQ-08`, `DOC-MF-07` bước 8):** Kiểm tra định dạng, `currency`/rounding và tổng tiền là **validator độc lập**. Metadata AI chỉ là bản nháp theo version (`document_id`, `version_id`, `schema_id`, `proposal_id`); sau khi `Reviewer` duyệt mới lưu vào `erp.document.metadata`; không thay file gốc, không suy diễn trường không có nguồn; **`feedback` chỉ vào bộ dữ liệu phiên bản sau khi review**.

### 3.3. Bảng tổng hợp đối chiếu hai bài toán (`Documents/REQUIREMENTS.md` Mục 13, `CUSTOMIZATION.md` Mục 4 & `AI_REQUIREMENTS_STANDARD.md`)

| Hạng mục | `DOC-AI-01` (`DOC-MF-06` / `DOC-AC-06`) | `DOC-AI-02` (`DOC-MF-07` / `DOC-AC-07`) |
| :--- | :--- | :--- |
| **Nguồn tham chiếu chính thức** | `ODOO-SORT` (Odoo 19 Documents / AI) | `SAP-DOC` (SAP Document AI — Schema Configuration) |
| **Route nội bộ (`documents-ai`)** | `POST /v1/classify` (`ai_task = "classify"`) | `POST /v1/extract` (`ai_task = "extract"`) |
| **Điểm kích hoạt / Increment** | `DOC-MF-01/02` (Increment 1 — **MVP**); batch theo lịch/phạm vi đã duyệt | `DOC-MF-02/03` (Increment 2 — **Bắt buộc cuối cùng**); batch theo lịch/phạm vi đã duyệt |
| **Dữ liệu sàn (`RQ-03`, `DATA-04`)** | ≥ 2.000 đối tượng độc lập; ≥ 100/lớp nghiệp vụ; ≥ 30/lớp test; group split 70/15/15 (chống trùng hash); task có kết quả tương lai phải split theo thời gian & đủ horizon, censor mẫu chưa đủ quan sát; slice rare/unknown/cold-start; kiểm chéo ≥ 20% nhãn chủ quan | ≥ 500 tài liệu/record độc lập; ≥ 20 biến thể layout/schema/ngữ cảnh; ≥ 100 tài liệu test (gồm ≥ 5 biến thể chưa thấy); group split 70/15/15 trước augment/OCR biến thể; nhãn field/value/span + absent người xác nhận |
| **2 Baseline (`RQ-06`, `EXP-02`)** | (1) Keyword/template rules; (2) TF-IDF classifier *(cùng split/input/candidate pool/ngân sách tuning)* | (1) Regex/template extraction; (2) Model nền chưa fine-tune *(cùng split/input/ngân sách tuning)* |
| **2 Ablation (`EXP-03`)** | `G0` đề xuất: (1) Bỏ đặc trưng layout; (2) Bỏ thông tin hierarchical folder-ranking *(không chỉ đổi seed; dùng chung backbone phải tắt riêng phần học từng task)* | `G0` đề xuất: (1) Bỏ thông tin layout; (2) Bỏ schema conditioning *(không chỉ đổi seed; phải khớp kiến trúc cuối)* |
| **Ngưỡng chất lượng (`RQ-07`, Mục 5)** | **Classification:** Macro-F1 ≥ 0,75; Recall từng lớp nghiệp vụ ≥ 0,60; ECE ≤ 0,10 (binning đã chốt); báo cáo **PR-AUC lớp hiếm, Brier, coverage khi abstain**; cải thiện **≥ 5 điểm %** so với baseline mạnh nhất; **CI 95% bootstrap** & **3 seed** | **Extraction:** Macro field/span F1 ≥ 0,85; bảng nhiều dòng: **báo cáo `cell F1 ≥ 0,75` và `row alignment accuracy`**; validator độc lập (định dạng, `currency`, tổng tiền); cải thiện **≥ 5 điểm %** so với baseline mạnh nhất; báo cáo theo từng schema & ca khó; **CI 95% bootstrap** & **3 seed** |
| **Ngoại lệ gần trần / đổi ngưỡng** | Phải được Leader/chủ nhiệm chốt bằng văn bản **trước train**; không tự hạ sau khi xem test. | Tương tự; không dùng trung bình che slice quan trọng bị hỏng; CI chồng nhau không tuyên bố chắc chắn hơn. |
| **Nghiệm thu (`RQ-10`, `SYS-05`)** | ≥ 30 ca tích hợp đủ 10 nhóm + 2 ca khó có test data; ≥ 20 lỗi thật *(tách dev/test)*; chạy lại từ checkout sạch; demo chấp nhận/từ chối & model down; đủ `G0–G4` | ≥ 30 ca tích hợp đủ 10 nhóm + 2 ca khó có test data; ≥ 20 lỗi thật *(tách dev/test)*; chạy lại từ checkout sạch; demo chấp nhận/từ chối & model down; cấm output ghi cứng/screenshot; đủ `G0–G4` |

### 3.4. Truy vết gọn 20 mã `RQ-AI` (`Documents/REQUIREMENTS.md` Mục 13)

| Nhóm `RQ` | Nội dung kiểm chứng (`DOC-AI-01` / `DOC-AI-02`) | Mục hiện thực trong tài liệu này |
| :--- | :--- | :--- |
| **`RQ-01`** — Dữ liệu & nhãn | Manifest, nguồn/quyền, target do người xác nhận (`unknown`/ACL đích cho `AI-01`; ≥ 3 schema có trường bắt buộc/lặp/thiếu cho `AI-02`) | Mục 3.1–3.2, 4.2, 5, 9.2–9.3 |
| **`RQ-02`** — Model tự học | Hierarchical classifier (`AI-01`) / span-layout hoặc schema-conditioned decoder (`AI-02`); nộp train code, loss, config, seed, checksum, checkpoint/adapter | Mục 3.1–3.2, 9.3 *(đang `BLOCKED FOR TRAINING`)* |
| **`RQ-03`** — Quy mô & split | Sàn 2.000 (`AI-01`) / 500 + 20 biến thể + 100 test gồm 5 chưa thấy (`AI-02`), group split 70/15/15, chống leakage theo `DATA-01..04` | Mục 3.3, 9.2–9.3 |
| **`RQ-04`** — Output & giải thích | Đủ `input_snapshot`, `cutoff`, `model_version`, `source/schema version`, `confidence`, `source_spans`, `abstained` / `unknown_reason` | Mục 6.1, 6.3–6.4 (`CON-04`, `CON-10`) |
| **`RQ-05`** — Độ khó bắt buộc | 5 ca khó riêng mỗi task + tổ hợp ≥ 2 ca khó cùng xuất hiện có test data & kết quả mong đợi | Mục 3.1–3.2, 10.1–10.2 |
| **`RQ-06`** — So sánh công bằng | 2 baseline cố định + ≥ 2 ablation theo `EXP-03` trên cùng split/input/ngân sách | Mục 3.3, 9.3 |
| **`RQ-07`** — Chất lượng định lượng | Nhóm `Classification` (`AI-01`) và `Extraction` (`AI-02`) theo Mục 5 chuẩn AI | Mục 3.3 |
| **`RQ-08`** — Gắn vào nghiệp vụ | `DOC-MF-01/02` (`AI-01`) & `DOC-MF-02/03` (`AI-02`), preview/nháp, không tự đổi ACL/file gốc, con người duyệt | Mục 3.1–3.2, 7.1–7.2 |
| **`RQ-09`** — Nội bộ & vận hành | `SYS-01..04`, `LOCAL-01..03`, idempotency, retry/timeout/failed, registry/checksum, stale source/ACL | Mục 6.2, 6.5, 7.2, 8.1–8.2 |
| **`RQ-10`** — Bằng chứng nghiệm thu | ≥ 30 ca tích hợp, ≥ 20 lỗi thật, tái lập checkout sạch, demo duyệt/từ chối/model down, đủ `G0–G4` | Mục 9.4, 10.1–10.2 |

---

## 4. Phối hợp với Hưng — Taxonomy và Danh mục Thư mục (`KAN-26`, `KAN-34`)

Trong `MF01_FOLDER_VALIDATION.md` (`KAN-34`) và `G0_TECHNICAL_DESIGN.md` Mục 5.1, model **`erp.document.folder`** gồm `name`, `parent_id`, `parent_path`, `child_ids`, `owner_id`, `company_id`, `document_ids`, `active` (cấm vòng lặp, cấm quan hệ khác công ty, chặn xóa vĩnh viễn khi còn thư mục con/tài liệu, ưu tiên `active=False`). Cây thư mục trong `MF01_FOLDER_VALIDATION.md` và bảng taxonomy trong `AI_REQUIREMENTS.md` (`KAN-26`) đều đang ở trạng thái **dự thảo**, chưa phải taxonomy chính thức (`UV-06`, `G0-03`, `CON-08`).

### 4.1. 5 điểm bắt buộc chốt giữa Sơn và Hưng

1. **Hợp nhất cây thư mục chính thức (`CON-08`):** Thống nhất giữa bảng `KAN-26` (`/Legal/Contracts`, `/HR/Records`, `/Purchasing/Orders`, `/Operations/Delivery`, `/Finance/Payments`, `/Internal/General`) và cây minh họa `KAN-34` (`Finance/{Invoices, Financial Reports}`, `Human Resources/{Employee Records, Recruitment}`, `Contracts/{Supplier Contracts, Customer Contracts}`, `Projects/{Project A, Project B}`).
2. **Ánh xạ `doc_type → folder_id`:** Chốt lớp nào ánh xạ 1–1 và lớp nào tách 1–N (như `contract` → `Supplier Contracts` / `Customer Contracts`).
3. **Định danh ổn định:** Đường dẫn dựa trên định danh thư mục ổn định (`folder_id`, kiểm chứng `parent_path` trên Odoo 19.0 — `UV-02`); đổi tên thư mục không được làm hỏng ánh xạ đề xuất. *(Kiểm thử bằng fixture logic `root → research → papers` và vòng lặp 2 nút `root ↔ papers` trong `Documents/EXAMPLES.md` — không dùng làm dataset train AI.)*
4. **Xử lý `unknown`/mơ hồ & chính sách `company_id`:** Tài liệu `unknown` hoặc `abstained = true` giữ nguyên thư mục hay đưa về thư mục chờ; chốt việc cho phép hay cấm thư mục không gắn `company_id`.
5. **Giới hạn gợi ý theo ACL:** AI chỉ xếp hạng trong `allowed_folders` đã lọc theo quyền và `company_id`; không làm lộ tên/ID thư mục ngoài quyền (`TC-04`, `SEC-R05`).

### 4.2. Taxonomy đề xuất (`taxonomy_version: v1.0-draft` — `[Chốt với Hưng ở G0]`)

- **Định dạng đầu vào (`G0` Mục 8.2 & `AI_REQ` Mục 4.2):** `.pdf` (text-based và scan đã qua OCR), `.docx`, `.md`, `.txt`; cấu hình phát triển đề xuất: `20 MiB`, tối đa `100` trang cho AI *(cấu hình dự án đề xuất, không phải ngưỡng nghiệm thu giảng viên)*.

| `doc_type` | Tên tiếng Việt | Thư mục mặc định `AI_REQ` (`KAN-26`) | Đối chiếu cây minh họa Hưng (`KAN-34`) | Liên kết `DOC-AI-02` |
| :--- | :--- | :--- | :--- | :--- |
| `invoice` | Hóa đơn | `/Finance/Invoices` | Khớp trực tiếp (`Finance/Invoices`) | **Schema 1 (Bắt buộc)** |
| `purchase_order` | Đơn mua hàng (PO) | `/Purchasing/Orders` | Chưa có nhánh `Purchasing` *(cần chốt)* | **Schema 2 (Bắt buộc)** |
| `contract` | Hợp đồng | `/Legal/Contracts` | Lệch nhánh (`Contracts/Supplier` & `Customer`, không có `Legal`) | **Schema 3 (Bắt buộc)** |
| `delivery_note` | Phiếu giao / Bàn giao | `/Operations/Delivery` | Chưa có nhánh `Operations` *(cần chốt)* | Ngoài 3 schema ban đầu |
| `payment_voucher` | Chứng từ thanh toán | `/Finance/Payments` | Chưa có (`Financial Reports` khác nhóm) | Ngoài 3 schema ban đầu |
| `hr_record` | Hồ sơ nhân sự | `/HR/Records` | Lệch tên (`Human Resources/Employee Records` & `Recruitment`) | Ngoài 3 schema ban đầu |
| `internal_memo` | Tài liệu nội bộ | `/Internal/General` | Lệch tên/mục đích (`Projects/Project A, B`) | Ngoài 3 schema ban đầu |
| `unknown` | Không xác định | *(Không đề xuất)* | Chờ chốt Inbox/giữ nguyên | Không áp schema |

> **Lưu ý về dữ liệu mẫu:** 9 dòng `SMP-01..SMP-09` trong `AI_REQUIREMENTS.md` Mục 4.3 và các JSON cây thư mục trong `Documents/EXAMPLES.md` chỉ là **ví dụ minh họa / fixture logic**, **không** được tính là dataset huấn luyện hay kiểm thử (`DATA-01`). Nếu tách nhánh sâu hơn, mỗi lớp nghiệp vụ đều phải đạt sàn ≥ 100 mẫu độc lập (≥ 30 mẫu test).

---

## 5. Đặc tả 3 Schema Metadata ứng viên (`DOC-AI-02`)

Các tên trường gốc dưới đây đã **khớp trực tiếp với `G0_TECHNICAL_DESIGN.md` Mục 13.1–13.3** (các trường tùy chọn mở rộng và quy tắc kiểm tra đánh dấu `[Chốt ở G0]`). Lưu trong model `erp.document.metadata.schema` (`name`, `code`, `doc_type`, `version`, `definition`, `active`).

> **Tuân thủ `REQUIREMENTS.md`, `Documents/REQUIREMENTS.md` & `CUSTOMIZATION_GUIDE.md`:** Không tự đặt quy tắc **approval, thuế, SLA, số ngày retention hoặc điều kiện pháp lý** khi chưa có dẫn chứng hoặc chốt `G0`. Kiểm tra định dạng, **`currency`/rounding (không cố định 2 số lẻ cho mọi currency)** và tổng tiền được triển khai dưới dạng **validator độc lập**.

### 5.1. Schema 1: `invoice` (`code: invoice`, `version: 1.0-draft`)

| Nhóm | Trường | Kiểu dữ liệu (`G0` Mục 13.1) | Quy tắc / Xử lý thiếu nguồn |
| :--- | :--- | :--- | :--- |
| Trường gốc G0 | `invoice_number` | `string` | Bắt buộc nếu có nguồn; giữ nguyên ký hiệu số gốc. |
| Trường gốc G0 | `invoice_date` | `date` (`YYYY-MM-DD`) | Ngày mơ hồ (`dd/mm` vs `mm/dd`) hoặc lệch múi giờ → ghi `validation_warnings`. |
| Trường gốc G0 | `seller_name` | `string` | Tên bên bán hàng. |
| Trường gốc G0 | `buyer_name` | `string` | Tên bên mua; thiếu nguồn → `null` + đưa vào `missing_fields`. |
| Trường gốc G0 | `currency` | `string` (ISO 4217) | Không suy diễn nếu tài liệu không nêu; rounding theo `res.currency` Odoo (`CON-11`). |
| Trường gốc G0 | `total_amount` | `decimal` | `>= 0`; validator độc lập đối chiếu tổng dòng theo rounding `currency`. |
| Lặp (G0) | `line_items` | `repeated object` | `[Chốt ở G0]`: `description`, `quantity`, `unit`, `unit_price`, `tax_rate` *(không tự đặt luật thuế)*, `line_total`. Giữ đúng `row alignment`. |
| Tùy chọn mở rộng | `seller_tax_id`, `buyer_tax_id`, `subtotal_amount`, `vat_amount`, `due_date`, `po_reference` | `string\|decimal\|date\|null` | `[Chốt ở G0 — không tự đặt luật thuế/pháp lý]`; không có bằng chứng → `null` + `missing_fields`. |

### 5.2. Schema 2: `purchase_order` (`code: purchase_order`, `version: 1.0-draft`)

| Nhóm | Trường | Kiểu dữ liệu (`G0` Mục 13.2) | Quy tắc / Xử lý thiếu nguồn |
| :--- | :--- | :--- | :--- |
| Trường gốc G0 | `po_number` | `string` | Mã đơn mua hàng. |
| Trường gốc G0 | `order_date` | `date` (`YYYY-MM-DD`) | Kiểm tra ngày mơ hồ tương tự Schema 1. |
| Trường gốc G0 | `supplier_name` | `string` | Tên nhà cung cấp. |
| Trường gốc G0 | `buyer_name` | `string` | Tên bên mua. |
| Trường gốc G0 | `currency` | `string` (ISO 4217) | Đơn vị tiền tệ thể hiện trên PO; rounding theo `res.currency`. |
| Trường gốc G0 | `total_amount` | `decimal` | `>= 0`; validator độc lập đối chiếu tổng `line_items` nếu đủ dữ kiện. |
| Lặp (G0) | `line_items` | `repeated object` | `[Chốt ở G0]`: `item_code`, `description`, `quantity`, `unit`, `unit_price`, `line_total`, `requested_delivery_date`. |
| Tùy chọn mở rộng | `supplier_tax_id`, `buyer_tax_id`, `expected_delivery_date`, `delivery_address`, `payment_terms` | `string\|date\|null` | `[Chốt ở G0 — không tự đặt luật thuế/approval/SLA]`; nếu có `expected_delivery_date` → kiểm `>= order_date`. |

### 5.3. Schema 3: `contract` (`code: contract`, `version: 1.0-draft`)

| Nhóm | Trường | Kiểu dữ liệu (`G0` Mục 13.3) | Quy tắc / Xử lý thiếu nguồn |
| :--- | :--- | :--- | :--- |
| Trường gốc G0 | `contract_number` | `string` | Số hiệu hợp đồng. |
| Trường gốc G0 | `contract_date` | `date` (`YYYY-MM-DD`) | Ngày ký/lập hợp đồng; phân biệt với `effective_date`. |
| Lặp (G0) | `party_names` | `repeated string` | Danh sách tên các bên ký (hỗ trợ ≥ 2 bên, nhiều bên ký). *(Nếu cần tách `tax_id`/`representative` thành object → `[Chốt ở G0]`.)* |
| Trường gốc G0 | `effective_date` | `date` (`YYYY-MM-DD`) | Ngày có hiệu lực. |
| Trường gốc G0 | `expiration_date` | `date\|null` | Nếu có → kiểm `>= effective_date`; thiếu → `null` + `missing_fields`. |
| Trường gốc G0 | `contract_value` | `decimal\|null` | Thiếu nguồn (ví dụ hợp đồng nguyên tắc/NDA) → `null` + `missing_fields`. |
| Trường gốc G0 | `currency` | `string\|null` | Đi kèm `contract_value`; không suy diễn khi thiếu nguồn. |
| Tùy chọn mở rộng | `contract_type`, `subject`, `payment_milestones` | `string\|repeated object\|null` | `[Chốt ở G0 — không tự đặt điều kiện pháp lý]`. |

---

## 6. Giao diện Tích hợp, Chuẩn tên trường & Hợp đồng JSON (`G0` Mục 11)

### 6.1. Bảng khóa chuẩn tên trường (đối chiếu `G0_TECHNICAL_DESIGN.md` & `AI_REQUIREMENTS.md`)

| Ý nghĩa khái niệm | Tên chuẩn duy nhất dùng trong tài liệu này | Tên cũ / không trộn lẫn (`CON-06`) | Bằng chứng từ tài liệu gốc & Ghi chú |
| :--- | :--- | :--- | :--- |
| Hash SHA-256 của tệp gốc | **`sha256`** | `file_sha256`, `checksum_sha256` | Khớp `erp.document.version.sha256` (`G0` Mục 5.3) và `DOC-RQ-CORE-02`. Giữ riêng `input_snapshot_hash` và `checkpoint_checksum`. HTTP Mục 11.2 chưa liệt kê `sha256` — xem `CON-03`. |
| Nhãn loại tài liệu dự đoán | **`doc_type`** | `predicted_doc_type` | Khớp `G0` Mục 11.3 và `erp.document.doc_type`. |
| Cờ AI từ chối đưa dự đoán | **`abstained`** (`Boolean`) | `abstain`, đưa `abstained` vào `error_code` | Khớp `G0` Mục 11.3 (`abstained`, kèm `unknown_reason`), Mục 5.6 (`state = 'abstained'`) và `MAIN_FLOWS.md` Mục 9.4. |
| Mã lỗi thực thi / suy luận | **`error_code`** (`string\|null`) | `error` (object), `ERR_*` | Khớp `G0` Mục 11.3–11.4 (9 mã chữ thường) và `erp.document.job.error_code` + `error_message`. |
| Dẫn chứng vị trí gốc | **`source_spans`** (chung) & **`field_source_spans`** (`DOC-AI-02`) | `provenance` | Khớp `G0` Mục 11.3, Mục 5.6 và Mục 5.8. |
| Điểm độ tin cậy | **`confidence`** (**`Float` `[0.0, 1.0]`**) & **`field_confidence`** (số ít) | `confidence` dạng object, `field_confidences` | Khớp `G0` Mục 5.6 (`Float`) và Mục 11.3. Cấu trúc map `{ "<field>": <float> }` cho `field_confidence` cần khóa trong `G0`. |
| Đường dẫn thư mục & dấu thời gian | **`parent_path`** *(ORM)*; `cutoff_timestamp` *(HTTP)* / `cutoff` *(ORM)* | `path`, `processed_at` | Khớp `G0` Mục 5.1, 5.6, 11.2–11.3 (`CON-04`, `CON-06`). |
| Phiên bản tokenizer & nguồn/schema | **`tokenizer_version`**, **`parser_version`**, **`taxonomy_version`/`schema_version`** *(đề xuất bổ sung response — `CON-04`, `CON-10`)* | *(Chưa có đủ trong `G0` response)* | Bắt buộc truy vết theo `SYS-01` và `DOC-AI-01/02-RQ-04`. |

### 6.2. Kiến trúc dịch vụ nội bộ (`G0` Mục 11.1 & `LOCAL-01..02`)

- **Tên service nội bộ (Docker network riêng, không mở host port công khai):** `documents-ai`
- **Endpoint nội bộ:** `http://documents-ai:8000` (dùng internal service credential, **không commit secrets vào GitHub**; allowlist cố định theo service/port, **không** cho nhập URL tùy ý trong Settings — `LOCAL-02`).
- **Routes:** `GET /health`, `POST /v1/classify`, `POST /v1/extract`
- **Model registry (`LOCAL-01`, `SYS-04`):** Ghi rõ tên service, **chủ vận hành**, image/model checksum, phiên bản tokenizer/adapter và mạng cho phép (*"không có API key" hoặc IP private không chứng minh endpoint thuộc nhóm*).
- **Phân tách trách nhiệm:** `documents-ai` chỉ nạp checkpoint local, suy luận và trả JSON có cấu trúc; **không** ghi trực tiếp vào DB Odoo và **không** lưu tệp gốc làm nguồn sự thật. Odoo quản lý nguồn, ACL, snapshot, job *(lưu ý `CON-13`: chốt tên `erp.document.ai.proposal` + `erp.document.job` vs gợi ý `erp.documents.ai.proposal/run` của `CUSTOMIZATION.md`)*, duyệt của `Reviewer`, kiểm tra hợp lệ, áp dụng nghiệp vụ và `erp.document.audit.log`.

### 6.3. Request JSON (`Odoo → documents-ai` — khớp `G0` Mục 11.2)

**`POST /v1/classify` (`DOC-AI-01`):**

```json
{
  "request_id": "req-20261227-0001",
  "idempotency_key": "doc:102:ver:3:classify:tax:v1.0:snap:a9f3c1e7",
  "ai_task": "classify",
  "document_id": 102,
  "version_id": 305,
  "input_snapshot_hash": "sha256:a9f3c1e7...",
  "cutoff_timestamp": "2026-12-27T07:00:00Z",
  "text": "HÓA ĐƠN GIÁ TRỊ GIA TĂNG...",
  "layout": {
    "pages": [
      { "page": 1, "tokens": [{ "text": "HÓA", "char_start": 0, "char_end": 3, "bbox": null }] }
    ]
  },
  "model_version": "tbd-unselected",
  "taxonomy_version": "v1.0-draft",
  "allowed_folders": [
    { "folder_id": 12, "parent_id": 4, "parent_path": "1/4/12/", "display_path": "Finance/Invoices" }
  ]
}
```

**`POST /v1/extract` (`DOC-AI-02`):** thay `"ai_task"` thành `"extract"` và thay `taxonomy_version` + `allowed_folders` bằng:

```json
{
  "schema_version": "1.0-draft",
  "schema_definition": {
    "code": "invoice",
    "doc_type": "invoice",
    "fields": { "...": "Định nghĩa JSON Schema tương ứng Mục 5" }
  }
}
```

*(Ghi chú `CON-03`, `CON-04`, `CON-10`: `sha256`, `version_no`, `parser_version`, `tokenizer_version`, `requester_id`, `company_id` được chốt bất biến trong `erp.document.ai.proposal.input_snapshot` phía Odoo; đề xuất bổ sung `tokenizer_version` và `source/schema version` vào ORM/HTTP response khi chốt `G0`.)*

### 6.4. Response JSON (`documents-ai → Odoo` — khớp `G0` Mục 11.3)

**Phản hồi `DOC-AI-01`:**

```json
{
  "request_id": "req-20261227-0001",
  "input_snapshot_hash": "sha256:a9f3c1e7...",
  "model_version": "tbd-unselected",
  "checkpoint_checksum": "sha256:tbd",
  "status": "proposed",
  "confidence": 0.93,
  "source_spans": [
    { "page": 1, "char_start": 0, "char_end": 24, "token_start": 0, "token_end": 5, "excerpt": "HÓA ĐƠN GIÁ TRỊ GIA TĂNG" }
  ],
  "abstained": false,
  "unknown_reason": null,
  "error_code": null,
  "doc_type": "invoice",
  "folder_candidates": [
    { "folder_id": 12, "display_path": "Finance/Invoices", "confidence": 0.91 }
  ]
}
```

**Phản hồi `DOC-AI-02`:**

```json
{
  "request_id": "req-20261227-0002",
  "input_snapshot_hash": "sha256:a9f3c1e7...",
  "model_version": "tbd-unselected",
  "checkpoint_checksum": "sha256:tbd",
  "status": "proposed",
  "confidence": 0.91,
  "source_spans": [
    { "page": 1, "char_start": 40, "char_end": 45, "token_start": 10, "token_end": 10, "excerpt": "00412" }
  ],
  "abstained": false,
  "unknown_reason": null,
  "error_code": null,
  "extracted_fields": {
    "invoice_number": "00412",
    "invoice_date": "2026-05-12",
    "seller_name": "Công ty TNHH ABC",
    "buyer_name": null,
    "currency": "VND",
    "total_amount": 45000000,
    "line_items": []
  },
  "field_confidence": {
    "invoice_number": 0.96,
    "invoice_date": 0.89,
    "buyer_name": 0.0
  },
  "field_source_spans": {
    "invoice_number": [
      { "page": 1, "char_start": 40, "char_end": 45, "token_start": 10, "token_end": 10, "excerpt": "00412" }
    ]
  },
  "missing_fields": ["buyer_name"],
  "validation_warnings": ["missing_evidence: buyer_name"]
}
```

### 6.5. Bộ mã lỗi chuẩn (`G0` Mục 11.4)

`abstained = true` là kết quả hợp lệ của mô hình (**không** phải `error_code` — `CON-06`). Khi có lỗi thực thi, `error_code` nhận một trong 9 giá trị sau:

| `error_code` | Ý nghĩa | Hướng xử lý phía Odoo (`erp.document.job`) |
| :--- | :--- | :--- |
| `invalid_input` | Dữ liệu đầu vào thiếu/sai kiểu hoặc parser chưa đủ dữ kiện | Không retry; ghi `failed` kèm `error_message` đã sanitize. |
| `invalid_taxonomy` | Phiên bản taxonomy không tồn tại/không khớp | Không retry; đồng bộ lại cấu hình taxonomy. |
| `invalid_schema` | Định nghĩa hoặc phiên bản schema không hợp lệ | Không retry; đồng bộ lại `erp.document.metadata.schema`. |
| `permission_denied` | Không đủ quyền service nội bộ hoặc phạm vi dữ liệu | Không retry; ghi `failed` và log bảo mật. |
| `stale_snapshot` | Snapshot/phiên bản cũ hơn hiện hành | Đánh dấu proposal `expired`; không ghi đè bản hiện hành. |
| `model_unavailable` | Checkpoint hoặc service chưa sẵn sàng | Retry tạm thời có giới hạn; không cloud fallback (`LOCAL-01`). |
| `timeout` | Quá `120` giây đề xuất | Retry tạm thời có giới hạn; hết lượt ghi `failed`; không cloud fallback. |
| `invalid_response` | JSON phản hồi sai cấu trúc hoặc gợi ý thư mục ngoài `allowed_folders` | Từ chối kết quả; ghi `failed` (chống rò rỉ ACL). |
| `internal_error` | Lỗi nội bộ chưa phân loại | Retry có giới hạn hoặc ghi `failed` kèm `request_id`. |

---

## 7. Vai trò, Phân quyền, Vòng đời đề xuất và Tích hợp Liên phân hệ

### 7.1. Ánh xạ vai trò & quyền AI (`G0` Mục 7.1–7.3, `SECURITY_AND_ACCEPTANCE.md` & `Documents/REQUIREMENTS.md` Mục 3)

Nhóm quyền đề xuất trong `G0` dùng tiền tố `erp_documents_student.`: `group_document_user`, `group_document_reader`, `group_document_contributor`, `group_document_manager`, `group_document_reviewer`, `group_document_retention_officer`, `group_document_admin`. *(Lưu ý **`CON-11`**: trên Odoo 19.0, `res.groups` dùng **`privilege_id`**, không gắn `category_id` trực tiếp. Lưu ý **`CON-13`**: chốt xem giữ `erp_documents_student.group_student` do `CUSTOMIZATION.md` gợi ý làm group cơ sở hay thay bằng `group_document_user`.)*

| Tác nhân SRS | Ánh xạ kỹ thuật (`G0` Mục 7.2) | Gửi yêu cầu AI (`DOC-AI-01` / `02`) | Duyệt AI (`Review AI`) | Lưu ý cốt lõi |
| :--- | :--- | :---: | :---: | :--- |
| **End-User** | `Reader` | **Không** | **Không** | Chỉ đọc/tìm theo ACL; tải file gốc cần cấp `can_download`. |
| **End-User** | `Contributor` | **Có (theo phạm vi ghi)** | **Không** *(trừ khi có thêm `group_document_reviewer`)* | Không tự mở rộng quyền chia sẻ. |
| **End-User** | `Folder Manager` | **Có (theo phạm vi)** | **Không** *(trừ khi có thêm `group_document_reviewer`)* | Quản lý thư mục/chia sẻ trong phạm vi được giao. |
| **Reviewer** | `group_document_reviewer` + quyền tài nguyên | **Không** *(chỉ từ vai trò Reviewer)* | **Có (theo phạm vi)** | Quyền **yêu cầu AI** và quyền **kiểm duyệt AI** độc lập nhau; khi **áp dụng** phải có đồng thời quyền Reviewer và quyền ghi/di chuyển tương ứng. |
| **Retention Officer** | `group_document_retention_officer` | **Không** | **Không** | Lưu giữ/xóa vĩnh viễn (`CON-02`; không tự đặt số ngày retention khi chưa chốt `G0`). |
| **Administrator** | `group_document_admin` | Cấu hình/giám sát | Không mặc nhiên | Quyền admin cấu hình không vượt qua quy tắc nghiệp vụ; không dùng `sudo()` để né lỗi quyền trong code/test. |
| **Local AI Service** | Identity dịch vụ nội bộ | — | — | Không ghi DB Odoo, không sửa ACL/file gốc. |

### 7.2. Vòng đời đề xuất, 4 điểm kiểm tra quyền & Tích hợp liên phân hệ (`CON-12`)

**Trạng thái `erp.document.ai.proposal.state` (`G0` Mục 5.6 ánh xạ với `SYS-01` — `CON-07`):**

`requested` → `queued` → `running` → `proposed` / `abstained` / `failed` → `accepted` → `applied` *(hoặc `rejected` / `expired`)*

*(Theo `SYS-03` & `DOC-MF-06/07`: UI hiển thị song song dữ liệu gốc và phần đề nghị, nguồn, confidence/uncertainty đã hiệu chuẩn, thông tin thiếu và nút chấp nhận/từ chối; chỉnh sửa lưu ở `reviewed_payload`, không ghi đè `result_payload` gốc; bắt buộc lưu lý do override ở `review_reason`; không tự biến feature attribution thành nguyên nhân; **`feedback` chỉ vào bộ dữ liệu phiên bản sau khi review**.)*

**4 thời điểm kiểm tra lại quyền & trạng thái (`G0` Mục 11.5 ánh xạ 3 mốc `SYS-02`):**

1. **Khi tạo yêu cầu** *(mốc 1 `SYS-02`)*: Kiểm tra quyền yêu cầu AI, feature flag đang bật, `company_id`, phiên bản hiện hành, `parse_state = ready`, chốt `input_snapshot_hash` và `expected version`, tạo proposal `requested` và job `queued` cùng `idempotency_key` trong **cùng transaction** (dùng `models.Constraint` ở DB, không tự `env.cr.commit()`; rollback không để job mồ côi).
2. **Trước khi worker thực thi** *(mốc 2 `SYS-02`)*: Atomic claim job (`lease_until`, `execution_token`), kiểm tra lại quyền người yêu cầu và `version_id` chưa bị thay thế/lưu trữ/thu hồi trước khi chuyển `running` và gọi `documents-ai` *(không giữ lock document trong lúc chờ inference)*.
3. **Trước khi lưu/trả kết quả suy luận** *(vế "trả" mốc 3 `SYS-02`)*: Loại bỏ kết quả đến trễ từ `execution_token` hết hạn hoặc **queue delivery lặp**; kiểm tra lại `input_snapshot_hash`, quyền hiện hành, `state` của document và validate thư mục thuộc `allowed_folders` → nếu không hợp lệ chuyển `expired` hoặc `failed`.
4. **Trước khi áp dụng kết quả `Reviewer` đã duyệt** *(vế "áp" mốc 3 `SYS-02`)*: Kiểm tra quyền `Reviewer` + quyền ghi/di chuyển nghiệp vụ, `company_id`, `version_id` hiện hành (`expected version`), chống xung đột khi **hai người chấp nhận cùng một kết quả** (`SYS-02`), chống vòng lặp thư mục (`DOC-AI-01`) hoặc hợp lệ schema (`DOC-AI-02`), đảm bảo apply là idempotent → chuyển `accepted` → `applied` và ghi `erp.document.audit.log`.

**Tích hợp liên phân hệ (`Documents/REQUIREMENTS.md` Mục 7 & `AI_REQ` Mục 5.2):**

- **AI / Knowledge:** Khi tạo phiên bản mới (`DOC-MF-03`), đổi chia sẻ (`DOC-MF-04`) hoặc lưu trữ/thu hồi/xóa (`DOC-MF-05`), chuyển đề xuất chưa áp dụng thành `expired` và phát sự kiện (`document_id`, `version_id`, `event_id` chống trùng) để cập nhật/dọn chỉ mục. Dù dọn vector trễ/lỗi, truy xuất vẫn kiểm tra quyền trực tiếp tại hồ sơ gốc (`DOC-RQ-CORE-05`, `SEC-R02`).
- **Sign:** Cấp đúng phiên bản file cần ký và lưu kết quả đã ký dưới **phiên bản mới** (không ghi đè bản gốc).
- **Project / Employees / Discuss:** Liên kết hồ sơ nghiệp vụ với tài liệu nhưng **không tự mở quyền** qua liên kết.
- **Quy tắc chung:** Trao đổi có mã hồ sơ nguồn, mã yêu cầu/sự kiện, phiên bản dữ liệu; chống xử lý trùng; khi phân hệ phụ thuộc tắt/lỗi, hiển thị lý do và giữ trạng thái đối soát được.

---

## 8. Quy ước Kỹ thuật Dùng chung, `DOC-RQ-CORE-01..05` & Tuân thủ Local-Only

### 8.1. Hợp đồng `DOC-RQ-CORE-01..05`, Manifest khởi điểm & Quy ước kỹ thuật Odoo 19.0

| Mã `RQ-CORE` | Hợp đồng bắt buộc ảnh hưởng trực tiếp tới `DOC-AI-01` / `02` |
| :--- | :--- |
| `DOC-RQ-CORE-01` (`MF-01`) | Cấm cycle, kiểm tra quyền nguồn/đích & inheritance trước move; AI không tự đổi ACL khi đề nghị folder. *(Kiểm thử bằng fixture logic `root → research → papers` và vòng lặp 2 nút `root ↔ papers` — assert record/state/quan hệ không bị thay sai khi fail.)* |
| `DOC-RQ-CORE-02` (`MF-02`) | Lưu tệp riêng tư, `sha256`, `parser_version`, parse nền, sanitize Markdown; lỗi không công bố text hỏng; HTML/script trong Markdown không được chạy. |
| `DOC-RQ-CORE-03` (`MF-03`) | Version bất biến, unique `(document_id, version_no)` (qua `models.Constraint` Odoo 19.0), cập nhật `current_version_id` nguyên tử; parse/AI chậm bản cũ không ghi đè bản mới. |
| `DOC-RQ-CORE-04` (`MF-04`) | ACL áp dụng nhất quán ở search, preview, raw download, export và cache (gắn phạm vi); đổi ID trên URL download không mở file khác chủ; thu hồi share vô hiệu cả search và cache; **user B cùng group không đọc được bản của A nếu policy owner-only**. |
| `DOC-RQ-CORE-05` (`MF-05`) | Thu hồi quyền trước dọn index; **không tự đặt số ngày retention**; xóa có đối soát; file thu hồi không còn dùng cho RAG kể cả vector chưa dọn; job retry không hồi sinh file. |

**Manifest khởi điểm (`Documents/CUSTOMIZATION.md` Mục 2 — cần tạo file thật và đối chiếu `CON-13` trước install):**

```python
{
    'name': 'ERP Documents Student',
    'version': '19.0.1.0.0',
    'license': 'LGPL-3',
    'depends': ['base', 'mail'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'security/rules.xml',
        'views/student_views.xml',
    ],
    'demo': ['demo/student_demo.xml'],
    'installable': True,
}
```

- Thứ tự nạp bắt buộc: **`groups → ACL → rules → views`** phải khớp chính xác XML ID. Với extension chỉ thêm field vào model native, dùng ACL/rule native (không thêm ACL rộng vào model cũ cho tiện). *(Xác nhận `'application': False` theo `CUSTOMIZATION_GUIDE.md` khi chốt `CON-13`.)*

**Quy ước hàng đợi, vận hành & hiệu năng (`CUSTOMIZATION_GUIDE.md`, `CUSTOMIZATION.md`, `EXAMPLES.md`, `SYS-04`, `Documents/REQUIREMENTS.md` Mục 8):**

- **Hàng đợi (`CON-07`):** `G0` Mục 10 đề xuất `erp.document.job` + `ir.cron` (poll 1 phút, max 3 retry sau lần đầu, delay 1/5/15 phút, timeout 120s, concurrency ban đầu 1), còn `CUSTOMIZATION_GUIDE.md` Mục 5 lưu ý *"một cron bị LLM block lâu chưa phải queue hoàn chỉnh"* và gợi ý **OCA `queue_job` nhánh 19.0** (`https://github.com/OCA/queue/tree/19.0/queue_job`). Nếu dùng `queue_job`, job/snapshot phải **cùng transaction** và **rollback không để job mồ côi**. Bắt buộc khai báo **`job function/channel/runner`**, timeout/retry, actor/company, chống lặp & kiểm thử **`queue delivery lặp`** tại `G0-08` (không tự `env.cr.commit()` giữa action).
- **Tạm ngưng feature custom:** Dùng feature flag/group để chặn thao tác mới khi tạm ngưng; **không uninstall app** để ẩn tính năng hoặc **như rollback dữ liệu**; giữ trạng thái truy vết cho job đang chạy.
- **Hiệu năng tham khảo (chưa phải kết quả đo/SLA cam kết):** Từ phiếu đăng ký `Phieu_SP27SE047.docx`, ≥ 90% API thông thường hoàn tất trong `5` giây với `100` user đồng thời trên cấu hình Odoo/DB/dataset đã chốt; các tác vụ dài (parse/OCR/AI/export hàng loạt) phải chạy nền có mã theo dõi.
- **Đo vận hành (`SYS-04`):** Tách đóng gói train/inference; đo **p50/p95 `queue wait` và `inference` riêng**, RAM/VRAM/CPU, **kích thước model và throughput**; kiểm thử **1 và 5 job đồng thời, model down/timeout, worker restart giữa chừng, OOM có kiểm soát và rollback checkpoint**; có **phát hiện data drift cơ bản và quy trình retrain/rollback do Leader quyết định**.
- **Rà soát Odoo 19.0 (`CON-01`, `CON-11`, `CON-13`):** Dùng `privilege_id` cho `res.groups`, `models.Constraint`, `<list>` (không `attrs`/`states`/`<tree>`), xem developer mode/source đúng 19.0 (không đoán XML ID từ tên màn hình), `currency`/rounding qua Odoo, timezone/DST test, không `env.cr.commit()`, không `sudo()` làm test pass, không ghi đè chứng từ chuẩn bằng bảng song song, và chốt khóa đồng thời `version_no`.

### 8.2. Local-Only & Bảo mật (`SEC-R01..R06`, `NFR-09`, `LOCAL-01..03`)

- **`LOCAL-01` (Ranh giới):** Toàn bộ inference, embedding, rerank, OCR, verifier, gán nhãn bằng model, huấn luyện và đánh giá chạy nội bộ 100% (cả 48 chức năng). Cấm hosted API, proxy vendor, cloud fallback, remote model judge, telemetry gửi prompt/tài liệu, tool/web search. Tải thư viện/trọng số chỉ ở **bước chuẩn bị có kiểm soát** (có license/checksum); runtime không được âm thầm tải model/dependency.
- **`LOCAL-02` (Thực thi kỹ thuật):**
  - Allowlist đích HTTP theo service/port nội bộ, **validate cả URL và redirect**; **không chấp nhận URL tùy ý qua màn hình Settings**.
  - Runtime network **deny-egress Internet (DNS/IPv4/IPv6/proxy ngoài)** — áp dụng cho cả **container train và evaluate**.
  - Tắt cloud mode, telemetry và remote-code/plugin chưa review (`OLLAMA_NO_CLOUD` chỉ là một lớp, **không** thay thế firewall/allowlist; boolean config không chứng minh đã chặn mạng).
  - Không gửi nội dung tài liệu ra ngoài qua **ảnh Markdown, link preview, remote OCR hoặc callback**. **Tài liệu và prompt là dữ liệu không tin cậy**, không phải lệnh được phép thực thi.
  - Không dùng `access_token`/public attachment làm ACL (`SEC-R01`); sanitize HTML/script Markdown (`SEC-R03`); public RPC method phải kiểm tra quyền/trạng thái ở server; không lộ secrets/prompt/tài liệu trong UI, export, log/metrics hay GitHub (`SEC-R06`).
- **`LOCAL-03` (5 bằng chứng nghiệm thu bắt buộc — chưa thực thi):** (1) Khởi động runtime khi Internet bị chặn và chạy e2e; (2) Thử endpoint vendor, domain giả, IP ngoài và redirect nội bộ→ngoài → đều bị chặn trước khi gửi dữ liệu; (3) Thử timeout/retry/error → không cloud fallback; (4) Nộp cấu hình network/allowlist, danh sách endpoint thực, dependency audit và **network trace/deny logs** *(HTTP fake trong unit test không đủ)*; (5) Kiểm tra log/metrics không chứa prompt/tài liệu/secret ngoài phạm vi cho phép.

---

## 9. Đánh giá Mức độ Khả thi (Feasibility), Dữ liệu, Thực nghiệm & Bàn giao (`G0–G4`)

### 9.1. Trạng thái khả thi hiện tại

> **Trạng thái bắt buộc:** **`Design validation draft – chưa đủ bằng chứng feasibility`** (`G0-09` & `G0-10`: **`BLOCKED FOR TRAINING`**).
> Khớp `IMPLEMENTATION_AUDIT.md` (16/12/2026) và `Documents/CUSTOMIZATION.md`/`EXAMPLES.md`/`README.md`: **chưa cài Odoo instance/custom add-on, chưa tạo database/users Odoo, chưa train hai model**; kết quả test ERP.Core gốc không được nhận làm kết quả Odoo; các snippet chỉ mới kiểm tra cú pháp.

### 9.2. Bảng kiểm bằng chứng khả thi còn thiếu

| Điều kiện khả thi | Trạng thái hiện tại | Bằng chứng còn thiếu | Tác động |
| :--- | :--- | :--- | :--- |
| **Dataset thực tế** | **Chưa có bằng chứng** | Chưa tải/kiểm đếm ≥ 2.000 mẫu (`DOC-AI-01`) và ≥ 500 mẫu / ≥ 20 biến thể (`DOC-AI-02`), chưa có guideline gán nhãn & kiểm chéo ≥ 20%. *(9 dòng `SMP-01..09` và JSON `EXAMPLES.md` chỉ là minh họa/fixture logic.)* | Chặn huấn luyện (`BLOCKED FOR TRAINING`). |
| **Xác nhận license / PII** | **Chưa có bằng chứng** | Chưa kiểm tra giấy phép từng nguồn dữ liệu, manifest `DATA-01` và quy trình ẩn danh/PII. | Chưa được phép dùng để train hoặc nghiệm thu. |
| **Chọn model chính thức** | **Chưa có bằng chứng** | Chưa chọn backbone/checkpoint cụ thể cho 2 model tự train, chưa xác định phần đóng băng/phần học, số tham số học, phiên bản tokenizer và ngôn ngữ hỗ trợ. | Không xác nhận được thời gian train và hiệu năng. |
| **Benchmark CPU / GPU / RAM** | **Chưa có bằng chứng** | Chưa đo phần cứng thật, chưa đo p50/p95 (`queue wait`, `inference` riêng), RAM/VRAM/CPU, kích thước model & throughput (1 & 5 job), OOM, timeout `120s`. | Chưa xác nhận khả thi vận hành local (`G0-08`). |
| **Kiểm tra đầu ra parser thực tế** | **Chưa có bằng chứng** | Chưa chạy thử `PyMuPDF`/`python-docx`/local OCR để xác nhận `markdown_content`, `source_map` (`page`/offset), bảng lặp, công thức và chất lượng scan. | Chưa xác nhận tính khớp `source_spans` và `row alignment`. |

### 9.3. Kế hoạch tự build model, `DATA-01..03` và `EXP-01..04` (chưa thực thi)

- **6 tiêu chí tự build model (`AI_REQUIREMENTS_STANDARD.md` Mục 2):** (1) Định nghĩa input/output, đơn vị dự đoán, thời điểm dự đoán, nhãn có nguồn; (2) Pipeline dữ liệu, feature/tokenization, split, train/val/infer/eval **chạy lại được bằng lệnh**; (3) Huấn luyện từ đầu hoặc **fine-tune tham số** model nền có license phù hợp — công bố **backbone, phiên bản, phần đóng băng/phần học, số tham số học và checkpoint/adapter thực sự thay đổi**; (4) Giải thích objective/loss, feature, negative sampling, calibration/uncertainty và lỗi; (5) So sánh baseline công bằng + 2 ablation; (6) Đóng gói suy luận nội bộ và tích hợp nghiệp vụ thực.
- **Dữ liệu & chống rò rỉ (`DATA-01..04`):** Manifest đầy đủ (cấm PII lên repo/dịch vụ ngoài; cấm tập test tự sinh theo rule; thiếu dữ liệu thật ghi *"chưa đủ điều kiện huấn luyện"*); kiểm chéo ≥ 20% nhãn chủ quan; chia split **trước** augment/oversampling/normalizer, mặc định **70/15/15** theo nhóm đối tượng/tài liệu, dedup PDF trùng SHA-256; mọi feature có cutoff/as-of; không tune ngưỡng/chọn checkpoint bằng test; nếu dùng chung dataset vẫn tách nhãn/split/baseline/báo cáo riêng.
- **Nhóm mô hình ứng viên (chưa chọn chính thức):**
  - `DOC-AI-01`: Encoder đa ngôn ngữ/tiếng Việt (họ *PhoBERT*, *XLM-RoBERTa*, *mDeBERTa*) hoặc kết hợp bố cục (họ *LayoutLM*/*LiLT*), theo hướng *hierarchical classifier* kèm hiệu chuẩn `confidence` và `abstained`.
  - `DOC-AI-02`: Span/layout extractor (họ *LayoutLMv3*, *LiLT* hoặc encoder + BIO/CRF) hoặc *schema-conditioned decoder* cục bộ cỡ nhỏ fine-tune LoRA/quantization (nếu đủ VRAM), kèm validator schema độc lập.
- **Thực nghiệm (`EXP-01..04`):** Nộp `experiment_protocol.md` trước chạy (3 seed, ngân sách tuning/phần cứng, data/split hashes); báo cáo overall & từng slice khó, confusion matrix/error distribution, calibration/coverage, **CI 95% bootstrap** và **≥ 20 lỗi thực mỗi chức năng** (tách riêng lỗi dev và test cuối).
- **Quản lý Checkpoint:** Lưu manifest gồm `model_id`, `model_version`, `base_model_id`, `tokenizer_version`, `frozen_vs_trainable_params`, `checkpoint_checksum` (SHA-256), `dataset_manifest_hash`, `split_hash`, `taxonomy_version`/`schema_version`, `hyperparameters`, `random_seed` (3 seed), `git_commit` và báo cáo đánh giá để tái lập từ checkout sạch. *(Không commit dữ liệu riêng hoặc trọng số lớn vào Git.)*

### 9.4. Bộ bàn giao, Cổng `G0–G4`, Kiểm thử Odoo 19.0 & Bằng chứng Leader review

| Cổng | Bằng chứng bắt buộc | Trạng thái hiện tại |
| :--- | :--- | :--- |
| **`G0` — Chốt bài toán** | FR/MF/RQ, nguồn cụ thể (`ODOO-SORT`, `SAP-DOC`, Odoo 18 `productivity/documents`), chính sách chưa chốt (taxonomy/ACL, storage, retention/xóa, metadata schema, parser warnings, quyền di chuyển), data feasibility, `experiment_protocol.md`, ngưỡng/hardware & bộ tên kỹ thuật (`CON-13`) được **Leader/chủ nhiệm duyệt** | **Chưa đạt** *(thiếu 5 bằng chứng feasibility, `CON-01..04/06..13` và 3 `sources/*.json`)* |
| **`G1` — Dữ liệu** | Dataset/labeling guide, manifest/checksum, split IDs, leakage audit, phân bố & agreement | **Chưa bắt đầu** |
| **`G2` — Model** | Code train/infer/eval, checkpoints, configs, 3 seeds, 2 baselines, 2 ablations, CI/slice/error analysis (≥ 20 lỗi) | **Chưa bắt đầu (`BLOCKED FOR TRAINING`)** |
| **`G3` — Tích hợp** | Migration/API/UI/queue, ≥ 30 ca/chức năng, quyền/version/idempotency, model down/restart/OOM/rollback/queue delivery lặp & kiểm thử install/upgrade Odoo | **Chưa bắt đầu** |
| **`G4` — Nghiệm thu** | Demo e2e 7 flows, tái lập từ checkout sạch, rollback, bằng chứng `LOCAL-03`; **Leader tích hợp repo gốc** | **Chưa bắt đầu** |

**Kiểm thử addon Odoo 19.0 (`CUSTOMIZATION_GUIDE.md` Mục 4, 7; `CUSTOMIZATION.md` Mục 5; `EXAMPLES.md` Mục 1–3 — chạy sau khi code ở `G1–G3`):**

- `TransactionCase` (model/constraint/permission) và `HttpCase` (web/RPC); import trong `tests/__init__.py`; dùng `with_user()` và company đúng (**không** dùng `sudo()` để làm test pass).
- Phủ đủ: ordinary user A/B cùng group (`owner-only`), user khác module, 2 company, user vừa mất group; CRUD/RPC/export/download/attachment/job.
- Assert đầy đủ **record/state/tổng/quan hệ không bị thay sai** khi action thất bại, **transaction rollback không để job mồ côi**, **queue delivery lặp** và **2 request cùng business key**.
- Demo user/group/company dùng XML ID ổn định trong `demo/student_demo.xml`; **không hard-code admin/password trong XML public** (mật khẩu bàn giao ngoài Git).
- Lệnh chuẩn trên database test riêng:
  ```bash
  ./odoo-bin -d odoo_student_test -i erp_documents_student --test-enable --stop-after-init
  ./odoo-bin -d odoo_student_test -u erp_documents_student --test-enable --stop-after-init
  ```

**Tài liệu bàn giao, Bằng chứng Leader review (`CUSTOMIZATION.md` Mục 5) & Checklist PR (`PULL_REQUEST_TEMPLATE.md` — 10 mục + 5 checkbox):**

- **Hiện vật:** `CUSTOMIZATION.md` (đã cập nhật theo edition thật), `AI_MODEL_CARD.md` (2 task), `experiment_protocol.md`, schema/manifest dataset, script chuẩn bị/train/eval/serve, artifact manifest/checksums, train logs/heldout evaluation/CI/ablation/lỗi, API contract, ma trận 7 flows & AC (tách rõ native đã kiểm chứng với custom mới), runbook Docker & bằng chứng chạy offline/redirect/fallback/telemetry.
- **PR ghi đủ:** Module/add-on & FR/MF/RQ/AC; Native/custom/2 task AI; Edition/version/dependencies & nguồn; Models/field/state/action/XML ID, manifest & imports; Groups/implied groups/ACL/record rules/company, attachment/export/RPC; Business key/snapshot/queue/transaction, migration/upgrade/rollback/queue delivery lặp; Demo/test users & install/upgrade/ordinary-user tests; Dataset/split/train/checkpoint/baseline/ablation/metric/CI; LOCAL allowlist/network/offline/redirect/fallback/telemetry evidence; Phần chưa hoàn thành.
- **5 cam kết PR:** `[ ]` đọc guide chung + 4 tài liệu module trước code; `[ ]` không sửa core vendor hoặc dùng `sudo` né lỗi quyền; `[ ]` có nguồn/policy, không tự đặt nghiệp vụ; `[ ]` không commit password/PII/dataset riêng/trọng số lớn; `[ ]` PR từ fork, chỉ Leader tích hợp repo gốc.

---

## 10. Danh sách Ca kiểm thử Kỳ vọng `DOC-AC-06` và `DOC-AC-07` (Chưa thực thi)

> Toàn bộ ca dưới đây là **kịch bản kỳ vọng** (chưa thực thi). Mock chỉ dùng cho kiểm thử hợp đồng, **không** dùng để tuyên bố end-to-end hoàn tất. Để đạt `DOC-AC-06` / `DOC-AC-07` (`SYS-05`), mỗi chức năng phải mở rộng từ **16** ca nền lên **`≥ 30` ca kiểm tra tích hợp**, phủ đủ **10 nhóm bắt buộc**: *happy path, thiếu dữ liệu, OOD/cold-start, mâu thuẫn, score thấp/abstain, không có quyền, nguồn đổi version, retry trùng, lỗi model, người dùng từ chối* (cộng 2 ca khó riêng có test data & kết quả mong đợi).

### 10.1. `DOC-AC-06` (`DOC-AI-01` — `T-06`, `T-08`, `T-10`)

| Test ID | Nhóm | Kịch bản kiểm thử | Kết quả kỳ vọng |
| :--- | :--- | :--- | :--- |
| `AC06-01` | Happy path | `Contributor` gửi yêu cầu phân loại hóa đơn; `Reviewer` (có quyền nghiệp vụ) chấp nhận | Job `queued → running → done`; proposal `proposed → accepted → applied`; di chuyển đúng thư mục và ghi `erp.document.audit.log`. |
| `AC06-02` | Hard | Đơn mua hàng có thuật ngữ gần giống hóa đơn | Trả `doc_type = purchase_order`, có `source_spans` phân biệt. |
| `AC06-03` | Hard / Mâu thuẫn | File PDF gộp cả PO và Hóa đơn | Trả `doc_type = unknown`, `abstained = true`, `unknown_reason` rõ ràng. |
| `AC06-04` | Hard / Thiếu dữ liệu | Bản scan OCR lỗi nặng | Trả `abstained = true` (`unknown_reason` phù hợp); không ép gán nhãn. |
| `AC06-05` | Hard | Thư mục đích bị đổi tên | Đề xuất vẫn khớp qua `folder_id` ổn định. |
| `AC06-06` | Hard / Không quyền | Thư mục đích ngoài quyền người dùng hoặc **user B cùng group thử đọc bản owner-only của A** (kể cả export/attachment/RPC & company khác) | Không lộ tên/ID thư mục cấm; trả `abstained = true` hoặc `error_code = invalid_response`/`permission_denied`; không đổi ACL (`TC-04` `MF01`, `EXAMPLES.md` Mục 3). |
| `AC06-07` | Tổ hợp ≥ 2 ca khó | Scan lỗi **+** thư mục đích đổi tên & không có quyền | Xử lý an toàn (`abstained`/từ chối quyền), không crash, không rò rỉ ACL. |
| `AC06-08` | Tổ hợp ≥ 2 ca khó | File gộp nhiều loại **+** thiếu quyền ở cả hai thư mục đích | Trả `abstained = true`, không đề nghị di chuyển trái phép. |
| `AC06-09` | Phân quyền độc lập | `Contributor`/`Manager` (không có `group_document_reviewer`) thử duyệt; `Reader` thử gửi yêu cầu AI; `Reviewer` không có quyền ghi thử áp dụng (kể cả qua RPC) | Cả 3 thao tác bị chặn phía server (không dựa vào ẩn nút UI). |
| `AC06-10` | Reviewer Edit / Reject | `Reviewer` sửa thư mục đề xuất hoặc từ chối kèm `review_reason` | Giữ nguyên `result_payload` gốc của AI; lưu chỉnh sửa ở `reviewed_payload`; bắt buộc `review_reason`; Reject không đổi thư mục; feedback chưa tự động vào tập train. |
| `AC06-11` | `MF01` / `SYS-02` / `EXAMPLES` | **Fixture vòng lặp 2 nút (`root ↔ papers`)**, di chuyển khác `company_id`, đổi quyền nhạy cảm hoặc **2 Reviewer chấp nhận cùng 1 proposal đồng thời** | Chặn cycle/khác `company_id` và **assert record/state/quan hệ không bị thay sai**; yêu cầu xác nhận khi đổi quyền; chỉ 1 lần Apply thắng, lượt sau bị từ chối xung đột. |
| `AC06-12` | Phiên bản / Token trễ | Tạo `version_no` (v2) mới khi job v1 đang chạy, thu hồi group/nguồn giữa job hoặc worker `execution_token` hết hạn trả kết quả trễ | Kết quả v1 bị từ chối / `expired`; không ghi đè `current_version_id`; không dùng `sudo()` để bỏ qua (`EXAMPLES.md` Mục 3). |
| `AC06-13` | Idempotency / Queue / Rollback | Gửi trùng `idempotency_key` / business key qua RPC, bấm Apply 2 lần, **queue delivery lặp**, hoặc **transaction rollback** khi enqueue | Ràng buộc DB (`models.Constraint`) chặn tạo hiệu ứng/job trùng; **rollback không để job mồ côi** (`CUSTOMIZATION.md` Mục 5, `EXAMPLES.md` Mục 1). |
| `AC06-14` | **Model down / Timeout / Restart** | Dừng `documents-ai` (`model_unavailable`), vượt `120s` (`timeout`), restart worker giữa chừng hoặc OOM | Retry có giới hạn cho lỗi tạm; hết lượt ghi `failed` kèm `error_code`; không cloud fallback; không chặn `DOC-MF-01..05`. |
| `AC06-15` | `LOCAL-02/03` | Ngắt Internet; thử endpoint vendor/domain giả/IP ngoài/redirect nội bộ→ngoài; ảnh ngoài/prompt injection trong tài liệu | Vẫn gọi `http://documents-ai:8000`; mọi egress/redirect bị chặn trước khi gửi (có network trace/deny logs); không thực thi chỉ thị từ tài liệu. |
| `AC06-16` | Truy vết (`SYS-01`, `RQ-04`) | Kiểm tra bản ghi `erp.document.ai.proposal` sau suy luận & test **tạm ngưng feature flag** | Đủ `input_snapshot_hash`, `cutoff`, `taxonomy_version`, `parser_version`, `model_version`, `tokenizer_version`, `checkpoint_checksum`, `confidence`, `source_spans`; tắt feature flag chặn tạo yêu cầu mới mà không uninstall app. |

*(Cần bổ sung ≥ 14 ca edge-case — gồm OOD/cold-start, nhóm nhãn hiếm, thu hồi quyền khi chờ duyệt, sự kiện đồng bộ AI/Knowledge, batch ngoài phạm vi bị chặn, rollback checkpoint, cây hợp lệ `root → research → papers` — để đủ ≥ 30 ca.)*

### 10.2. `DOC-AC-07` (`DOC-AI-02` — `T-07`, `T-08`, `T-10`)

| Test ID | Nhóm | Kịch bản kiểm thử | Kết quả kỳ vọng |
| :--- | :--- | :--- | :--- |
| `AC07-01` | Happy path / Schema 1 | Trích xuất `invoice` có `line_items` (cả tiền tệ 0 số lẻ như VND và 2 số lẻ như USD) | Khớp kiểu, có `field_confidence` (`Float`), `field_source_spans`, qua validator độc lập tổng tiền/`res.currency` rounding. |
| `AC07-02` | Schema 2 | Trích xuất `purchase_order` có `line_items` | Khớp schema PO, `expected_delivery_date >= order_date` (nếu có). |
| `AC07-03` | Schema 3 | Trích xuất `contract` có `party_names` | Tách đúng `contract_date` và `effective_date`; trích đủ các bên. |
| `AC07-04` | Hard / Mâu thuẫn | Ngày tháng mơ hồ (`05/06/2026`), DST/qua ngày hoặc dữ kiện mâu thuẫn | Ghi cảnh báo trong `validation_warnings`. |
| `AC07-05` | Hard | Hợp đồng có 3–4 bên ký (`party_names`) | Trích đủ tất cả bên ký kèm `field_source_spans`. |
| `AC07-06` | Hard | Bảng lặp nhiều dòng qua 2 trang | Giữ đúng `row alignment` (không trộn cột/dòng). |
| `AC07-07` | Hard / Thiếu dữ liệu | Trường schema không có trong tài liệu (hoặc câu phủ định) | Trả `null`, liệt kê vào `missing_fields`, không sinh `field_source_spans` giả. |
| `AC07-08` | Hard | Parser mất công thức hoặc lệch số học | Validator độc lập phát hiện và ghi vào `validation_warnings`. |
| `AC07-09` | Tổ hợp ≥ 2 ca khó | Ngày mơ hồ **+** bảng lặp nhiều dòng **+** mất công thức | Không crash; cảnh báo đầy đủ cả ngày lẫn số học; giữ `row alignment`. |
| `AC07-10` | Tổ hợp ≥ 2 ca khó | Hợp đồng nhiều bên **+** thiếu `expiration_date` **+** scan mờ | Ghi `expiration_date` vào `missing_fields` hoặc trả `abstained = true` nếu dưới ngưỡng. |
| `AC07-11` | Invalid schema / OOD | Gửi `schema_version`/`schema_definition` không hợp lệ hoặc biến thể chưa thấy | Trả `error_code = invalid_schema` hoặc `abstained = true`. |
| `AC07-12` | Phân quyền & Reject | `Contributor` không có quyền Reviewer thử duyệt; **user B cùng group thử đọc bản owner-only của A**; `Reviewer` chỉnh sửa trường hoặc từ chối | Chặn `Contributor` & user B; `Reviewer` giữ nguyên `result_payload`, lưu bản sửa ở `reviewed_payload` kèm `review_reason`; Reject không ghi metadata. |
| `AC07-13` | Bảo toàn & `SYS-02` | Áp dụng kết quả đã duyệt; **2 Reviewer cùng chấp nhận đồng thời** | Lưu vào `erp.document.metadata` gắn đúng `document_id`, `version_id`, `schema_id`, `proposal_id`; không ghi đè metadata đã xác nhận/tệp gốc (`sha256`); chỉ 1 lần Apply thắng. |
| `AC07-14` | Phiên bản / Retention | Upload bản mới (v2) hoặc đưa tài liệu vào `archived`/`trashed` khi job v1 đang chạy | Job/proposal v1 chuyển `expired`; retry không hồi sinh tài liệu; assert dữ liệu gốc không bị thay sai. |
| `AC07-15` | Idempotency / Queue / `SYS-04` | Trùng `idempotency_key`/business key qua RPC, **queue delivery lặp**, **transaction rollback**, `model_unavailable`, `timeout`, worker restart/OOM | Không chạy/áp dụng trùng; **rollback không để job mồ côi**; lỗi ghi `failed` kèm `error_code`; không cloud fallback; không gián đoạn Documents. |
| `AC07-16` | `LOCAL-02/03` & ACL | Ngắt Internet; thử redirect/ảnh Markdown ngoài/prompt injection; thu hồi quyền/group trước Apply | Chạy offline 100% có network deny log; không thực thi chỉ thị trong tài liệu; mất quyền trước Apply → chặn áp dụng (không `sudo()`) và chuyển `expired`. |

*(Cần bổ sung ≥ 14 ca edge-case — gồm 5 biến thể layout chưa thấy, bảng không viền, Unicode tiếng Việt, đối tượng gần tên, sai checksum checkpoint, tích hợp Sign tạo phiên bản mới, tắt feature flag, rollback — để đủ ≥ 30 ca.)*

---

## 11. Danh mục Mục Chưa xác minh, Thiếu hụt & Quyết định Chờ chốt

| ID | Hạng mục | Trạng thái | Hành động bắt buộc | Phụ trách |
| :--- | :--- | :--- | :--- | :--- |
| `UV-AI-01` | Đồng bộ các điểm lệch **`CON-01..CON-04`, `CON-06..CON-10`, `CON-12`** | **Chờ chốt ở G0** | Cập nhật đồng bộ `AI_REQUIREMENTS.md`, `G0_TECHNICAL_DESIGN.md` (gồm Mục 21 & liên phân hệ Sign/Project/Employees/Discuss), `SECURITY_AND_ACCEPTANCE.md`; chỉ Leader merge repo gốc. | Sơn + Tuấn + Chương |
| `UV-AI-02` | Taxonomy & danh mục thư mục cuối cùng (`G0-03`, `UV-06` `MF01`, `CON-08`) | **Chưa đáp ứng** | Chốt một cây duy nhất giữa `KAN-26` và `KAN-34`, cùng quy tắc `unknown` và `company_id` trống. | Sơn + Hưng |
| `UV-AI-03` | Hành vi `parent_path` & cú pháp Odoo 19.0 (`UV-02`, `UV-10`, `UV-11` `MF01`) | **Chưa xác minh** | Kiểm nghiệm ORM Odoo 19.0 để `allowed_folders` luôn ổn định. | Hưng + Tuấn |
| `UV-AI-04` | Kiểm tra đầu ra parser thực tế (`PyMuPDF`, `python-docx`, local OCR) | **Chưa có bằng chứng** | Kiểm chứng thực tế `markdown_content`, `source_map` (`page`/offset), bảng lặp, mất công thức và scan lỗi. | Nhật + Sơn |
| `UV-AI-05` | Chốt 3 schema metadata (`invoice`, `purchase_order`, `contract`) | **Chờ duyệt (`G0-10`)** | Khóa cấu trúc `line_items`, `party_names`, trường bắt buộc/tùy chọn, validator độc lập (`res.currency` rounding) và xác nhận không tự đặt luật thuế/approval/SLA/pháp lý. | Sơn + Nhóm |
| `UV-AI-06` | Dataset `DOC-AI-01` (`DATA-01..04`: ≥ 2.000, ≥ 100/lớp, test ≥ 30/lớp) | **Chưa có bằng chứng (`G0-09`)** | Lập manifest, xác minh license/PII, dedup hash, guideline gán nhãn & kiểm chéo ≥ 20% *(không dùng `SMP-01..09` hay `EXAMPLES.md` làm dataset)*. | Sơn |
| `UV-AI-07` | Dataset `DOC-AI-02` (`DATA-01..04`: ≥ 500, ≥ 20 biến thể, test ≥ 100 gồm ≥ 5 chưa thấy) | **Chưa có bằng chứng (`G0-10`)** | Lập manifest, thu thập đa biến thể, xác minh license/PII, dedup hash, gán nhãn field/span/`row alignment`. | Sơn |
| `UV-AI-08` | Chọn model chính thức cho 2 model tự train (`AI_REQUIREMENTS_STANDARD.md` Mục 2) | **Chưa có bằng chứng / Chờ chốt** | Chọn backbone, công bố phần đóng băng/phần học, số tham số học, phiên bản tokenizer; khớp 2 ablation `EXP-03`. | Sơn |
| `UV-AI-09` | Benchmark CPU/GPU/RAM, p50/p95 & quyết định hàng đợi (`G0-08`, `CON-07`) | **Chưa có bằng chứng** | Đo p50/p95 `queue wait`/`inference` riêng, RAM/VRAM/CPU, model size, throughput, OOM, restart, rollback; chốt OCA `queue_job` 19.0 vs `erp.document.job` + `ir.cron`, khai báo `job function/channel/runner`, rollback không để job mồ côi & queue delivery lặp. | Sơn + Tuấn |
| `UV-AI-10` | Kiểm thử `ir.attachment` route gốc & chính sách `can_download` | **Chưa thực thi (`G0-04`, `G0-06`)** | Viết và chạy test dương/âm đảm bảo không lộ URL tải gốc. | Nhật + Chương |
| `UV-AI-11` | ≥ 30 ca test/chức năng, code, checkpoint & 5 bằng chứng `LOCAL-03` | **Chưa triển khai (`G1–G4`)** | Chỉ triển khai, huấn luyện và thu network trace/deny logs/telemetry sau khi duyệt `G0`. | Toàn nhóm |
| `UV-AI-12` | Đối soát 3 tệp JSON metadata cấp gốc chưa đính kèm (`CON-09`) | **Thu hẹp — Chưa đính kèm** | **Đã khép kín 4/4 tài liệu cấp module.** Chỉ còn rà chéo `sources/source_manifest.json`, `sources/platform_manifest.json`, `sources/validation.json` (khi có truy cập repo gốc). | Sơn + Leader |
| `UV-AI-13` | Bổ sung yêu cầu `CON-10` vào `G0_TECHNICAL_DESIGN.md` | **Chờ cập nhật** | Thêm `tokenizer_version`, `source/schema version` response, concurrent approval, worker restart/OOM/rollback/drift, 70/15/15 + dedup hash + 3 seed + CI 95% + `cell F1 ≥ 0,75` + `+5 điểm %`, `LOCAL-02/03`, batch/feedback/feature-suspend và `SAP-DOC`. | Sơn + Tuấn |
| `UV-AI-14` | Rà soát tuân thủ Odoo 19.0 (`CON-11`) | **Chờ cập nhật** | Kiểm tra `res.groups.privilege_id`, `models.Constraint`, xem dev mode/source 19.0 (không đoán XML ID), không `env.cr.commit()`, không uninstall như rollback, không hard-code admin/password XML demo, không `sudo()` trong test, `res.currency` rounding & timezone/DST. | Tuấn + Hưng + Sơn |
| `UV-AI-15` | Chốt chuẩn đặt tên kỹ thuật & manifest khởi điểm (`CON-13`) | **Chờ chốt ở G0** | Thống nhất `erp.document.ai.proposal` + `erp.document.job` vs `erp.documents.ai.proposal/run`, `group_student` vs 7 nhóm chi tiết, tệp XML (`security/groups.xml`, `ir.model.access.csv`, `rules.xml`, `views/student_views.xml`, `demo/student_demo.xml`) và `'application': False`. | Tuấn + Sơn + Leader |

---

## 12. Kết luận

Tài liệu **`MF06_MF07_AI_VALIDATION.md`** đã hoàn tất đối chiếu cùng toàn bộ tài liệu nhóm (`SRS.md`, `MAIN_FLOWS.md`, `G0_TECHNICAL_DESIGN.md`, `SECURITY_AND_ACCEPTANCE.md`, `AI_REQUIREMENTS.md`, `MF01_FOLDER_VALIDATION.md`). **`CON-05` đã đóng hoàn toàn** và **tài liệu cấp phân hệ đã khép kín 4/4** (chỉ còn 3 tệp `sources/*.json` chưa đính kèm); đồng thời đã ghi nhận trung thực 12 điểm lệch/bổ sung còn mở (`CON-01..04`, `CON-06..13`).

**Trạng thái hiện tại:** **`Design validation draft – chưa đủ bằng chứng feasibility`** (**`BLOCKED FOR TRAINING`** theo `G0-09`, `G0-10`, `IMPLEMENTATION_AUDIT.md`, `CUSTOMIZATION.md`). Tài liệu chưa xác nhận mô hình chạy được, add-on đã cài hay dataset đạt yêu cầu, và **chưa đủ điều kiện đóng Cổng `G0`** cho tới khi hoàn tất 5 bằng chứng khả thi ở Mục 9.2 (dataset thực tế, license/PII, chọn model chính thức, benchmark CPU/GPU/RAM, kiểm tra đầu ra parser thực tế), chốt taxonomy duy nhất giữa `KAN-26` và `KAN-34`, chốt phương án hàng đợi (`CON-07`), chốt chuẩn tên/manifest (`CON-13`) và đồng bộ `CON-01..04/06..12`.
