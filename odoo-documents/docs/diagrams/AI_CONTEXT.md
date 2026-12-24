# AI CONTEXT DIAGRAM – ODOO DOCUMENTS

## 1. Mục đích

Sơ đồ AI Context mô tả phạm vi tương tác giữa người dùng,
người kiểm duyệt, hệ thống Odoo Documents và dịch vụ AI nội bộ.

AI đóng vai trò hỗ trợ xử lý tài liệu. Quyết định nghiệp vụ
cuối cùng thuộc về người có thẩm quyền.

## 2. AI Context Diagram

```mermaid
flowchart LR
    EU["End-User"]
    RV["Reviewer"]
    AD["Administrator"]
    DOC["Odoo Documents"]
    AI["Local AI Service"]

    EU -->|Gửi yêu cầu xử lý tài liệu| DOC
    DOC -->|Trạng thái và kết quả| EU

    DOC -->|Kết quả cần kiểm duyệt| RV
    RV -->|Chấp nhận, chỉnh sửa hoặc từ chối| DOC

    AD -->|Cấu hình và chính sách| DOC

    DOC -->|Input snapshot và yêu cầu AI| AI
    AI -->|Kết quả đề xuất và thông tin truy vết| DOC
```

## 3. Thành phần tham gia

| Thành phần       | Vai trò                                                 |
| ---------------- | ------------------------------------------------------- |
| End-User         | Gửi yêu cầu xử lý tài liệu và xem kết quả theo quyền    |
| Reviewer         | Kiểm tra, chỉnh sửa, chấp nhận hoặc từ chối kết quả AI  |
| Administrator    | Quản lý cấu hình, quyền và chính sách hệ thống          |
| Odoo Documents   | Quản lý nghiệp vụ, dữ liệu, quyền và quá trình xử lý AI |
| Local AI Service | Thực hiện suy luận AI và trả về kết quả đề xuất         |

## 4. Chức năng AI

| Mã        | Chức năng                             | Đầu ra                            |
| --------- | ------------------------------------- | --------------------------------- |
| DOC-AI-01 | Phân loại tài liệu và đề xuất thư mục | Nhãn, thư mục đề xuất, độ tin cậy |
| DOC-AI-02 | Trích xuất metadata theo schema       | Giá trị, bằng chứng và độ tin cậy |

## 5. Ranh giới trách nhiệm

- Odoo Documents chịu trách nhiệm kiểm tra quyền truy cập.
- Local AI Service chỉ nhận dữ liệu cần thiết cho yêu cầu xử lý.
- Kết quả AI phải gắn với phiên bản tài liệu và input snapshot.
- AI không trực tiếp thay đổi dữ liệu nghiệp vụ hoặc ACL.
- Reviewer kiểm tra kết quả trước khi hệ thống áp dụng.
- Odoo Documents kiểm tra lại quyền và tính hợp lệ trước khi lưu kết quả được duyệt.
- Không sử dụng API AI cloud bên thứ ba.

## 6. Truy vết yêu cầu

- DOC-FR-06 / DOC-MF-06 / DOC-AI-01 / DOC-AC-06.
- DOC-FR-07 / DOC-MF-07 / DOC-AI-02 / DOC-AC-07.

## 7. Tài liệu liên quan

- [SRS](../SRS.md)
- [Main Flows](../MAIN_FLOWS.md)
- [AI Requirements](../AI_REQUIREMENTS.md)
- [Security and Acceptance](../SECURITY_AND_ACCEPTANCE.md)
- [G0 Technical Design](../G0_TECHNICAL_DESIGN.md)
