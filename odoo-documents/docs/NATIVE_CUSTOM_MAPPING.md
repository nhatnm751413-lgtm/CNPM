# Mapping chức năng quản lý tài liệu: Native và Custom (Odoo 19)

Task Jira: KAN-24
Môi trường: Odoo 19.0-20261203, database lab_erp, container odoo-lab-web-1 (Docker)

## 1. Căn cứ kiểm chứng
| Nguồn | Nội dung |
|---|---|
| docs/evidence/verify_modules.txt | Trạng thái module base, mail, knowledge, documents trong DB |
| docs/evidence/addons_check.txt | Danh sách addon khớp base/mail/documents/knowledge trong thư mục addons core |
| docs/evidence/verify_attachment.txt | Field thực tế của model ir.attachment |

## 2. Kết quả module
| Module | Kết quả | Trạng thái |
|---|---|---|
| base | 19.0.1.3, installed, LGPL-3 | Đã xác minh |
| mail | 19.0.1.19, installed, LGPL-3 | Đã xác minh |
| documents | Không có trong addons core và không có bản ghi trong DB | Chưa xác minh là có sẵn |
| knowledge | Bản ghi DB, license OEEL-1, uninstallable. Chưa kiểm tra đường dẫn addon | Không dùng được trên môi trường này |

## 3. Bảng Native và Custom
| Chức năng | Phân loại | Căn cứ | Ghi chú |
|---|---|---|---|
| Lưu file gắn với bản ghi nghiệp vụ (res_model, res_id) | Native (ir.attachment) | Field đã xác minh | Chưa kiểm thử hành vi |
| Lưu nội dung file, checksum, mimetype | Native (ir.attachment) | Field đã xác minh | Chưa kiểm thử hành vi |
| Link chia sẻ công khai (access_token, public) | Native, nhưng KHÔNG dùng làm ACL nội bộ | Field đã xác minh | Không dùng thay thế phân quyền |
| Thư mục, cây thư mục, tag, workspace | Chưa xác định | Không có module documents | Đề xuất custom hoặc cần cài documents (chưa xác minh) |
| Quản lý phiên bản (version), so sánh, chọn bản hiện tại | Custom (đề xuất) | Không có field version trong ir.attachment | Cần thiết kế model mới |
| Phân quyền theo thư mục/tài liệu | Custom (đề xuất) | Chưa có model thư mục | Cần group, ACL, record rule riêng |
| Lưu trữ, thùng rác, thu hồi quyền | Chưa xác định | Chưa kiểm tra | Cần kiểm tra trong documents hoặc custom |
| Markdown dẫn xuất từ file gốc | Custom | Không có field trong ir.attachment | Cần job xử lý và model lưu |
| Phân loại và đề xuất vị trí bằng AI (DOC-AI-01 / PFR-06) | Custom, thuộc MVP hiện tại | Chưa triển khai | Model tự huấn luyện, không dùng API ngoài |
| Trích metadata theo schema bằng AI (DOC-AI-02 / PFR-07) | Custom, giai đoạn sau | Chỉ tham khảo | Không tính vào nghiệm thu MVP |
## Phạm vi triển khai thống nhất

| PFR | Hướng thực hiện | Giai đoạn |
|---|---|---|
| PFR-01 | Custom model cây thư mục | Week 2 MVP |
| PFR-02 | Dùng ir.attachment, bổ sung giao diện custom | Week 2 MVP |
| PFR-03 | Custom quản lý phiên bản | Vòng sau |
| PFR-04 | Custom group, ACL và record rule | Week 2 MVP |
| PFR-05 | Chưa triển khai | Giai đoạn sau |
| PFR-06 | Custom AI phân loại và gợi ý thư mục | Week 2 MVP |
| PFR-07 | Chưa triển khai | Giai đoạn sau |

## 4. Phần AI

- **DOC-AI-01 (PFR-06): phân loại tài liệu và đề xuất vị trí trong cây thư mục.** Đây là phần triển khai hiện tại, thuộc MVP và nghiệm thu của đồ án.
- **DOC-AI-02 (PFR-07): trích metadata có schema theo loại tài liệu.** Chỉ giữ để tham khảo cho giai đoạn sau. Không thuộc nghiệm thu MVP.

Yêu cầu chung khi triển khai: model tự huấn luyện, không gọi API bên thứ ba thay cho phần học, có nguồn và đánh giá theo chuẩn AI. Prompt hoặc model nền nguyên trạng không được coi là đạt.
## 5. Hạn chế và vấn đề cần nhóm thống nhất
- Module documents không có trên môi trường khảo sát. Cần quyết định: cài bản khác, dùng custom hoàn toàn, hay xác minh lại.
- Knowledge là Enterprise (OEEL-1). Cần quyết định có dùng hay không.
- Chưa kiểm thử hành vi của ir.attachment (quyền đọc/ghi, tải file, xóa).
- Chưa chốt storage, retention và phiên bản.
- Các link tương đối trong tài liệu nguồn cần được kiểm tra lại trước khi nộp bản chính thức.