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

Bộ mẫu gồm 7 file tại `docs/g0/evidence/samples/` (chưa đưa vào repo). SHA-256 được ghi tại ba nơi:
- `evidence/hash_host.txt` và `evidence/hash_container.txt`: hai lần tính trên máy host và trong container. Hai file giống nhau cho cả 7 file.
- `evidence/hash_recheck.txt`: kiểm tra lại với đường dẫn tương đối, khớp với hai file trên.

`evidence/hash_after.txt` chỉ có 6 file, thiếu `valid.pdf`. Nguyên nhân chưa xác định; file này không dùng làm căn cứ.

Chưa có bằng chứng riêng để khẳng định parser không ghi đè file gốc. Cần kiểm tra bằng cách so sánh hash trước và sau khi chạy parser.

## 5. Giới hạn

- PDF thử nghiệm chỉ có một trang, 44 ký tự. Chưa kiểm thử PDF nhiều trang, có ảnh, bảng hoặc scan.
- Chưa có parser DOCX (python-docx chưa cài). DOCX nằm ngoài phạm vi G0.
- Chưa xác định giới hạn dung lượng upload. Chưa đo bằng file lớn.
- Bộ mẫu `samples/` chưa đưa vào repo. Hash chỉ kiểm chứng được trên máy đã tạo ra chúng.
- Bảo mật truy cập tệp gốc (ATT-01 đến ATT-05 trong MF04/MF05 mục 5) không thuộc phạm vi kiểm thử của MF02. Xem mục 6 để biết trạng thái.

## 6. Trạng thái các hạng mục bảo mật

Nguồn: `odoo-documents/docs/g0/MF04_MF05_SECURITY_VALIDATION.md`. Trạng thái là tại thời điểm viết.

| Mã | Yêu cầu | Trạng thái |
|---|---|---|
| ATT-01 | IDOR qua `/web/content/<id>`: `res_model`, `res_id`, `public=False`, kiểm tra quyền khi tải | Chốt nguyên tắc; cần test thực tế |
| ATT-02 | Tách Preview và Download; `can_download` chặn route native | Cần test thực tế |
| ATT-03 | Cấm `access_token` và `public=True` cho tài liệu nội bộ; upload lỗi không để orphan | Chốt nguyên tắc; chưa kiểm chứng trên lab |
| ATT-04 | Controller download kiểm tra `document.access` và `document.state` theo thời gian thực | Cần test thực tế |
| ATT-05 | Sanitize HTML/script khi render Markdown; `Content-Disposition: attachment`, `nosniff` | Chốt nguyên tắc; chưa có ca kiểm thử |
| Vòng đời (MF04/05 mục 6.1) | active → archived / trashed; Permanent Purge theo Retention | Chưa triển khai |
| Thu hồi quyền (mục 6.2) | state `revoked`, ghi `audit_log` | Chưa triển khai |
| Chặn `unlink` trực tiếp (mục 4.1) | Không cấp quyền `unlink` qua ACL cho version, document, audit log | Chưa triển khai |
| Override `write()` (mục 4.2, quy tắc 5) | Khóa `state`, `current_version_id`, `retention_hold`, `role` | Chưa triển khai |
| Khóa dòng `SELECT ... FOR UPDATE` | Kỹ thuật | Chưa kiểm thử trên Odoo 19 |
| `check()`, `_to_http_stream()`, tham số `raw` | Kỹ thuật | Chưa kiểm chứng trên Odoo 19 |

Ghi chú: mục 6.2, 6.3 và mục 9 của tài liệu bảo mật chưa được đọc đầy đủ. Cần bổ sung sau khi đọc.