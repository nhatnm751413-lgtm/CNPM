# ACTIVITY DIAGRAMS – ODOO DOCUMENTS

## 1. Mục đích

Tài liệu mô tả luồng hoạt động của bảy Main Flow bắt buộc
trong phân hệ Odoo Documents.

Các sơ đồ tập trung vào:

- Trình tự xử lý nghiệp vụ.
- Điều kiện kiểm tra và quyết định.
- Luồng xử lý thành công.
- Luồng ngoại lệ quan trọng.
- Kết quả cuối cùng của mỗi chức năng.

Các chi tiết kỹ thuật được xác định trong G0_TECHNICAL_DESIGN.md.

## 2. DOC-MF-01 – Quản lý cây thư mục và di chuyển tài liệu

- Người phụ trách: Dương Vĩnh Hưng.
- Actor: End-User có quyền tương ứng.
- Requirement: DOC-FR-01.
- Acceptance Criteria: DOC-AC-01.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Truy cập cây thư mục"]
    B --> C["Chọn tạo, đổi tên hoặc di chuyển"]
    C --> D["Nhập thông tin hoặc chọn vị trí đích"]
    D --> E{"Quyền và cấu trúc hợp lệ?"}
    E -->|Có| F["Lưu thay đổi"]
    F --> G["Cập nhật cây thư mục"]
    G --> H([Kết thúc])
    E -->|Không| I["Từ chối và thông báo lỗi"]
    I --> H
```

Kết quả: Cây thư mục được cập nhật hợp lệ, không tạo
cấu trúc vòng lặp và không vi phạm quyền truy cập.

## 3. DOC-MF-02 – Tải lên và quản lý nội dung tài liệu

- Người phụ trách: Nhật.
- Actor: End-User có quyền tải lên.
- Requirement: DOC-FR-02.
- Acceptance Criteria: DOC-AC-02.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Chọn thư mục và tệp tải lên"]
    B --> C{"Quyền và tệp hợp lệ?"}
    C -->|Không| D["Từ chối tải lên"]
    D --> Z([Kết thúc])
    C -->|Có| E["Lưu attachment và phiên bản đầu tiên"]
    E --> F{"Lưu thành công?"}
    F -->|Không| G["Hoàn tác và thông báo lỗi"]
    G --> Z
    F -->|Có| H["Xử lý nội dung bằng parser"]
    H --> I{"Parse thành công?"}
    I -->|Có| J["Lưu Markdown preview"]
    I -->|Không| K["Giữ tệp gốc và ghi nhận lỗi parse"]
    J --> L["Cập nhật trạng thái xử lý"]
    K --> L
    L --> Z
```

Kết quả: Tệp gốc và phiên bản ban đầu được lưu hợp lệ.
Lỗi parse không làm mất nội dung gốc đã tải lên.

## 4. DOC-MF-03 – Quản lý phiên bản tài liệu

- Người phụ trách: Trương Anh Tuấn.
- Actor: End-User có quyền tương ứng.
- Requirement: DOC-FR-03.
- Acceptance Criteria: DOC-AC-03.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Mở tài liệu và lịch sử phiên bản"]
    B --> C{"Chọn thao tác"}
    C -->|Xem hoặc so sánh| D["Chọn phiên bản cần xem hoặc so sánh"]
    D --> E{"Có quyền truy cập phiên bản?"}
    E -->|Có| E1["Hiển thị nội dung hoặc kết quả so sánh"]
    E -->|Không| E2["Từ chối truy cập"]
    E1 --> Z
    E2 --> Z
    C -->|Tạo phiên bản mới| F["Tải nội dung và nhập lý do thay đổi"]
    F --> G{"Quyền và dữ liệu hợp lệ?"}
    G -->|Không| H["Từ chối cập nhật"]
    H --> Z
    G -->|Có| I["Tạo attachment và phiên bản mới"]
    I --> J["Xử lý nội dung bằng parser"]
    J --> K{"Parse thành công?"}
    K -->|Không| L["Ghi nhận lỗi và giữ phiên bản hiện hành"]
    L --> Z
    K -->|Có| M{"Đủ điều kiện kích hoạt phiên bản?"}
    M -->|Không| N["Giữ phiên bản trong lịch sử"]
    N --> Z
    M -->|Có| O["Cập nhật nguyên tử phiên bản hiện hành"]
    O --> P["Bảo toàn lịch sử và input snapshot"]
    P --> Z
```

Kết quả:

- Người dùng có thể xem, lựa chọn và so sánh phiên bản
  trong phạm vi quyền được cấp.
- Mỗi lần cập nhật tạo một phiên bản riêng biệt.
- Phiên bản mới chỉ được kích hoạt sau khi parse thành công
  và đáp ứng điều kiện kiểm tra đồng thời.
- Nếu parse thất bại, phiên bản hiện hành không thay đổi.
- Job xử lý phiên bản cũ không được ghi đè phiên bản mới.
- Việc khôi phục nội dung lịch sử tạo một phiên bản mới.
- Kết quả AI trước đó vẫn gắn với phiên bản và input
  snapshot tương ứng.

## 5. DOC-MF-04 – Chia sẻ, tìm kiếm và truy cập theo quyền

- Người phụ trách: Võ Nguyễn Anh Chương.
- Actor: End-User có quyền tương ứng.
- Requirement: DOC-FR-04.
- Acceptance Criteria: DOC-AC-04.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Truy cập Documents"]
    B --> C["Tìm kiếm và lọc tài liệu theo quyền"]
    C --> D["Chọn tài liệu và thao tác"]
    D --> E{"Có quyền thực hiện thao tác?"}
    E -->|Không| F["Từ chối truy cập"]
    F --> Z([Kết thúc])
    E -->|Có| G{"Loại thao tác"}
    G -->|Xem| H["Hiển thị bản xem trước"]
    G -->|Tải xuống| I["Trả file gốc được phép tải"]
    G -->|Xuất dữ liệu| J["Xuất dữ liệu trong phạm vi quyền"]
    G -->|Chia sẻ| K["Chọn người dùng và quyền chia sẻ"]
    K --> L{"Quyền chia sẻ hợp lệ?"}
    L -->|Có| M["Lưu quyền và ghi audit log"]
    L -->|Không| F
    H --> Z
    I --> Z
    J --> Z
    M --> Z
```

Kết quả:

- Người dùng chỉ được tìm kiếm và xem tài liệu trong
  phạm vi được cấp quyền.
- Quyền xem trước và quyền tải xuống được kiểm tra riêng.
- Dữ liệu xuất không chứa tài liệu ngoài phạm vi quyền.
- Truy cập trực tiếp bằng URL vẫn phải kiểm tra quyền
  tại máy chủ.
- Chia sẻ không được mở rộng quyền trái phép.
- Quyền đã thu hồi hoặc hết hạn không còn hiệu lực.

## 6. DOC-MF-05 – Lưu trữ, thu hồi quyền và xóa tài liệu

- Người phụ trách: Võ Nguyễn Anh Chương.
- Actor: End-User hoặc Administrator có thẩm quyền.
- Requirement: DOC-FR-05.
- Acceptance Criteria: DOC-AC-05.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["Chọn tài liệu"]
    B --> C["Chọn thao tác vòng đời"]
    C --> D{"Quyền và điều kiện nghiệp vụ hợp lệ?"}
    D -->|Không| E["Từ chối thao tác"]
    E --> Z([Kết thúc])
    D -->|Có| F{"Loại thao tác"}
    F -->|Lưu trữ| G["Cập nhật trạng thái lưu trữ"]
    F -->|Thu hồi quyền| H["Thu hồi quyền chia sẻ"]
    F -->|Xóa| I{"Đáp ứng chính sách retention?"}
    I -->|Không| E
    I -->|Có| J["Xóa theo chính sách được duyệt"]
    G --> K["Xử lý quyền, chỉ mục và AI job liên quan"]
    H --> K
    J --> K
    K --> L["Ghi nhận lịch sử thao tác"]
    L --> Z
```

Kết quả: Trạng thái tài liệu và quyền truy cập được cập nhật
nhất quán theo chính sách vòng đời.

Các AI job liên quan không được khôi phục dữ liệu hoặc quyền
đã bị vô hiệu hóa trái với chính sách.

## 7. DOC-MF-06 – AI phân loại tài liệu và đề xuất thư mục

- Người phụ trách: Nguyễn Trọng Sơn.
- Actor: End-User, Reviewer, Local AI Service.
- Requirement: DOC-FR-06.
- AI Task: DOC-AI-01.
- Acceptance Criteria: DOC-AC-06.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["End-User yêu cầu phân loại"]
    B --> C{"Quyền và input snapshot hợp lệ?"}
    C -->|Không| D["Từ chối yêu cầu"]
    D --> Z([Kết thúc])
    C -->|Có| E["Documents tạo AI job"]
    E --> F["Local AI Service phân loại và đề xuất thư mục"]
    F --> G{"Kết quả xử lý?"}
    G -->|Lỗi| H["Ghi nhận lỗi và xử lý retry theo chính sách"]
    G -->|Abstained| I["Ghi nhận không đủ căn cứ"]
    H --> Z
    I --> Z
    G -->|Có đề xuất| J["Documents lưu kết quả AI"]
    J --> K["Reviewer kiểm tra kết quả"]
    K --> L{"Quyết định của Reviewer"}
    L -->|Từ chối| M["Lưu quyết định từ chối"]
    M --> Z
    L -->|Chỉnh sửa| N["Reviewer chỉnh sửa và xác nhận"]
    L -->|Chấp nhận| O{"Quyền, phiên bản và thư mục còn hợp lệ?"}
    N --> O
    O -->|Không| P["Ngăn áp dụng kết quả"]
    O -->|Có| Q["Áp dụng kết quả đã duyệt"]
    P --> Z
    Q --> R["Lưu lịch sử và thông tin truy vết"]
    R --> Z
```

Kết quả: Nhãn và thư mục đề xuất được xử lý theo quyết định
của Reviewer và quyền nghiệp vụ hiện hành.

AI không tự động di chuyển tài liệu hoặc thay đổi ACL.

## 8. DOC-MF-07 – AI trích xuất metadata theo schema

- Người phụ trách: Nguyễn Trọng Sơn.
- Actor: End-User, Reviewer, Local AI Service.
- Requirement: DOC-FR-07.
- AI Task: DOC-AI-02.
- Acceptance Criteria: DOC-AC-07.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B["End-User yêu cầu trích xuất metadata"]
    B --> C{"Quyền, input snapshot và schema hợp lệ?"}
    C -->|Không| D["Từ chối yêu cầu"]
    D --> Z([Kết thúc])
    C -->|Có| E["Documents tạo AI job"]
    E --> F["Local AI Service trích xuất metadata"]
    F --> G{"Xử lý thành công?"}
    G -->|Không| H["Ghi nhận lỗi và xử lý retry theo chính sách"]
    H --> Z
    G -->|Có| I["Lưu giá trị, bằng chứng và độ tin cậy"]
    I --> J["Reviewer kiểm tra kết quả"]
    J --> K{"Quyết định của Reviewer"}
    K -->|Từ chối| L["Lưu quyết định từ chối"]
    L --> Z
    K -->|Chỉnh sửa| M["Reviewer chỉnh sửa và xác nhận"]
    K -->|Chấp nhận| N{"Quyền, phiên bản và metadata hợp lệ?"}
    M --> N
    N -->|Không| O["Ngăn áp dụng kết quả"]
    N -->|Có| P["Cập nhật metadata đã được duyệt"]
    O --> Z
    P --> Q["Lưu lịch sử và thông tin truy vết"]
    Q --> Z
```

Kết quả: Metadata được cập nhật sau khi kiểm duyệt và kiểm tra
tính hợp lệ.

Các trường không tìm thấy hoặc không đủ độ tin cậy phải được
thể hiện rõ trong kết quả, không tự tạo giá trị thay thế.

AI không tự động ghi đè metadata đã được xác nhận.

## 9. Ma trận truy vết

| Activity Diagram | Use Case | Main Flow | Acceptance Criteria |
| ---------------- | -------- | --------- | ------------------- |
| AD-01            | UC-01    | DOC-MF-01 | DOC-AC-01           |
| AD-02            | UC-02    | DOC-MF-02 | DOC-AC-02           |
| AD-03            | UC-03    | DOC-MF-03 | DOC-AC-03           |
| AD-04            | UC-04    | DOC-MF-04 | DOC-AC-04           |
| AD-05            | UC-05    | DOC-MF-05 | DOC-AC-05           |
| AD-06            | UC-06    | DOC-MF-06 | DOC-AC-06           |
| AD-07            | UC-07    | DOC-MF-07 | DOC-AC-07           |

## 10. Quy tắc chung

- Kiểm tra quyền truy cập ở phía server.
- Không làm mất tính nhất quán dữ liệu khi xử lý thất bại.
- Bảo toàn tệp gốc và lịch sử phiên bản theo chính sách.
- Kết quả AI phải được kiểm duyệt trước khi áp dụng.
- Kiểm tra lại quyền và phiên bản trước khi áp dụng kết quả AI.
- Ghi nhận các thao tác cần truy vết.
- Không bỏ qua các yêu cầu và tiêu chí nghiệm thu gốc.

## 11. Tài liệu liên quan

- [SRS](../SRS.md)
- [Main Flows](../MAIN_FLOWS.md)
- [AI Context](AI_CONTEXT.md)
- [Use Case Diagram](USE_CASE.md)
- [Functional Requirements](../FUNCTIONAL_REQUIREMENTS.md)
- [AI Requirements](../AI_REQUIREMENTS.md)
- [Security and Acceptance](../SECURITY_AND_ACCEPTANCE.md)
- [G0 Technical Design](../G0_TECHNICAL_DESIGN.md)
