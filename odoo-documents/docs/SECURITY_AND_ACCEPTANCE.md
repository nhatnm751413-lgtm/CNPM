# Bảo mật, Quản lý dữ liệu và Tiêu chí chấp nhận — Phân hệ Documents

- **Task Jira:** `KAN-27`
- **Branch làm việc:** `chuong/documents-security`
- **Nền tảng kỹ thuật:** Odoo 19.0 (PostgreSQL)
- **Add-on custom đề xuất:** `erp_documents_student` (dependencies: `base, mail`)
- **Đối tượng dữ liệu chính:** `ir.attachment` + model custom dự kiến cho thư mục/phiên bản (`erp.document.folder`, `erp.document.version` hoặc tương đương)
- **Tài liệu nguồn:** `REQUIREMENTS.md` (ngày chuyển thể: 16/12/2026)
- **Trạng thái:** PFR-06 / DOC-AI-01 được ưu tiên trong increment đầu tiên; PFR-07 / DOC-AI-02 được triển khai ở increment tiếp theo nhưng vẫn thuộc phạm vi bắt buộc cuối cùng.

> **Lưu ý quan trọng:** Không sử dụng `access_token` hoặc public attachment của Odoo làm cơ chế phân quyền nội bộ. Các thông số chính sách chưa có căn cứ doanh nghiệp được đánh dấu **`[Chốt ở G0]`** và không được tự ý hiện thực như nghiệp vụ mặc định.

---

## 1. Phân tích nhóm người dùng (Tác nhân)

| Nhóm người dùng                                | Vai trò và phạm vi dự kiến                                                                                                           | Giới hạn cốt lõi                                                                                                                                   |
| ---------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Người sở hữu / Quản lý thư mục**             | Tổ chức cây thư mục, di chuyển tài liệu, cấp/thu hồi quyền chia sẻ trong phạm vi được giao, xử lý lưu trữ/khôi phục theo chính sách. | Không tự vượt phạm vi công ty/đơn vị khác; không xóa vĩnh viễn khi còn ràng buộc lưu giữ (retention hold).                                         |
| **Người đóng góp**                             | Tải lên tài liệu mới, cập nhật phiên bản kèm lý do thay đổi trong thư mục được cấp quyền ghi.                                        | Không tự cấp/mở rộng quyền chia sẻ; không xóa vĩnh viễn tài liệu.                                                                                  |
| **Người đọc**                                  | Tìm kiếm, lọc, xem bản xem trước (Markdown) và tải xuống file gốc trong phạm vi được phép.                                           | Không được tải lên, cập nhật, di chuyển, chia sẻ hay xóa tài liệu.                                                                                 |
| **Người có quyền lưu giữ (Retention Officer)** | Xác nhận lưu trữ, đưa vào thùng rác, phê duyệt/đề nghị xóa vĩnh viễn sau khi kiểm tra liên kết và ràng buộc lưu.                     | Phải ghi lý do xử lý và lưu bằng chứng đối soát. **`[Chốt ở G0]`** tách riêng group hay gộp chung với Quản lý thư mục.                             |
| **Người duyệt đề xuất AI**                     | Xem xét, chỉnh sửa, chấp nhận hoặc từ chối đề xuất của DOC-AI-01 và DOC-AI-02 khi chức năng tương ứng được triển khai.               | AI không tự di chuyển tài liệu, thay đổi ACL, sửa file gốc hoặc xác nhận metadata khi chưa có kiểm tra quyền, phiên bản và xác nhận của con người. |
| **Quản trị hệ thống (Admin)**                  | Quản lý cấu hình, bật/tắt feature custom qua cấu hình/quyền, giám sát tác vụ nền (parse, AI, dọn chỉ mục).                           | Không dùng việc uninstall app để ẩn tính năng; mọi thao tác nhạy cảm đều phải ghi audit log.                                                       |

---

## 2. Ma trận phân quyền dự kiến

**Ký hiệu:** `✅` Được phép | `⚠️` Có điều kiện (theo phạm vi sở hữu/ACL/phê duyệt) | `❌` Từ chối

| Hành động / Quyền                              |            Quản lý thư mục / Chủ tài liệu             |                    Người đóng góp                     |           Người đọc           |    Người có quyền lưu giữ    |
| ---------------------------------------------- | :---------------------------------------------------: | :---------------------------------------------------: | :---------------------------: | :--------------------------: |
| Tìm kiếm & xem danh sách (theo ACL)            |                          ✅                           |                          ✅                           |              ✅               |              ✅              |
| Xem bản xem trước (Markdown)                   |                          ✅                           |                          ✅                           |              ✅               |              ✅              |
| Tải xuống file gốc                             |                          ✅                           |                          ✅                           | ⚠️ _(khi được cấp quyền tải)_ |   ⚠️ _(phục vụ đối soát)_    |
| Tạo / đổi tên / di chuyển thư mục              |                          ✅                           |                          ❌                           |              ❌               |              ❌              |
| Tải lên tài liệu mới                           |                          ✅                           |                          ✅                           |              ❌               |              ❌              |
| Cập nhật phiên bản mới                         |                          ✅                           |            ⚠️ _(trong phạm vi được giao)_             |              ❌               |              ❌              |
| Chia sẻ / cấp & thu hồi quyền                  |                          ✅                           |                          ❌                           |              ❌               |              ❌              |
| Lưu trữ (Archive) / Đưa vào thùng rác          |                          ✅                           |                          ❌                           |              ❌               |              ✅              |
| Khôi phục từ thùng rác                         |                  ⚠️ _(khi còn hạn)_                   |                          ❌                           |              ❌               |              ✅              |
| Xóa vĩnh viễn (Purge)                          |                  ❌ _(chỉ đề nghị)_                   |                          ❌                           |              ❌               | ⚠️ _(khi hết ràng buộc lưu)_ |
| Yêu cầu AI — DOC-AI-01 và DOC-AI-02            |            ⚠️ Trong phạm vi được cấp quyền            |                 ⚠️ Trong phạm vi ghi                  |              ❌               |              ❌              |
| Kiểm duyệt kết quả AI — DOC-AI-01 và DOC-AI-02 | ⚠️ Khi có quyền Reviewer và quyền nghiệp vụ tương ứng | ⚠️ Khi có quyền Reviewer và quyền nghiệp vụ tương ứng |              ❌               |              ❌              |

**Quy định bổ sung về quyền AI:**

- Quyền yêu cầu AI và quyền kiểm duyệt AI là hai quyền độc lập.
- Reviewer là một nhóm quyền riêng, có thể được cấp kết hợp với vai trò nghiệp vụ phù hợp.
- Quyền Reviewer không mặc nhiên cấp quyền truy cập tất cả tài liệu.
- Việc áp dụng kết quả AI phải kiểm tra quyền Reviewer, quyền nghiệp vụ, phiên bản tài liệu và trạng thái hiện hành.
- Retention Officer được tổ chức thành nhóm quyền riêng theo thiết kế G0.
- Các quy định trên áp dụng cho cả DOC-AI-01 và DOC-AI-02.
- Chi tiết kiến trúc phân quyền được xác định trong G0_TECHNICAL_DESIGN.md.

**Nguyên tắc kiểm soát quyền bắt buộc:**

1. Mọi thao tác (xem, tải lên, cập nhật, tải xuống, xóa, chia sẻ, tìm kiếm, xuất báo cáo và tác vụ nền) phải kiểm tra quyền tại **máy chủ** (Odoo ACL / Record Rules), kể cả khi truy cập trực tiếp bằng đường dẫn/URL.
2. Quyền **xem** (bản xem trước Markdown) và quyền **tải xuống** (file gốc) phải tách biệt rõ ràng.
3. Di chuyển tài liệu/thư mục không mặc nhiên mở rộng quyền truy cập; nếu việc di chuyển làm thay đổi quyền nhạy cảm thì phải yêu cầu xác nhận từ người có quyền và ghi lịch sử.
4. Tạm ngưng feature custom phải chặn thao tác mới bằng cấu hình/quyền; tác vụ đang chạy vẫn phải có trạng thái truy vết.

---

## 3. Yêu cầu lưu trữ, quản lý phiên bản và Retention

### 3.1. Vòng đời dữ liệu

- **Thư mục / Tệp:** Lưu tên, thư mục cha, chủ sở hữu, phân loại, quyền, liên kết nghiệp vụ.
  _Vòng đời:_ `Đang dùng → Lưu trữ / Thùng rác → Xóa vĩnh viễn (theo chính sách)`.
- **Phiên bản:** Lưu số phiên bản, file gốc riêng tư, mã băm `sha256`, người tạo, ngày tạo, phiên bản parser, trạng thái xử lý và bản Markdown dẫn xuất.
  _Vòng đời:_ `Đang nhận → Xử lý → Sẵn sàng / Lỗi → Lịch sử`.
- **Quyền / Chia sẻ:** Lưu chủ thể, tài nguyên, hành động được phép, thời hạn và người cấp.
  _Vòng đời:_ `Hiệu lực → Thu hồi / Hết hạn`.

### 3.2. Yêu cầu lưu trữ và quản lý phiên bản

- **File gốc riêng tư & bất biến:** File gốc không bị ghi đè khi cập nhật; mỗi lần tải bản mới tạo một phiên bản mới có số phiên bản tăng dần và không trùng lặp kể cả khi upload đồng thời.
- **Cập nhật con trỏ phiên bản nguyên tử:** Con trỏ phiên bản hiện hành (`current-version`) phải cập nhật nguyên tử; tiến trình parse chậm của bản cũ không được ghi đè bản mới.
- **Bản Markdown dẫn xuất:** Chỉ là biểu diễn dẫn xuất phục vụ xem trước, lưu kèm vị trí nguồn, phiên bản parser và cảnh báo (nếu file scan ít chữ/lỗi ký hiệu). Không thay thế file gốc; không đánh dấu parse thành công chỉ vì đã tải file xong.
- **Kiểm soát xung đột đồng thời:** Chuyển trạng thái đã xác nhận hoặc 2 người cùng cập nhật cùng hồ sơ phải kiểm tra phiên bản hồ sơ để yêu cầu đối chiếu thay vì ghi đè.

### 3.3. Yêu cầu Retention và xóa tài liệu

- **Kiểm tra ràng buộc trước khi xóa:** Kiểm tra liên kết liên phân hệ (`AI / Knowledge`, `Sign`, `Project / Employees / Discuss`), thời hạn lưu và lệnh giữ chứng cứ trước khi cho phép xóa vĩnh viễn.
- **Thu hồi quyền trước, dọn chỉ mục sau:** Khi lưu trữ, thu hồi hoặc xóa, phải chặn truy cập tại hồ sơ gốc trước khi tiến trình nền dọn chỉ mục/vector RAG. Job retry không được làm hồi sinh tài liệu đã thu hồi hoặc xóa.
- **Các tham số bắt buộc `[Chốt ở G0]`:**
  - Danh sách định dạng file (MIME) được phép tải lên và giới hạn dung lượng tối đa/file.
  - Số ngày lưu trong Thùng rác và thời hạn lưu giữ (retention) theo từng loại tài liệu.
  - Chính sách kho lưu trữ ngoài (nếu có), tích hợp OCR và DLP.

---

## 4. Rủi ro truy cập trái phép và biện pháp kiểm soát

| Mã rủi ro   | Mô tả rủi ro                                                                                               |     Mức độ     | Biện pháp kiểm soát bắt buộc                                                                                                                              |
| ----------- | ---------------------------------------------------------------------------------------------------------- | :------------: | --------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **SEC-R01** | Đổi ID/tham số trên URL tải file trực tiếp để mở tài liệu của chủ/đơn vị khác (IDOR).                      |      Cao       | Kiểm tra server-side ACL/Record Rules ở mọi endpoint preview, download, export; không dùng `access_token` thay ACL.                                       |
| **SEC-R02** | Tài liệu bị thu hồi/xóa vẫn lộ tên hoặc nội dung qua Tìm kiếm, Cache hoặc AI/RAG khi vector chưa dọn xong. |      Cao       | Áp dụng ACL theo phạm vi cho search và cache; kiểm tra lại trạng thái/quyền trên hồ sơ gốc trước khi trả kết quả AI.                                      |
| **SEC-R03** | File tải lên chứa HTML/script độc hại kích hoạt XSS khi render bản xem Markdown.                           |      Cao       | Sanitize toàn bộ HTML/script trong Markdown trước khi hiển thị; tách biệt kho file gốc riêng tư và bản dẫn xuất.                                          |
| **SEC-R04** | Di chuyển thư mục hoặc tạo vòng lặp cây thư mục gây lỗi hệ thống hoặc leo thang quyền ngoài ý muốn.        | Trung bình–Cao | Cấm di chuyển thư mục vào chính nó hoặc nhánh con; kiểm tra quyền cả nguồn lẫn đích và quyền kế thừa trước khi move.                                      |
| **SEC-R05** | Đề xuất của AI tự động di chuyển file hoặc lộ thông tin thư mục ngoài quyền người dùng.                    |   Trung bình   | Snapshot đầu vào theo ACL hiện hành; chỉ đề nghị folder trong phạm vi được phép; bắt buộc người dùng xác nhận; đánh dấu `expired` nếu ACL/nguồn thay đổi. |
| **SEC-R06** | Lộ bí mật kỹ thuật (mật khẩu, token, khóa tích hợp) trên giao diện, log hoặc bản xuất.                     |      Cao       | Triển khai qua HTTPS/TLS; không đưa secrets vào UI/export/log; ghi audit log đầy đủ cho thao tác nhạy cảm.                                                |

---

## 5. Yêu cầu chất lượng & phi chức năng

- **Toàn vẹn & chống trùng (Idempotency):** Gửi lại cùng mã yêu cầu (upload, duyệt đề xuất AI, xóa, đồng bộ liên phân hệ) không được tạo thêm hiệu ứng nghiệp vụ trùng lặp.
- **Tác vụ nền (Async jobs):** Parse file, xuất hàng loạt và chạy model AI phải chạy nền khi vượt thời gian phản hồi thông thường; hiển thị rõ trạng thái (`chờ / đang chạy / hoàn tất / thất bại`) và mã tác vụ để theo dõi/retry.
- **Hiệu năng mục tiêu `[Chốt ở G0]`:** Ngưỡng thời gian phản hồi, số người dùng đồng thời, cấu hình hạ tầng, bộ dữ liệu và kịch bản đo kiểm phải được nhóm thống nhất trước khi sử dụng làm tiêu chí nghiệm thu.
- **Truy vết (Audit trail):** Lưu người thao tác, thời điểm, trạng thái trước/sau và lý do thay đổi đối với các hành động nhạy cảm (đổi quyền, di chuyển nhạy cảm, lưu trữ/xóa, duyệt AI).
- **Dễ sử dụng:** Hiển thị rõ đơn vị, múi giờ, điều kiện lọc, trạng thái xử lý và thông báo lỗi kèm hướng dẫn hành động tiếp theo.

---

## 6. Tiêu chí chấp nhận có thể kiểm thử (Acceptance Criteria)

| Mã AC         | Chức năng / Luồng                           |                       Phạm vi                        | Kịch bản kiểm thử chính (Pass khi đạt)                                                                                                                                                                                                                |
| ------------- | ------------------------------------------- | :--------------------------------------------------: | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **DOC-AC-01** | `DOC-MF-01` — Cây thư mục & di chuyển       |                       **MVP**                        | (1) **Given** thư mục A có con B; **When** di chuyển A vào A hoặc B; **Then** hệ thống chặn. (2) Di chuyển vào đích ngoài quyền → **Bị từ chối**. (3) Đề xuất AI không tự đổi ACL.                                                                    |
| **DOC-AC-02** | `DOC-MF-02` — Tải file & xử lý Markdown     |                       **MVP**                        | (1) Upload file mới → chỉ chuyển `Sẵn sàng` sau khi parse nền hoàn tất (không báo thành công chỉ vì tải xong). (2) File hỏng/scan ít chữ → báo lỗi/cảnh báo OCR rõ. (3) Markdown chứa `<script>`/HTML độc → bị sanitize, không thực thi.              |
| **DOC-AC-03** | `DOC-MF-03` — Cập nhật & chọn phiên bản     | **Increment sau — Bắt buộc trong phạm vi cuối cùng** | (1) Trích dẫn về bản cũ vẫn truy xuất đúng nội dung/checksum lịch sử. (2) 2 upload đồng thời → tạo 2 số phiên bản không trùng. (3) Parse chậm của bản cũ không ghi đè bản hiện hành. (4) Bản mới lỗi → giữ nguyên bản hiện hành.                      |
| **DOC-AC-04** | `DOC-MF-04` — Chia sẻ, tìm & đọc theo quyền |                       **MVP**                        | (1) Tìm kiếm, cây thư mục và AI không lộ tên/nội dung tài liệu ngoài quyền. (2) Đổi ID trên URL download không mở được file của chủ khác. (3) Thu hồi share → chặn ngay cả URL đã lưu, search và cache.                                               |
| **DOC-AC-05** | `DOC-MF-05` — Lưu trữ, thu hồi và xử lý xóa | **Increment sau — Bắt buộc trong phạm vi cuối cùng** | (1) Tài liệu đang có ràng buộc lưu bị chặn xóa vĩnh viễn. (2) Xóa hoặc lưu trữ làm link nguồn hiển thị đúng trạng thái hết hiệu lực. (3) Thu hồi quyền làm RAG/AI ngừng sử dụng file, kể cả khi chỉ mục chưa dọn; retry job không được hồi sinh file. |

| **DOC-AC-06** | `DOC-MF-06` (`PFR-06 / DOC-FR-06`) — AI phân loại & đề xuất thư mục | **MVP** | Đáp ứng `DOC-AI-01-RQ-01..10`: có checkpoint tự huấn luyện (không gọi API ngoài), 2 baseline (TF-IDF, keyword/template — `DOC-AI-01-RQ-06`), 2 ablation theo EXP-03 (`DOC-AI-01-RQ-06`), sàn 2.000 đối tượng độc lập (`DOC-AI-01-RQ-03`), ngưỡng Classification khóa ở G0, xử lý ca khó (nhiều loại, scan lỗi, thiếu quyền đích...), ≥ 30 ca tích hợp theo SYS-05 (`DOC-AI-01-RQ-10`) và demo model down. Người dùng phải xác nhận đề xuất trước khi áp dụng. |
| **DOC-AC-07** | `DOC-MF-07` (`PFR-07 / DOC-FR-07`) — AI trích metadata theo schema |
**Increment sau — Bắt buộc trong phạm vi cuối cùng** | Đáp ứng `DOC-AI-02-RQ-01..10`; có tối thiểu ba schema, checkpoint đã học, hai baseline, hai ablation, metric theo protocol và ít nhất 30 ca tích hợp. Kết quả phải gắn đúng phiên bản, có source span, kiểm tra quyền và được người dùng xác nhận; không nghiệm thu bằng output ghi cứng hoặc screenshot. |

---

## 7. Checklist phối hợp nhóm sau khi thống nhất Scope

- [ ] Phối hợp với **Sơn** (`son/documents-ai`, phụ trách `PFR-06 / DOC-FR-06`) để cập nhật vào tiêu chí nghiệm thu: đầu vào, đầu ra, dữ liệu mẫu, baseline, tiêu chí đánh giá và cách người dùng xác nhận đề xuất của AI trước khi lập trình.
- [ ] Duyệt lại **Ma trận phân quyền** (mục 2) với nhóm trưởng và xác nhận việc tách/gộp vai trò _Retention Officer_.
- [ ] Chốt các tham số **`[Chốt ở G0]`**: định dạng MIME, giới hạn dung lượng file, số ngày lưu Thùng rác, thời hạn retention theo từng loại tài liệu và chính sách OCR/DLP.
- [ ] Hoàn thành G0 cho **`PFR-07 / DOC-FR-07`**: chốt tối thiểu ba schema metadata, dữ liệu và nhãn field/value/span, model, baseline, ablation, metric, quyền, phiên bản và protocol nghiệm thu trước khi code hoặc train.
- [ ] Kiểm tra chéo với các tài liệu khác trong `odoo-documents/docs/` và chờ nhóm trưởng review/merge Pull Request từ nhánh `chuong/documents-security` vào `main`.
