# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

## ODOO DOCUMENTS MANAGEMENT SYSTEM

| Thông tin          | Nội dung               |
| ------------------ | ---------------------- |
| Dự án              | Odoo Documents         |
| Học phần           | Công nghệ phần mềm     |
| Nền tảng           | Odoo 19.0 Community    |
| Add-on             | erp_documents_student  |
| Phiên bản tài liệu | 1.0                    |
| Ngày cập nhật      | 24/12/2026             |
| Task Jira          | KAN-32                 |
| Người phụ trách    | Trương Anh Tuấn        |
| Trạng thái         | Draft – Pending Review |

## 1. Introduction

### 1.1. Purpose

Tài liệu Software Requirements Specification (SRS) xác định mục tiêu, phạm vi, đối tượng sử dụng, yêu cầu chức năng, yêu cầu phi chức năng và các ràng buộc của phân hệ Odoo Documents.

Tài liệu là cơ sở thống nhất giữa các thành viên trong quá trình thiết kế, lập trình, kiểm thử, tích hợp và nghiệm thu phần mềm.

### 1.2. Software Project Vision

Xây dựng phân hệ quản lý tài liệu trên Odoo 19 Community, cho phép người dùng tổ chức, tải lên, quản lý phiên bản, tìm kiếm, chia sẻ và kiểm soát quyền truy cập tài liệu trong một môi trường tập trung.

Hệ thống tích hợp AI chạy trên hạ tầng nội bộ nhằm hỗ trợ phân loại tài liệu, đề xuất thư mục và trích xuất metadata, đồng thời bảo đảm quyền quyết định cuối cùng thuộc về con người.

### 1.3. Project Objectives

- Tổ chức tài liệu theo cấu trúc thư mục phân cấp.
- Quản lý nội dung và lịch sử phiên bản tài liệu.
- Kiểm soát quyền truy cập, chia sẻ và tìm kiếm.
- Quản lý vòng đời tài liệu.
- Tích hợp hai chức năng AI bắt buộc.
- Bảo đảm khả năng truy vết, kiểm thử và nghiệm thu hệ thống.

### 1.4. Reference Documents

| Tài liệu                                                 | Vai trò                             |
| -------------------------------------------------------- | ----------------------------------- |
| [PROJECT_SCOPE.md](PROJECT_SCOPE.md)                     | Phạm vi, mục tiêu và giới hạn dự án |
| [FUNCTION_CATALOG.md](FUNCTION_CATALOG.md)               | Danh mục chức năng và phân công     |
| [FUNCTIONAL_REQUIREMENTS.md](FUNCTIONAL_REQUIREMENTS.md) | Yêu cầu chức năng chi tiết          |
| [AI_REQUIREMENTS.md](AI_REQUIREMENTS.md)                 | Yêu cầu đối với hai chức năng AI    |
| [NATIVE_CUSTOM_MAPPING.md](NATIVE_CUSTOM_MAPPING.md)     | Phân tích Native và Custom          |
| [SECURITY_AND_ACCEPTANCE.md](SECURITY_AND_ACCEPTANCE.md) | Bảo mật và tiêu chí nghiệm thu      |
| [MAIN_FLOWS.md](MAIN_FLOWS.md)                           | Đặc tả luồng nghiệp vụ              |
| [G0_TECHNICAL_DESIGN.md](G0_TECHNICAL_DESIGN.md)         | Thiết kế kỹ thuật và điều kiện G0   |

Các tài liệu trên là thành phần liên kết của SRS. Những thay đổi ảnh hưởng đến phạm vi hoặc yêu cầu phải được cập nhật nhất quán giữa các tài liệu.

## 2. Overall Description

### 2.1. Product Perspective

Odoo Documents được xây dựng dưới dạng add-on mở rộng trên nền tảng Odoo 19 Community.

Hệ thống tận dụng các thành phần có sẵn như base, mail và ir.attachment, đồng thời bổ sung các thành phần custom để quản lý thư mục, tài liệu, phiên bản, quyền truy cập và kết quả AI.

Dịch vụ AI nội bộ thực hiện suy luận và trả kết quả đề xuất. Các thao tác nghiệp vụ và kiểm tra quyền vẫn thuộc trách nhiệm của hệ thống Documents.

### 2.2. System Actors

| Actor            | Trách nhiệm                                                          |
| ---------------- | -------------------------------------------------------------------- |
| End-User         | Thực hiện các thao tác quản lý tài liệu trong phạm vi quyền được cấp |
| Reviewer         | Kiểm tra, chỉnh sửa, chấp nhận hoặc từ chối kết quả AI               |
| Administrator    | Quản lý cấu hình, nhóm quyền và chính sách hệ thống                  |
| Local AI Service | Thực hiện suy luận AI và trả về kết quả đề xuất                      |

End-User và Reviewer là các vai trò tương tác nghiệp vụ, không mặc nhiên tương đương với nhóm quyền kỹ thuật trong Odoo.

Việc ánh xạ các vai trò này với Folder Manager, Contributor, Reader và các nhóm quyền liên quan phải được xác định trong thiết kế G0.

### 2.3. Operating Environment

- Nền tảng ứng dụng: Odoo 19.0 Community.
- Hệ quản trị cơ sở dữ liệu: PostgreSQL 15 theo môi trường phát triển hiện tại.
- Môi trường triển khai phát triển: Docker.
- Ngôn ngữ lập trình chính: Python.
- Giao diện và cấu hình Odoo: XML.
- Quản lý mã nguồn: Git và GitHub.
- Quản lý công việc: Jira.
- Dịch vụ AI: triển khai trên hạ tầng nội bộ.

### 2.4. Project Scope

Phạm vi cuối cùng bao gồm đầy đủ bảy chức năng PFR-01 đến PFR-07.

Cả DOC-AI-01 và DOC-AI-02 đều là chức năng bắt buộc. Việc phân chia Increment chỉ xác định thứ tự triển khai, không làm thay đổi phạm vi cuối cùng.

Chi tiết phạm vi được quy định tại PROJECT_SCOPE.md.

### 2.5. Project Limits

- Không phụ thuộc vào Odoo Enterprise khi chưa có quyền sử dụng hợp lệ.
- Không sử dụng API AI cloud bên thứ ba.
- Không cho phép AI tự động thay đổi ACL, nội dung gốc hoặc vị trí tài liệu.
- Không sử dụng public attachment token thay thế cơ chế phân quyền nội bộ.
- Không cam kết AI nhận dạng chính xác mọi loại tài liệu.
- Không triển khai hệ thống DLP cấp doanh nghiệp.
- Không triển khai mã nguồn chức năng hoặc huấn luyện AI khi các điều kiện G0 tương ứng chưa được đáp ứng.

## 3. System Context

### 3.1. AI Context

Sơ đồ AI Context mô tả mối quan hệ giữa End-User, Reviewer, hệ thống Odoo Documents và Local AI Service.

Luồng tương tác tổng quát:

1. End-User gửi yêu cầu xử lý tài liệu.
2. Odoo Documents kiểm tra quyền và xác định input snapshot.
3. Hệ thống gửi dữ liệu hợp lệ đến Local AI Service.
4. Local AI Service trả về kết quả đề xuất và thông tin truy vết.
5. Reviewer kiểm tra kết quả.
6. Odoo Documents kiểm tra lại quyền, phiên bản và tính hợp lệ trước khi áp dụng kết quả được chấp nhận.
7. Hệ thống lưu kết quả và lịch sử xử lý.

Sơ đồ chi tiết: [AI_CONTEXT.md](diagrams/AI_CONTEXT.md).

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

### 3.2. Use Case Diagram

Use Case Diagram thể hiện các chức năng chính của hệ thống và mối quan hệ giữa các actor.

Sơ đồ tập trung vào bảy nhóm chức năng bắt buộc, không mô tả các thao tác giao diện nhỏ lẻ.

Sơ đồ chi tiết: [USE_CASE.md](diagrams/USE_CASE.md).

### 3.3. Activity Diagrams

Activity Diagram mô tả trình tự xử lý nghiệp vụ, các điểm kiểm tra điều kiện, nhánh ngoại lệ và kết quả của từng Main Flow.

Sơ đồ chi tiết: [ACTIVITY_DIAGRAMS.md](diagrams/ACTIVITY_DIAGRAMS.md).

## 4. Functional Requirements

### 4.1. Functional Requirement Catalog

| PFR    | Requirement | Main Flow | Chức năng                                 |
| ------ | ----------- | --------- | ----------------------------------------- |
| PFR-01 | DOC-FR-01   | DOC-MF-01 | Quản lý cây thư mục và di chuyển tài liệu |
| PFR-02 | DOC-FR-02   | DOC-MF-02 | Tải lên và quản lý nội dung tài liệu      |
| PFR-03 | DOC-FR-03   | DOC-MF-03 | Quản lý phiên bản tài liệu                |
| PFR-04 | DOC-FR-04   | DOC-MF-04 | Chia sẻ, tìm kiếm và truy cập theo quyền  |
| PFR-05 | DOC-FR-05   | DOC-MF-05 | Lưu trữ, thu hồi quyền và xóa tài liệu    |
| PFR-06 | DOC-FR-06   | DOC-MF-06 | AI phân loại tài liệu và đề xuất thư mục  |
| PFR-07 | DOC-FR-07   | DOC-MF-07 | AI trích xuất metadata theo schema        |

Các yêu cầu chi tiết và tiêu chí chấp nhận được duy trì trong FUNCTIONAL_REQUIREMENTS.md, AI_REQUIREMENTS.md và SECURITY_AND_ACCEPTANCE.md.

### 4.2. Main Flow Assignment

| Main Flow | Người phụ trách chính |
| --------- | --------------------- |
| DOC-MF-01 | Dương Vĩnh Hưng       |
| DOC-MF-02 | Nhật                  |
| DOC-MF-03 | Trương Anh Tuấn       |
| DOC-MF-04 | Võ Nguyễn Anh Chương  |
| DOC-MF-05 | Võ Nguyễn Anh Chương  |
| DOC-MF-06 | Nguyễn Trọng Sơn      |
| DOC-MF-07 | Nguyễn Trọng Sơn      |

Mỗi thành viên phải nắm rõ actor, trigger, precondition, main flow, alternative flow, exception flow và postcondition của chức năng mình phụ trách.

Chi tiết nghiệp vụ được đặc tả trong MAIN_FLOWS.md.

## 5. Artificial Intelligence Requirements

### 5.1. DOC-AI-01 – Document Classification and Folder Recommendation

Hệ thống hỗ trợ phân loại tài liệu dựa trên taxonomy được xác định và đề xuất thư mục phù hợp.

Kết quả phải có thông tin độ tin cậy, phiên bản mô hình và dữ liệu đầu vào tương ứng. Reviewer có quyền chấp nhận, chỉnh sửa hoặc từ chối kết quả.

AI không được tự động di chuyển tài liệu.

### 5.2. DOC-AI-02 – Metadata Extraction

Hệ thống hỗ trợ trích xuất metadata theo schema của từng loại tài liệu.

Kết quả phải có giá trị được trích xuất, thông tin bằng chứng và độ tin cậy phù hợp. Reviewer kiểm tra trước khi hệ thống áp dụng kết quả vào dữ liệu nghiệp vụ.

AI không được tự động ghi đè metadata đã được xác nhận.

### 5.3. AI Governance

- Hai chức năng AI phải được đánh giá riêng biệt.
- Dữ liệu, schema, taxonomy, baseline, ablation và metric phải được xác định theo bộ yêu cầu AI.
- Kết quả AI phải gắn với phiên bản tài liệu và input snapshot.
- Hệ thống phải hỗ trợ xử lý trường hợp AI không đủ căn cứ đưa ra kết quả.
- Quyền truy cập phải được kiểm tra khi tạo yêu cầu, đọc kết quả và áp dụng đề xuất.
- Kết quả xử lý phải có khả năng truy vết.
- Các điều kiện G0 chưa đạt phải được ghi nhận là blocker.

Các yêu cầu và ngưỡng đánh giá chi tiết được quy định trong AI_REQUIREMENTS.md.

## 6. Non-Functional Requirements

Các mã NFR dưới đây là mã nội bộ phục vụ tổ chức SRS, không thay thế mã yêu cầu gốc của giảng viên.

| Mã     | Nhóm yêu cầu    | Nội dung                                                     |
| ------ | --------------- | ------------------------------------------------------------ |
| NFR-01 | Security        | Kiểm tra quyền phía server và ngăn truy cập trái phép        |
| NFR-02 | Data Integrity  | Bảo toàn nội dung gốc, phiên bản và tính nhất quán dữ liệu   |
| NFR-03 | Reliability     | Xử lý lỗi, retry và ngăn thao tác lặp gây sai lệch dữ liệu   |
| NFR-04 | Performance     | Xử lý tài liệu và AI trong giới hạn tài nguyên được xác định |
| NFR-05 | Usability       | Giao diện rõ ràng, hỗ trợ thao tác và phản hồi trạng thái    |
| NFR-06 | Maintainability | Mã nguồn có cấu trúc, dễ bảo trì và kiểm thử                 |
| NFR-07 | Compatibility   | Tương thích với môi trường Odoo mục tiêu                     |
| NFR-08 | Auditability    | Truy vết thao tác nghiệp vụ, phiên bản và kết quả AI         |
| NFR-09 | Privacy         | Không gửi dữ liệu tài liệu đến dịch vụ AI cloud bên thứ ba   |

Các ngưỡng định lượng chưa được xác định phải được chốt tại G0 hoặc theo yêu cầu gốc tương ứng. Không được tự tuyên bố đạt yêu cầu phi chức năng khi chưa có kiểm thử.

## 7. Data and Security Requirements

### 7.1. Data Requirements

Hệ thống cần quản lý các nhóm dữ liệu chính:

- Thư mục.
- Tài liệu và nội dung tệp.
- Phiên bản tài liệu.
- Quyền truy cập và chia sẻ.
- Trạng thái vòng đời tài liệu.
- Yêu cầu xử lý AI.
- Kết quả phân loại và đề xuất thư mục.
- Kết quả trích xuất metadata.
- Lịch sử xử lý và truy vết.

Tên model, field, relation, constraint và XML ID chính thức được xác định trong G0_TECHNICAL_DESIGN.md.

### 7.2. Security Requirements

- Áp dụng ACL và Record Rule phù hợp với mô hình phân quyền.
- Kiểm tra quyền đối với thư mục, tài liệu, phiên bản và attachment.
- Ngăn truy cập trực tiếp vào dữ liệu không được cấp quyền.
- Không làm lộ metadata thông qua tìm kiếm hoặc kết quả AI.
- Kiểm tra lại quyền trước khi áp dụng đề xuất AI.
- Kiểm soát quyền sau khi tài liệu được di chuyển, lưu trữ hoặc thu hồi chia sẻ.
- Không cho phép retry job khôi phục dữ liệu đã bị vô hiệu hóa trái với chính sách.

Chi tiết được quy định trong SECURITY_AND_ACCEPTANCE.md.

## 8. Implementation Constraints and Dependencies

### 8.1. Increment 1

- PFR-01 – Quản lý thư mục.
- PFR-02 – Tải lên và quản lý nội dung.
- PFR-04 – Chia sẻ, tìm kiếm và truy cập theo quyền.
- PFR-06 – AI phân loại và đề xuất thư mục.

Increment 1 phải có nền tảng quản lý phiên bản tối thiểu, định danh phiên bản hiện hành, input snapshot và kiểm soát quyền để phục vụ DOC-AI-01.

### 8.2. Increment 2

- PFR-03 – Quản lý phiên bản hoàn chỉnh.
- PFR-05 – Lưu trữ, thu hồi quyền và xóa tài liệu.
- PFR-07 – AI trích xuất metadata.

Các chức năng này vẫn thuộc phạm vi bắt buộc cuối cùng.

### 8.3. G0 Technical Gate

Trước khi triển khai, nhóm phải xác định:

- Edition và các thành phần Native/Custom.
- Model, field, relation, state và XML ID.
- Storage, version và retention.
- ACL, Record Rule và nhóm quyền.
- Queue, retry và idempotency.
- Dữ liệu, taxonomy và metadata schema.
- Baseline, ablation, metric và tài nguyên AI.
- Acceptance Criteria và Definition of Done.

Các điều kiện chưa đạt phải được ghi nhận cùng người phụ trách, ảnh hưởng và phương án xử lý.

Chi tiết được quản lý trong G0_TECHNICAL_DESIGN.md.

## 9. Requirements Traceability

| Project Function | Functional Requirement | Main Flow | Source Requirement        | Acceptance Criteria |
| ---------------- | ---------------------- | --------- | ------------------------- | ------------------- |
| PFR-01           | DOC-FR-01              | DOC-MF-01 | DOC-RQ-CORE-01            | DOC-AC-01           |
| PFR-02           | DOC-FR-02              | DOC-MF-02 | DOC-RQ-CORE-02            | DOC-AC-02           |
| PFR-03           | DOC-FR-03              | DOC-MF-03 | DOC-RQ-CORE-03            | DOC-AC-03           |
| PFR-04           | DOC-FR-04              | DOC-MF-04 | DOC-RQ-CORE-04            | DOC-AC-04           |
| PFR-05           | DOC-FR-05              | DOC-MF-05 | DOC-RQ-CORE-05            | DOC-AC-05           |
| PFR-06           | DOC-FR-06              | DOC-MF-06 | DOC-AI-01-RQ-01 đến RQ-10 | DOC-AC-06           |
| PFR-07           | DOC-FR-07              | DOC-MF-07 | DOC-AI-02-RQ-01 đến RQ-10 | DOC-AC-07           |

Tất cả 5 CORE Requirements và 20 AI Requirements
đều thuộc phạm vi bắt buộc cuối cùng.

Việc phân chia increment chỉ xác định thứ tự triển khai,
không làm thay đổi phạm vi nghiệm thu cuối cùng.

Các yêu cầu chi tiết và tiêu chí nghiệm thu được quản lý
trong FUNCTIONAL_REQUIREMENTS.md, AI_REQUIREMENTS.md
và SECURITY_AND_ACCEPTANCE.md.

## 10. Acceptance and Definition of Done

Dự án được xem là hoàn thành khi:

1. Đầy đủ bảy chức năng bắt buộc được triển khai.
2. Add-on cài đặt và nâng cấp thành công trên môi trường mục tiêu.
3. Các Main Flow và exception flow được kiểm thử.
4. Quyền truy cập được kiểm chứng phía server.
5. Hai chức năng AI có kết quả đánh giá riêng theo yêu cầu.
6. Reviewer có thể kiểm tra và xử lý kết quả AI.
7. Các yêu cầu được truy vết đến mã nguồn, Acceptance Criteria và test case.
8. Mã nguồn, tài liệu và minh chứng được tích hợp vào repository chung.
9. Sản phẩm được review và nghiệm thu theo yêu cầu dự án.

## 11. Document Status

SRS phiên bản 1.0 xác lập đặc tả tổng thể của phân hệ Odoo Documents.

Tại thời điểm soạn thảo, tài liệu chưa đồng nghĩa với việc hệ thống đã được triển khai hoặc G0 đã được thông qua.

Các sơ đồ, Main Flow, thiết kế kỹ thuật và điều kiện G0 phải được hoàn thiện, đối chiếu và review trước khi SRS được xác nhận chính thức.
