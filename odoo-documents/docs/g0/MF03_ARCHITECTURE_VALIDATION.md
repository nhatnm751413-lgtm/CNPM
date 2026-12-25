# KAN-36 — Xác minh quản lý phiên bản và kiến trúc Documents

| Thông tin | Nội dung |
| --- | --- |
| Người phụ trách | Trương Anh Tuấn |
| Công việc | KAN-36 — DOC-MF-03 và kiến trúc tích hợp |
| Phân hệ | Documents — Odoo 19 Community |
| Add-on dự kiến | `erp_documents_student` |
| Ngày ghi nhận | 25/12/2026 |
| Trạng thái | Hoàn thành các thử nghiệm khả thi đã thực hiện; chờ review và thống nhất G0 |

## 1. Mục đích và phạm vi

Xác minh thiết kế quản lý phiên bản, tính toàn vẹn dữ liệu, cập nhật đồng thời và cơ chế xử lý nền trước khi triển khai add-on. Tài liệu này bổ sung kết quả cho [G0_TECHNICAL_DESIGN.md](../G0_TECHNICAL_DESIGN.md), không thay thế đặc tả [SRS](../SRS.md) và [MAIN_FLOWS.md](../MAIN_FLOWS.md).

Yêu cầu truy vết: DOC-FR-03, DOC-MF-03, DOC-RQ-CORE-03 và DOC-AC-03; kết nối với DOC-MF-02, DOC-MF-04/05 và hai chức năng DOC-AI-01/02.

Giới hạn: các bảng và hàm SQL dưới đây là mô hình kiểm chứng khả thi trong PostgreSQL riêng. Chưa có model custom được cài đặt, chưa nghiệm thu ORM, giao diện, bảo mật hoặc tích hợp AI end-to-end. Không dùng kết quả này để tuyên bố G0 đã được duyệt.

## 2. Môi trường và bằng chứng

| Thành phần | Kết quả khảo sát |
| --- | --- |
| Docker | Engine 29.10.1, Docker Desktop 4.102.0 |
| Odoo | Image `odoo:19.0`, image ID ngắn `bbd1adfd309c` tại thời điểm khảo sát |
| PostgreSQL | Image `postgres:15`, psql 15.20 |
| Môi trường SQL | Container `documents-g0-db`, database `g0_probe`, không publish port, mạng `none` |
| Mức cô lập mặc định PostgreSQL | READ COMMITTED |
| Mức cô lập của kết nối ORM được khảo sát trong image | REPEATABLE READ |
| Dữ liệu thử nghiệm | Dữ liệu giả; tách khỏi database bài cá nhân |

Quy ước bằng chứng: **PASS (log)** là có đầu ra lệnh được ghi nhận trực tiếp; **PASS (xác nhận)** là kết quả được xác nhận sau khi chạy, nhưng tài liệu không có đầy đủ log cuối cùng để đối chiếu độc lập; **Pending** là chưa kiểm thử hoặc chưa chốt. Không coi đầu ra kỳ vọng là log thực tế.

Nguồn: yêu cầu giảng viên trong `Odoo/Documents/REQUIREMENTS.md`, mục 6 (DOC-MF-03, DOC-AC-03), mục 12 (DOC-RQ-CORE-03); `Odoo/Documents/CUSTOMIZATION.md`, mục 3 và 5; tài liệu G0 của nhóm; mã nguồn trong image Odoo và kết quả thử nghiệm ngày 24–25/12/2026.

## 3. Thiết kế dữ liệu và nghiệp vụ phiên bản

### 3.1. Các thành phần liên quan

| Model | Field/quan hệ trọng tâm | Trách nhiệm |
| --- | --- | --- |
| `erp.document.folder` | `parent_id`, `owner_id`, `company_id` | Cây thư mục, phạm vi quyền |
| `erp.document` | `folder_id`, `version_ids`, `current_version_id`, `revision` | Hồ sơ tài liệu, phiên bản hiện hành, kiểm soát xung đột |
| `erp.document.version` | `document_id`, `version_no`, `attachment_id`, `parse_state` | Một bản nội dung và trạng thái xử lý; giữ hash, nguồn và lý do thay đổi |
| `ir.attachment` | Liên kết tệp riêng tư của phiên bản | Lưu tệp gốc bằng native Odoo |
| `erp.document.job` | Tài liệu/phiên bản, idempotency key, state, lease và claim token | Điều phối công việc nền |
| `erp.document.ai.proposal` | Liên kết tài liệu, phiên bản, snapshot và thông tin review | Đề xuất AI có truy vết; không ghi đè bản gốc |

Các tên model/field custom lấy từ thiết kế G0, chưa xác nhận đã tồn tại trong registry. Các field cuối cùng, kiểu dữ liệu, required/default, constraint và XML ID cần đối chiếu với G0 và các Task phụ thuộc trước khi code.

```mermaid
erDiagram
    ERP_DOCUMENT_FOLDER ||--o{ ERP_DOCUMENT : contains
    ERP_DOCUMENT ||--o{ ERP_DOCUMENT_VERSION : has
    ERP_DOCUMENT o|--o| ERP_DOCUMENT_VERSION : current_pointer
    ERP_DOCUMENT_VERSION ||--|| IR_ATTACHMENT : original_file
    ERP_DOCUMENT_VERSION ||--o{ ERP_DOCUMENT_JOB : processed_by
    ERP_DOCUMENT_VERSION ||--o{ ERP_DOCUMENT_AI_PROPOSAL : source
```

Sơ đồ mô tả quan hệ nghiệp vụ dự kiến, không phải ERD reverse-engineer từ database.

### 3.2. Quy tắc phiên bản

- Mỗi số phiên bản là duy nhất trong phạm vi một tài liệu: UNIQUE (document_id, version_no).
- Con trỏ hiện hành được để trống trước lần công bố đầu tiên; nếu có giá trị thì phải thuộc đúng tài liệu và bảo đảm điều kiện công bố.
- Bản nội dung gốc, hash và định danh phiên bản không bị ghi đè khi tải bản mới. Metadata xử lý, cảnh báo và trạng thái có thể thay đổi theo quyền và state machine.
- Tách upload, parse và công bố. Parse thành công là điều kiện cần, không tự động chứng minh bản mới đã được người có quyền công bố.
- Nếu bản mới lỗi hoặc xung đột, giữ nguyên bản hiện hành. Bản xử lý chậm không được tự đổi con trỏ từ bản mới về bản cũ.
- Khi công bố, kiểm tra quyền, trạng thái, phiên bản/revision kỳ vọng và điều kiện nghiệp vụ trong cùng giao dịch. Nếu bản hiện hành thay đổi từ lúc người dùng bắt đầu cập nhật, yêu cầu đối chiếu/xác nhận xung đột; không âm thầm ghi đè.
- Cho phép xem và so sánh lịch sử theo quyền, với metadata/nội dung khi định dạng hỗ trợ. Khôi phục nội dung cũ bằng bản mới có truy vết; không đổi nội dung bản lịch sử.
- Trích dẫn cũ gắn định danh version cụ thể, không tự trỏ đến bản hiện hành mới. Phát sự kiện thay đổi phiên bản tới bên sử dụng để cập nhật tham chiếu/index theo thiết kế tích hợp.

**Điểm cần chốt:** quy trình và người có quyền công bố, trường expected revision, định danh trích dẫn lịch sử, phương thức đối chiếu/khôi phục và thông báo. Thử nghiệm monotonic current pointer chỉ xác minh điều kiện kỹ thuật; chưa kiểm thử luồng công bố của DOC-MF-03. Chính sách phải phù hợp yêu cầu DOC-MF-03 trong tài liệu giảng viên (hai người cùng cập nhật phải được đối chiếu, không ghi đè).

### 3.3. Phương án cấp số phiên bản

Đề xuất bổ sung field Integer `last_version_no`, mặc định 0 trên `erp.document`. Đây là phương án mới cần Leader review và đồng bộ với Nhật, chưa sửa schema chính thức.

- Tăng bộ đếm trên bản ghi tài liệu một cách nguyên tử và tạo version trong cùng giao dịch.
- Nếu tạo version thất bại, rollback cả cấp số lẫn bản ghi; không commit riêng bộ đếm.
- Giữ UNIQUE (document_id, version_no) làm ràng buộc cuối.
- Không dùng MAX(version_no) + 1 từ snapshot cũ mà không có chiến lược đồng bộ.
- Khi gặp serialization failure, retry toàn bộ đơn vị công việc từ giao dịch/snapshot mới; kiểm tra lại quyền, dữ liệu đầu vào và idempotency.
- Việc cấp số không đồng nghĩa với tự động công bố; chỉ công bố được quyền cập nhật và đủ điều kiện.

Trong PostgreSQL probe, composite foreign key (id, current_version_id) tham chiếu (document_id, id) của version đã chặn được việc gán chéo tài liệu. Cách triển khai ràng buộc tương đương qua ORM/migration và quyền unlink cần chốt; không chỉ dựa vào domain ở giao diện.

## 4. Kết quả kiểm chứng SQL và truy vết

| Mã | Tình huống | Kết quả | Bằng chứng |
| --- | --- | --- | --- |
| G0-MF03-T01 | Cố tạo hai version cùng số trong một document | PASS (log) | Duplicate version blocked |
| G0-MF03-T02 | Gán bản của document khác làm current | PASS (log) | Cross-document version blocked |
| G0-MF03-T03 | Kích hoạt bản ready ban đầu | PASS (log) | Initial version activated |
| G0-MF03-T04 | Bản đang xử lý không được kích hoạt | PASS (log) | Processing version blocked |
| G0-MF03-T05 | Bản parse lỗi không được kích hoạt | PASS (log) | Failed version blocked |
| G0-MF03-T06 | Bản ready mới hơn được kích hoạt trong probe | PASS (log) | New ready version activated |
| G0-MF03-T07 | Job bản cũ hoàn thành sau không ghi đè bản mới | PASS (log) | Stale version blocked |
| G0-MF03-T08 | Gọi kích hoạt lặp không đổi revision | PASS (log) | Duplicate activation blocked; Final state consistent |
| G0-MF03-T09 | Hai transaction READ COMMITTED cạnh tranh cập nhật current pointer | PASS (xác nhận) | A giữ row lock, B chờ; xác nhận kiểm thử hoàn tất |
| G0-MF03-T10 | Hai transaction REPEATABLE READ cấp số đồng thời; retry khi xung đột | PASS (xác nhận) | Xác nhận chạy ca cấp số và retry; cần lưu đầy đủ log 40001, version cuối khi tái lập |
| G0-JOB-T01 | Chặn tạo thêm job cùng idempotency key | PASS (xác nhận) | Xác nhận kiểm thử hàng đợi |
| G0-JOB-T02 | Hai worker nhận hai job bằng SKIP LOCKED | PASS (xác nhận) | Xác nhận kiểm thử đồng thời |
| G0-JOB-T03 | Thu hồi lease hết hạn, chặn token cũ và hoàn thành lặp | PASS (xác nhận) | Xác nhận bước kiểm thử; chưa lưu đầy đủ 5 NOTICE |

Đoạn đầu ra trực tiếp từ thử nghiệm kích hoạt tuần tự:

```text
NOTICE: PASS: Initial version activated
NOTICE: PASS: Processing version blocked
NOTICE: PASS: Failed version blocked
NOTICE: PASS: New ready version activated
NOTICE: PASS: Stale version blocked
NOTICE: PASS: Duplicate activation blocked
NOTICE: PASS: Final state consistent

id | current_version_id | revision
1  | 13                 | 2
```

Kết quả này chứng minh các điều kiện của probe, chưa chứng minh việc công bố có quyền, so sánh nội dung thật, trích dẫn lịch sử hoặc cập nhật ORM an toàn. Các test PASS (xác nhận) cần lưu output đầy đủ khi tái lập; không suy diễn rằng đã có log chi tiết trong repo.

## 5. Giao dịch Odoo và xử lý xung đột

Đối chiếu mã nguồn đúng image đang dùng:

```powershell
docker run --rm --network none --entrypoint grep odoo:19.0 -n -E 'ISOLATION_LEVEL|set_isolation_level|set_session|REPEATABLE READ' /usr/lib/python3/dist-packages/odoo/sql_db.py
docker run --rm --network none --entrypoint grep odoo:19.0 -n -E 'def retrying|CONCURRENCY_ERRORS|SERIALIZATION_FAILURE|DEADLOCK_DETECTED|MAX_TRIES' /usr/lib/python3/dist-packages/odoo/service/model.py
```

Kết quả thực tế từ image khảo sát:

- `sql_db.py:373`: `self.connection.set_isolation_level(ISOLATION_LEVEL_REPEATABLE_READ)`.
- `service/model.py:28`: nhóm lỗi retry gồm LOCK_NOT_AVAILABLE, SERIALIZATION_FAILURE, DEADLOCK_DETECTED.
- `service/model.py:30`: MAX_TRIES_ON_CONCURRENCY_FAILURE = 5.
- `service/model.py:160`: có hàm retrying(func, env).

Kết luận: phải thiết kế cho REPEATABLE READ và khả năng serialization failure; chỉ khóa bản ghi rồi giả định dữ liệu đã được làm mới như READ COMMITTED là không đủ. Đối với giao dịch retry, cần chạy lại từ snapshot mới, không tiếp tục sử dụng transaction đã lỗi. Cần kiểm tra đường thực thi ORM/cron cụ thể để xác nhận phạm vi retry tự động; không giả định mọi job có cùng chính sách.

Khi dùng SQL trực tiếp, phải có căn cứ về transaction, quyền, flush/cache ORM và cơ chế cập nhật dữ liệu; không dùng SQL để bỏ qua ACL. Ưu tiên API ORM và ràng buộc server-side phù hợp khi triển khai.

## 6. Background processing

Phương án: `erp.document.job` + `ir.cron` native. Prototype PostgreSQL đã khảo sát chống trùng request, nhận việc theo khóa hàng và thu hồi lease. Đây là xác minh khả thi, chưa chứng minh cron thực tế, giới hạn retry, độ bền giao dịch khi restart hay hiệu năng.

```mermaid
flowchart TD
    A[Request hợp lệ] --> B[Tạo job chống trùng]
    B --> C[Claim nguyên tử và lưu trạng thái]
    C --> D[Commit claim, không giữ khóa tài liệu]
    D --> E[Parse hoặc gọi AI nội bộ]
    E --> F{Kiểm tra token, snapshot, quyền}
    F -->|Hợp lệ| G[Lưu kết quả và kết thúc job]
    F -->|Hết hiệu lực| H[Từ chối hoặc hủy]
    E -->|Lỗi tạm thời| I[Đặt lịch retry có giới hạn]
    I --> C
```

Nguyên tắc triển khai:

- Claim nguyên tử, tránh hai worker giữ cùng job; dùng cơ chế khóa phù hợp và token riêng từng attempt.
- Persist claim trước inference; chia transaction ngắn, không giữ khóa tài liệu khi gọi dịch vụ; dùng cơ chế commit/batch được Odoo hỗ trợ, không commit tùy ý.
- Kiểm tra lease, claim token, tài liệu/phiên bản, lifecycle và quyền ở lúc claim và trước khi lưu kết quả. Worker cũ không được áp dụng side effect sau khi lease hết hạn hoặc job bị hủy.
- Bảo đảm idempotency về hiệu ứng nghiệp vụ, không chỉ UNIQUE của bản ghi job; thiết kế xử lý lỗi giữa lúc service đã trả kết quả và lúc transaction lưu chưa commit.
- Đối với job hết lease, khôi phục có giới hạn số attempt và chuyển terminal failed khi cạn retry; tránh vòng lặp vô hạn.
- Lỗi tạm thời mới được retry; lỗi nội dung không hợp lệ, quyền bị thu hồi hoặc snapshot hết hiệu lực phải kết thúc theo đúng loại lỗi.

| Tham số | Giá trị dự kiến G0 | Trạng thái |
| --- | --- | --- |
| Polling | 1 phút | Chưa đo |
| Retry nghiệp vụ | Tối đa 3 lần sau lần đầu (tổng 4 attempts) | Chưa kiểm thử đầy đủ |
| Backoff | 1, 5, 15 phút | Chưa kiểm thử |
| AI timeout | 120 giây | Chưa đo với model thật |
| Worker ban đầu | 1 | Chưa đo |
| Workload kiểm thử | 1 và 5 job | Chưa benchmark |

Retry nghiệp vụ không đồng nhất với 5 lần thực hiện tối đa trong wrapper retry transaction Odoo. Cần chốt field attempt/available_at, policy lease timeout, thời điểm chuyển failed/cancelled, phục hồi khi restart và benchmark trên môi trường thật. Chưa xác nhận mô hình job đáp ứng đầy đủ các yêu cầu SYS-04.

## 7. Hợp đồng tích hợp Local AI Service

Dùng contract tại mục 11 của [G0_TECHNICAL_DESIGN.md](../G0_TECHNICAL_DESIGN.md) làm nền chung. Hai bài toán AI đều bắt buộc ở phạm vi cuối cùng; thứ tự increment không làm thay đổi phạm vi nghiệm thu.

| Hạng mục | Documents | AI Service |
| --- | --- | --- |
| Request identity | Tạo, lưu request_id và idempotency_key | Trả lại request_id, xử lý trùng theo contract |
| Source identity | Document/version, input_snapshot_hash, cutoff_timestamp | Xử lý đúng snapshot, trả hash tương ứng |
| Parser input | Cung cấp text/layout có nguồn và parser version có truy vết | Dùng dữ liệu đã parse; trả source_spans |
| DOC-AI-01 | Taxonomy version và allowed_folders theo quyền | doc_type, folder_candidates, confidence, evidence/abstain |
| DOC-AI-02 | Schema version và schema_definition phù hợp | extracted_fields, field_confidence, field_source_spans, missing_fields, warnings |
| Model identity | Yêu cầu model_version; kiểm tra checkpoint đã được duyệt | Trả model_version, checkpoint_checksum thực tế |
| Review | End-User gửi yêu cầu; Reviewer xác nhận/từ chối theo quyền nghiệp vụ | Không tự áp dụng thay đổi dữ liệu/ACL |

Các endpoint dự kiến tại service nội bộ là GET /health, POST /v1/classify và POST /v1/extract. Chưa có bằng chứng service thật đã triển khai hoặc gọi thử thành công; đường dẫn, tên service và JSON cuối cùng chờ thống nhất với Sơn/nhóm AI.

Cần chốt: schema JSON typed, field bắt buộc, timestamp UTC, quy tắc canonical snapshot/hash, confidence và ngưỡng abstain, page/span offsets với Nhật, mã lỗi/retry, định danh taxonomy/schema và kiểm tra phiên bản, chế độ network nội bộ và model/checkpoint. Có thể echo taxonomy/schema version hoặc ràng buộc chúng vào snapshot đã kiểm tra; không chấp nhận kết quả không truy vết được.

AI không có quyền ghi trực tiếp vào database nghiệp vụ. Documents kiểm tra cấu trúc, snapshot, phiên bản, model/checkpoint, quyền của người yêu cầu/reviewer, trạng thái tài liệu, thư mục đích hiện thời và chống lặp trước khi áp dụng. Không gửi tài liệu trái quyền; thu hồi nguồn phải vô hiệu cả kết quả AI và truy xuất downstream. Không sử dụng API cloud/fallback.

## 8. Nền tảng add-on và phối hợp

Giữ cấu trúc và namespace đã định hướng trong G0: add-on `erp_documents_student`, dependencies `base`, `mail`, native `ir.attachment`, model custom cho nghiệp vụ Documents. Vị trí đề xuất trong repo nhóm: `odoo-documents/addons/erp_documents_student/`; khi tích hợp repo giảng viên cần đối chiếu quy ước `custom_addons/`. Chốt đường dẫn triển khai với Leader chung, không tạo bản sao module.

| Hạng mục | Phụ trách phối hợp | Cần hoàn tất |
| --- | --- | --- |
| Cây thư mục, taxonomy | Hưng (KAN-34), Sơn (KAN-38) | Taxonomy, allowed folders, quy tắc di chuyển |
| Tệp gốc, parser, version | Nhật (KAN-35), Tuấn | Attachment riêng tư, fingerprint, trạng thái, source map, tạo bản mới |
| Bảo mật và lifecycle | Chương (KAN-37), Nhật, Tuấn | Ma trận quyền, owner/company, download/export, retention và invalidation |
| AI contract, dữ liệu và mô hình | Sơn (KAN-38), Tuấn, Nhật | Hai bài toán, schema, taxonomy, data/split, local service và tài nguyên |
| Model/version/queue/shared architecture | Tuấn (KAN-36) | Chốt các thay đổi được duyệt, constraint, field/state, XML ID và test |

Thứ tự cài đặt dự kiến: group definitions → ACL → record rules → views/actions/menu → dữ liệu/demo cần thiết. Kiểm tra manifest, import, external XML ID và install/upgrade trên môi trường riêng khi được phép triển khai.

## 9. Tiêu chí nghiệm thu cần thực hiện khi có add-on

DOC-AC-03 của đề bài yêu cầu trích dẫn về phiên bản cũ vẫn xác định đúng nội dung lịch sử. Các kiểm chứng bổ sung DOC-RQ-CORE-03 yêu cầu hai upload đồng thời không trùng số, job cũ không thay version mới.

| Ca nghiệm thu tích hợp | Mức hiện tại |
| --- | --- |
| Upload V1, V2 giữ nguyên tệp/hash/version lịch sử | Pending — cần ORM và attachment thật |
| Mở citation liên kết V1 sau khi công bố V2; kiểm tra đúng nội dung, đúng quyền | Pending — tiêu chí DOC-AC-03 |
| So sánh metadata/nội dung bản hỗ trợ, lựa chọn xem lịch sử và khôi phục có truy vết | Pending — cần UI và test nghiệp vụ |
| Parse bản mới lỗi; giữ bản hiện hành, hiển thị lý do | Probe đạt; nghiệm thu add-on Pending |
| Hai người cập nhật đồng thời, cấp số đúng và yêu cầu đối chiếu xung đột | Probe cấp số đạt theo xác nhận; luồng đối chiếu/ORM Pending |
| Job parse chậm/AI cũ không ghi đè current hoặc áp dụng nhầm snapshot | Probe con trỏ/token đạt; tích hợp quyền và snapshot Pending |
| Thu hồi quyền hoặc thay đổi lifecycle trong lúc job chạy | Pending — phối hợp Chương |
| Retry hết hạn/số lần, model down, restart, delivery lặp, transaction rollback | Pending — cần test lỗi thực tế |

Nghiệm thu phải kiểm tra bằng ORM/HTTP theo quyền người dùng, dữ liệu thật hoặc fixture hợp lệ, hai giao dịch riêng và môi trường install/upgrade. Mock hoặc bảng SQL không thay thế bằng chứng end-to-end. Cần lưu output thực tế các ca concurrency/queue và kiểm thử tự động trong PR triển khai.

## 10. Kết luận KAN-36 và điều kiện chốt G0

Các thử nghiệm đã chứng minh hoặc ghi nhận tính khả thi của constraint số phiên bản, liên kết current đúng document, cập nhật monotonic trong các trường hợp mô phỏng, kiểm soát khóa và cấp số đồng thời, chống trùng job và lease/token. Khảo sát trực tiếp image làm rõ REPEATABLE READ và nhóm lỗi retry của Odoo.

Đề xuất sử dụng cấp số nguyên tử kết hợp ràng buộc unique, kiểm tra expected revision khi công bố, giữ phiên bản lịch sử bất biến và hàng đợi nội bộ có lease/token. Chưa áp dụng tự động thay đổi schema G0; cần thống nhất với thành viên liên quan trước.

Điều kiện còn thiếu: chốt chính sách công bố/xung đột, attachment/parser và ACL/retention; tích hợp cron/ORM và hợp đồng local AI; tính khả thi dữ liệu/tài nguyên cho cả DOC-AI-01/02; hoàn tất field/state/XML ID và kế hoạch nghiệm thu. Các giới hạn và retry nghiệp vụ còn phải xác minh.

Tài liệu này là sản phẩm bàn giao thiết kế và xác minh khả thi cho KAN-36, sẵn sàng đưa vào In Review. Chưa tuyên bố DOC-AC-03 đã nghiệm thu hoặc G0 toàn phân hệ đã PASS. KAN-33 chỉ bắt đầu theo phạm vi và điều kiện G0 được duyệt.
