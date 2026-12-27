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
Chưa có bằng chứng riêng để khẳng định parser không ghi đè file gốc. Cần kiểm tra bằng cách so sánh hash trước và sau khi chạy parser.

## 5. Giới hạn
- PDF thử nghiệm chỉ có một trang, 44 ký tự. Chưa kiểm thử PDF nhiều trang, có ảnh, bảng, hoặc scan.
- Chưa có parser DOCX.
- Chưa xác định giới hạn dung lượng (không tìm thấy tham số trong DB, chưa đo bằng file lớn).
- Chưa kiểm thử quyền truy cập attachment qua RPC và download.

## 6. Chưa hoàn thành
- DOC-AC-02 đầy đủ (chưa có text để lập danh sách ca kiểm thử).
- Ý kiến Tuấn (cấu trúc phiên bản) và Chương (bảo mật attachment).
- Quyết định commit thư mục `docs/g0/evidence/samples/` (file không hợp lệ có chủ đích).