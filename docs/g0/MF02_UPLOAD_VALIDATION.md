# DOC-MF-02: Tải tệp và xử lý bản xem Markdown (G0)

Task Jira: KAN-35
Môi trường: Odoo 19.0 (19.0-20261203), database lab_erp, container odoo-lab-web-1

## 1. Lưu trữ tệp qua ir.attachment
| Kiểm tra | Kết quả | Căn cứ |
|---|---|---|
| Tạo và đọc lại nội dung | READBACK_OK True | evidence/probe_storage.txt |
| Checksum SHA-1 | SHA1_OK True | evidence/probe_storage.txt |
| Vị trí lưu | Filestore (store_fname dạng `94/94df...`), không lưu trong cột DB | evidence/probe_storage.txt |
| Rollback probe | PROBE_ROWS 0 sau rollback | evidence/probe_check.txt |

Lưu ý: rollback xóa bản ghi DB nhưng không xóa file trong filestore. Đây là file mồ côi, chờ garbage collection của Odoo.

## 2. Thư viện parser
| Thư viện | Trạng thái |
|---|---|
| pdfminer | OK (đọc được PDF hợp lệ) |
| PyPDF2 | OK nhưng đã deprecated, không dùng làm chuẩn |
| pypdf | MISSING |
| docx | MISSING, chưa có parser DOCX |
| markdown | MISSING, không cần cho `.md` thuần |

Căn cứ: evidence/parser_libs.txt. Markdown và TXT đọc bằng Python thuần, không phụ thuộc thư viện.

## 3. Ca kiểm thử parse (bộ mẫu 7 file)
| File | Upload | Parse | Lý do |
|---|---|---|---|
| valid.pdf | Có | OK | chars 44 |
| valid.md | Có | OK | utf-8 |
| valid.txt | Có | OK | utf-8 |
| broken.pdf | Có | FAIL | PDFSyntaxError |
| spoof.pdf | Có | FAIL | PDFSyntaxError (đuôi .pdf, nội dung không phải PDF) |
| latin1.txt | Có | FAIL | UnicodeDecodeError |
| empty.txt | Có | FAIL | file rỗng |

Căn cứ: evidence/parse_results.txt. Upload và parse là hai trạng thái riêng: file tải lên thành công vẫn có thể FAIL khi parse.

## 4. Bảo toàn tệp gốc

Bộ mẫu gồm 7 file tại `docs/g0/evidence/samples/` (chưa đưa vào repo). SHA-256 được ghi tại `evidence/hash_before.txt` và `evidence/hash_recheck.txt` (7 file). `evidence/hash_after.txt` thiếu `valid.pdf`; nguyên nhân chưa xác định, file này không dùng làm căn cứ.

Bằng chứng parser không ghi đè file gốc: `evidence/hash_run_<thời điểm>.txt`, chạy trên Windows, Python 3.14.2, pdfminer.six 20260107, với bản sao của `parse_samples.py` trỏ tới thư mục mẫu (bản sao nằm ngoài repo, trong `%TEMP%`). BEFORE và AFTER có cùng 7 hash, DIFF rỗng, kết quả parse khớp bảng kỳ vọng. Bằng chứng này chỉ áp dụng cho lần chạy và bộ mẫu này.

Bằng chứng gốc `evidence/parse_results.txt` được tạo trong container Docker.Bằng chứng gốc `parse_results.txt` được tạo trong container Docker.
## 5. Giới hạn

- PDF thử nghiệm chỉ có một trang, 44 ký tự. Chưa kiểm thử PDF nhiều trang, có ảnh, bảng hoặc scan.
- Chưa có parser DOCX (python-docx chưa cài). DOCX nằm ngoài phạm vi G0.
- Chưa xác định giới hạn dung lượng upload. Chưa đo bằng file lớn.
- Bộ mẫu `samples/` chưa đưa vào repo. Hash chỉ kiểm chứng được trên máy đã tạo ra chúng.
- Bảo mật truy cập tệp gốc (ATT-01 đến ATT-05 trong MF04/MF05 mục 5) không thuộc phạm vi kiểm thử của MF02. Xem mục 6 để biết trạng thái.

## 6. Trạng thái các hạng mục bảo mật và vòng đời

Nguồn: `odoo-documents/docs/g0/MF04_MF05_SECURITY_VALIDATION.md`. Trạng thái ghi tại thời điểm viết, chưa phải kết quả triển khai.

### 6.1. Truy cập tệp gốc (mục 5 của tài liệu)

| Mã | Yêu cầu | Trạng thái |
|---|---|---|
| ATT-01 | Chặn IDOR qua `/web/content/<id>` | Cần test thực tế (TC-04-03, KAN-35) |
| ATT-02 | Tách Preview và Download; `can_download` chặn route native | Cần test thực tế (TC-04-04, KAN-35) |
| ATT-03 | Cấm `access_token` và `public=True` cho tài liệu nội bộ; upload lỗi không để orphan | Đã chốt nguyên tắc; chưa kiểm chứng trên lab |
| ATT-04 | Controller download kiểm tra trạng thái thời gian thực | Cần test thực tế (TC-04-05, KAN-35) |
| ATT-05 | Sanitize HTML/script khi render Markdown; `Content-Disposition: attachment`, `nosniff` | Đã chốt nguyên tắc; chưa có ca kiểm thử |

Tên method `check()`, `_to_http_stream()` và tham số `raw` của `ir.attachment` chưa được xác nhận trên Odoo 19.

### 6.2. Vòng đời và thu hồi quyền (mục 6 của tài liệu)

- Chuyển trạng thái (`active`, `archived`, `trashed`) do Manager hoặc Retention Officer thực hiện. Permanent Purge chỉ được thực hiện khi thỏa đủ sáu điều kiện của tài liệu.
- Thu hồi quyền chia sẻ đặt `state = 'revoked'`, ghi `audit_log`, và có hiệu lực ngay với danh sách, preview, download, URL đã lưu, cache và AI.
- Quyền có `expires_at` được kiểm tra tại thời điểm truy cập. Cron chỉ cập nhật `state = 'expired'`.
- Lưu trữ và cơ chế thùng rác (`trashed_at`) đã chốt.
- Cửa sổ khôi phục 30 ngày, `retention_hold`, bảng thời hạn theo loại tài liệu và code Permanent Purge **chờ duyệt G0**, chưa triển khai.

### 6.3. Kiểm tra theo mã test (TC-05, mục 5 của tài liệu)

Các ca TC-05-01 đến TC-05-09 mô tả vòng đời và xóa vĩnh viễn. Chưa có ca nào được chạy trong MF02. Ghi rõ trạng thái khi triển khai.

### 6.4. Đầu việc mở liên quan đến KAN-35 (mục 9 của tài liệu)

- Chạy thực tế TC-04-03, TC-04-04, TC-04-05 trên Odoo 19 Community (Docker) để chốt phương án khóa route native `/web/content`. **Chưa chốt.**
- Các đầu việc khác của mục 9 thuộc KAN-34, KAN-36, KAN-38 và nhóm trưởng. Không thuộc phạm vi MF02.

### 6.5. Ngoài phạm vi MF02

- Bảo mật AI (DOC-AI-01, DOC-AI-02, mục 7 của tài liệu): thuộc giai đoạn sau.
- Parser DOCX: chưa cài thư viện, nằm ngoài G0.
