# MAIN FLOWS – ODOO DOCUMENTS

## 1. Thông tin tài liệu

| Thuộc tính    | Nội dung               |
| ------------- | ---------------------- |
| Dự án         | Odoo Documents         |
| Add-on        | erp_documents_student  |
| Task Jira     | KAN-32                 |
| Phiên bản     | 1.0                    |
| Ngày cập nhật | 24/12/2026             |
| Trạng thái    | Draft – Pending Review |

## 2. Mục đích

Tài liệu đặc tả bảy Main Flow bắt buộc của phân hệ Odoo Documents, làm cơ sở xây dựng Use Case Diagram, Activity Diagram, thiết kế kỹ thuật, mã nguồn và kiểm thử nghiệm thu.

Mỗi Main Flow bao gồm:

- Actor: Đối tượng tham gia.
- Trigger: Sự kiện bắt đầu.
- Precondition: Điều kiện tiên quyết.
- Main Flow: Luồng xử lý chính.
- Alternative Flow: Luồng thay thế hợp lệ.
- Exception Flow: Luồng xử lý ngoại lệ.
- Postcondition: Điều kiện sau khi thực hiện.
- Traceability: Truy vết yêu cầu.

## 3. Danh mục Main Flow

| Mã        | Tên Main Flow                             | Người phụ trách      | Increment |
| --------- | ----------------------------------------- | -------------------- | --------- |
| DOC-MF-01 | Quản lý cây thư mục và di chuyển tài liệu | Dương Vĩnh Hưng      | 1         |
| DOC-MF-02 | Tải lên và quản lý nội dung tài liệu      | Nhật                 | 1         |
| DOC-MF-03 | Quản lý phiên bản tài liệu                | Trương Anh Tuấn      | 2         |
| DOC-MF-04 | Chia sẻ, tìm kiếm và truy cập theo quyền  | Võ Nguyễn Anh Chương | 1         |
| DOC-MF-05 | Lưu trữ, thu hồi quyền và xóa tài liệu    | Võ Nguyễn Anh Chương | 2         |
| DOC-MF-06 | AI phân loại tài liệu và đề xuất thư mục  | Nguyễn Trọng Sơn     | 1         |
| DOC-MF-07 | AI trích xuất metadata theo schema        | Nguyễn Trọng Sơn     | 2         |

Cả bảy Main Flow đều thuộc phạm vi bắt buộc cuối cùng của dự án.

## 4. DOC-MF-01 – Quản lý cây thư mục và di chuyển tài liệu

### 4.1. Thông tin chung

- Requirement: DOC-FR-01.
- Actor: End-User có quyền quản lý thư mục.
- Người phụ trách: Dương Vĩnh Hưng.
- Trigger: Người dùng cần tạo hoặc tổ chức lại thư mục, tài liệu.

### 4.2. Precondition

- Người dùng đã đăng nhập.
- Người dùng có quyền thực hiện thao tác.
- Thư mục nguồn và thư mục đích tồn tại đối với thao tác di chuyển.

### 4.3. Main Flow

1. Người dùng truy cập phân hệ Documents.
2. Hệ thống hiển thị cây thư mục theo quyền truy cập.
3. Người dùng chọn tạo thư mục mới.
4. Người dùng nhập tên và chọn thư mục cha.
5. Hệ thống kiểm tra dữ liệu, quyền và cấu trúc thư mục.
6. Hệ thống lưu thư mục.
7. Hệ thống cập nhật cây thư mục và thông báo thành công.

### 4.4. Alternative Flow

- Người dùng đổi tên thư mục hiện có.
- Người dùng di chuyển thư mục sang vị trí hợp lệ.
- Người dùng di chuyển tài liệu sang thư mục đích được phép truy cập.

Hệ thống kiểm tra quyền tại nguồn, đích và tính hợp lệ của cấu trúc trước khi lưu thay đổi.

### 4.5. Exception Flow

- Người dùng không có quyền thực hiện thao tác.
- Thư mục đích không tồn tại hoặc không hợp lệ.
- Thao tác tạo cấu trúc vòng lặp.
- Dữ liệu không đáp ứng ràng buộc nghiệp vụ.

Hệ thống từ chối thao tác và giữ nguyên dữ liệu trước đó.

### 4.6. Postcondition

- Cây thư mục được cập nhật hợp lệ.
- Tài liệu được tổ chức đúng vị trí.
- Quyền truy cập sau khi di chuyển được kiểm tra theo chính sách.

### 4.7. Traceability

PFR-01 → DOC-FR-01 → DOC-MF-01 → DOC-AC-01.

## 5. DOC-MF-02 – Tải lên và quản lý nội dung tài liệu

### 5.1. Thông tin chung

- Requirement: DOC-FR-02.
- Actor: End-User có quyền tải lên.
- Người phụ trách: Nhật.
- Trigger: Người dùng cần đưa tài liệu vào hệ thống.

### 5.2. Precondition

- Người dùng đã đăng nhập.
- Thư mục đích tồn tại.
- Người dùng có quyền tải tài liệu vào thư mục đích.

### 5.3. Main Flow

1. Người dùng chọn thư mục đích.
2. Người dùng chọn tệp cần tải lên.
3. Hệ thống kiểm tra quyền, định dạng và kích thước tệp.
4. Hệ thống lưu tệp gốc thông qua ir.attachment.
5. Hệ thống tạo bản ghi tài liệu và phiên bản ban đầu.
6. Hệ thống thực hiện hoặc đưa yêu cầu parse vào hàng đợi theo thiết kế G0.
7. Hệ thống lưu kết quả Markdown preview và trạng thái xử lý.
8. Người dùng xem tài liệu và kết quả xử lý theo quyền.

### 5.4. Alternative Flow

- Người dùng tải tài liệu nhưng chưa yêu cầu xử lý AI.
- Quá trình parse chưa hoàn thành và được xử lý bất đồng bộ.
- Tệp gốc đã được lưu nhưng không thể tạo bản xem trước.

Trạng thái tải lên và trạng thái parse phải được quản lý riêng biệt.

### 5.5. Exception Flow

- Người dùng không có quyền tải lên.
- Tệp không hợp lệ hoặc vượt giới hạn.
- Quá trình lưu attachment thất bại.
- Parser gặp lỗi hoặc không hỗ trợ nội dung.

Nếu lỗi xảy ra ở bước lưu dữ liệu, hệ thống phải tránh tạo bản ghi không nhất quán. Nếu chỉ lỗi parse, hệ thống giữ nguyên tệp gốc và ghi nhận trạng thái lỗi.

### 5.6. Postcondition

- Tài liệu và phiên bản ban đầu được lưu hợp lệ.
- Tệp gốc không bị thay đổi bởi quá trình parse.
- Trạng thái xử lý có thể được truy vết.

### 5.7. Traceability

PFR-02 → DOC-FR-02 → DOC-MF-02 → DOC-AC-02.

## 6. DOC-MF-03 – Quản lý phiên bản tài liệu

### 6.1. Thông tin chung

- Requirement: DOC-FR-03.
- Actor: End-User có quyền cập nhật hoặc xem phiên bản.
- Người phụ trách: Trương Anh Tuấn.
- Trigger: Người dùng cần cập nhật nội dung hoặc kiểm tra lịch sử tài liệu.

### 6.2. Precondition

- Tài liệu tồn tại.
- Người dùng có quyền tương ứng.
- Tài liệu ở trạng thái cho phép cập nhật.

### 6.3. Main Flow

1. End-User mở tài liệu hiện có.
2. Hệ thống kiểm tra quyền truy cập và hiển thị phiên bản hiện hành.
3. End-User chọn tạo phiên bản mới.
4. End-User tải lên nội dung mới và nhập lý do thay đổi.
5. Hệ thống kiểm tra quyền, dữ liệu và trạng thái tài liệu.
6. Hệ thống tạo attachment riêng và bản ghi phiên bản mới.
7. Hệ thống thực hiện xử lý nội dung bằng parser.
8. Hệ thống kiểm tra kết quả parse và điều kiện kích hoạt.
9. Hệ thống cập nhật phiên bản hiện hành trong giao dịch nguyên tử.
10. Hệ thống bảo toàn lịch sử phiên bản và ghi nhận thông tin truy vết.

### 6.4. Alternative Flow

- End-User xem hoặc tải xuống phiên bản lịch sử theo quyền.
- End-User lựa chọn hai phiên bản để so sánh.
- End-User khôi phục nội dung lịch sử bằng cách tạo phiên bản mới.
- Phiên bản đã parse thành công nhưng chưa đủ điều kiện
  kích hoạt được giữ lại trong lịch sử.

### 6.5. Exception Flow

- Người dùng không có quyền tạo phiên bản.
- Tệp tải lên không hợp lệ.
- Tài liệu không còn ở trạng thái cho phép cập nhật.
- Xảy ra xung đột khi tạo hoặc kích hoạt phiên bản.
- Parser xử lý thất bại.
- Job cũ trả kết quả sau khi phiên bản mới hơn đã được kích hoạt.

Trong mọi trường hợp thất bại, phiên bản hiện hành
không được thay đổi trái với điều kiện nghiệp vụ.

### 6.6.Postconditions

- Phiên bản mới được lưu riêng biệt.
- Phiên bản hiện hành chỉ thay đổi khi đáp ứng điều kiện kích hoạt.
- Các phiên bản lịch sử không bị ghi đè.
- Kết quả AI vẫn liên kết với phiên bản và input snapshot tương ứng.
- Thông tin thay đổi được ghi nhận để truy vết.

### 6.7. Traceability

PFR-03 → DOC-FR-03 → DOC-MF-03 → DOC-AC-03.

### 6.8. Phụ thuộc triển khai

Nền tảng phiên bản tối thiểu phải được triển khai ngay trong Increment 1 để phục vụ upload, input snapshot và DOC-AI-01.

Chức năng quản lý lịch sử phiên bản hoàn chỉnh được tiếp tục triển khai trong Increment 2.

## 7. DOC-MF-04 – Chia sẻ, tìm kiếm và truy cập theo quyền

### 7.1. Thông tin chung

- Requirement: DOC-FR-04.
- Actor: End-User, Administrator trong phạm vi quyền tương ứng.
- Người phụ trách: Võ Nguyễn Anh Chương.
- Trigger: Người dùng cần tìm kiếm, truy cập hoặc chia sẻ tài liệu.

### 7.2. Precondition

- Người dùng đã đăng nhập.
- Tài liệu tồn tại.
- Người dùng có quyền thực hiện thao tác tương ứng.

### 7.3. Main Flow

1. End-User truy cập phân hệ Documents.
2. End-User nhập điều kiện tìm kiếm hoặc chọn thư mục.
3. Hệ thống lọc tài liệu theo quyền truy cập hiện hành.
4. Hệ thống trả về danh sách tài liệu được phép truy cập.
5. End-User chọn tài liệu và thao tác cần thực hiện.
6. Hệ thống kiểm tra quyền tương ứng với thao tác.
7. Hệ thống thực hiện thao tác hợp lệ.
8. Hệ thống ghi nhận các sự kiện cần truy vết.

### 7.4. Alternative Flow

- Xem trước nội dung tài liệu.
- Tải xuống tệp gốc khi có quyền download.
- Xuất dữ liệu trong phạm vi được cấp quyền.
- Chia sẻ tài liệu cho người dùng khác khi có quyền cấp chia sẻ.

### 7.5. Exception Flow

- Người dùng không có quyền truy cập tài liệu.
- Người dùng có quyền xem nhưng không có quyền tải xuống.
- Người dùng truy cập trực tiếp bằng URL không hợp lệ.
- Quyền truy cập đã bị thu hồi hoặc hết hạn.
- Người dùng yêu cầu chia sẻ vượt quá thẩm quyền.
- Yêu cầu xuất dữ liệu chứa tài liệu ngoài phạm vi được phép.

### 7.6. Postconditions

- Không tiết lộ tài liệu ngoài phạm vi quyền truy cập.
- Quyền xem trước và tải xuống được kiểm tra riêng.
- Dữ liệu xuất tuân thủ giới hạn phân quyền.
- Quyền chia sẻ chỉ được cập nhật khi thao tác hợp lệ.
- Các sự kiện bảo mật cần thiết được ghi nhận.

### 7.7. Traceability

PFR-04 → DOC-FR-04 → DOC-MF-04 → DOC-AC-04.

## 8. DOC-MF-05 – Lưu trữ, thu hồi quyền và xóa tài liệu

### 8.1. Thông tin chung

- Requirement: DOC-FR-05.
- Actor: End-User có quyền quản lý vòng đời hoặc Administrator có thẩm quyền.
- Người phụ trách: Võ Nguyễn Anh Chương.
- Trigger: Tài liệu không còn được sử dụng hoặc cần thay đổi quyền truy cập.

### 8.2. Precondition

- Tài liệu tồn tại.
- Người dùng có quyền thực hiện thao tác.
- Chính sách vòng đời và retention đã được xác định.

### 8.3. Main Flow

1. Người dùng chọn tài liệu cần lưu trữ.
2. Hệ thống hiển thị thao tác vòng đời được phép.
3. Người dùng xác nhận lưu trữ.
4. Hệ thống kiểm tra quyền và trạng thái tài liệu.
5. Hệ thống cập nhật trạng thái lưu trữ.
6. Hệ thống áp dụng chính sách đối với quyền, chỉ mục và kết quả AI liên quan.
7. Hệ thống ghi nhận lịch sử thao tác.

### 8.4. Alternative Flow

- Người dùng thu hồi quyền chia sẻ đã cấp.
- Người dùng khôi phục tài liệu nếu chính sách cho phép.
- Người dùng yêu cầu xóa tài liệu theo chính sách retention.

Mỗi thao tác phải kiểm tra quyền và điều kiện nghiệp vụ riêng.

### 8.5. Exception Flow

- Người dùng không có quyền thực hiện thao tác.
- Tài liệu chưa đáp ứng điều kiện xóa.
- Tài liệu còn ràng buộc nghiệp vụ.
- Có AI job đang xử lý dữ liệu đã bị thu hồi hoặc vô hiệu hóa.

Hệ thống từ chối thao tác không hợp lệ và ngăn retry job làm sống lại dữ liệu đã bị vô hiệu hóa.

### 8.6. Postcondition

- Trạng thái tài liệu và quyền truy cập được cập nhật nhất quán.
- Dữ liệu liên quan được xử lý theo chính sách vòng đời.
- Lịch sử thao tác có thể được truy vết.

### 8.7. Traceability

PFR-05 → DOC-FR-05 → DOC-MF-05 → DOC-AC-05.

## 9. DOC-MF-06 – AI phân loại tài liệu và đề xuất thư mục

### 9.1. Thông tin chung

- Requirement: DOC-FR-06.
- AI Task: DOC-AI-01.
- Actor: End-User, Reviewer, Local AI Service.
- Người phụ trách: Nguyễn Trọng Sơn.
- Trigger: Người dùng yêu cầu AI phân loại tài liệu.

### 9.2. Precondition

- Tài liệu và phiên bản đầu vào tồn tại.
- Người dùng có quyền yêu cầu xử lý AI.
- Dữ liệu đầu vào đáp ứng điều kiện xử lý.
- Taxonomy và mô hình AI đáp ứng điều kiện triển khai tương ứng.

### 9.3. Main Flow

1. End-User chọn tài liệu và yêu cầu phân loại.
2. Hệ thống kiểm tra quyền, phiên bản và input snapshot.
3. Hệ thống tạo AI job.
4. Local AI Service thực hiện phân loại và đề xuất thư mục.
5. Hệ thống lưu kết quả, độ tin cậy và thông tin truy vết.
6. Reviewer kiểm tra đề xuất.
7. Reviewer chấp nhận kết quả.
8. Hệ thống kiểm tra lại quyền, phiên bản và thư mục đích trước khi áp dụng.
9. Hệ thống lưu kết quả cuối cùng và lịch sử xử lý.

### 9.4. Alternative Flow

- Reviewer chỉnh sửa nhãn hoặc thư mục đề xuất.
- Reviewer từ chối kết quả.
- AI trả về trạng thái abstained khi không đủ căn cứ.
- Kết quả được giữ ở trạng thái chờ xử lý.

### 9.5. Exception Flow

- Dữ liệu đầu vào không hợp lệ.
- AI Service không khả dụng hoặc xử lý thất bại.
- Phiên bản tài liệu thay đổi trước khi áp dụng kết quả.
- Người dùng hoặc Reviewer không còn quyền tương ứng.
- Thư mục đề xuất không hợp lệ.

Hệ thống ghi nhận lỗi, ngăn áp dụng kết quả không hợp lệ và thực hiện retry theo chính sách được duyệt.

### 9.6. Postcondition

- Kết quả AI và quyết định của Reviewer được lưu.
- Kết quả gắn với đúng phiên bản và input snapshot.
- Không có thao tác di chuyển tài liệu tự động do AI quyết định.
- ACL không bị thay đổi bởi AI.

### 9.7. Traceability

PFR-06 → DOC-FR-06 → DOC-MF-06 → DOC-AC-06 → DOC-AI-01.

## 10. DOC-MF-07 – AI trích xuất metadata theo schema

### 10.1. Thông tin chung

- Requirement: DOC-FR-07.
- AI Task: DOC-AI-02.
- Actor: End-User, Reviewer, Local AI Service.
- Người phụ trách: Nguyễn Trọng Sơn.
- Trigger: Người dùng yêu cầu trích xuất metadata từ tài liệu.

### 10.2. Precondition

- Tài liệu và phiên bản đầu vào tồn tại.
- Người dùng có quyền yêu cầu xử lý AI.
- Schema và dữ liệu đầu vào đáp ứng điều kiện xử lý.
- Mô hình AI đáp ứng điều kiện triển khai tương ứng.

### 10.3. Main Flow

1. End-User chọn tài liệu và yêu cầu trích xuất metadata.
2. Hệ thống kiểm tra quyền, phiên bản, input snapshot và schema.
3. Hệ thống tạo AI job.
4. Local AI Service trích xuất các trường metadata.
5. Hệ thống lưu giá trị, bằng chứng, độ tin cậy và thông tin truy vết.
6. Reviewer kiểm tra các trường được trích xuất.
7. Reviewer xác nhận kết quả.
8. Hệ thống kiểm tra lại quyền, phiên bản và tính hợp lệ của metadata.
9. Hệ thống cập nhật metadata được duyệt và lưu lịch sử xử lý.

### 10.4. Alternative Flow

- Reviewer chỉnh sửa giá trị metadata.
- Reviewer từ chối kết quả.
- AI không tìm thấy giá trị của một hoặc nhiều trường.
- Hệ thống xử lý schema hoặc loại tài liệu chưa từng xuất hiện theo protocol đã được duyệt.

### 10.5. Exception Flow

- Schema không hợp lệ hoặc không được hỗ trợ.
- Dữ liệu đầu vào không đáp ứng điều kiện xử lý.
- AI Service gặp lỗi.
- Giá trị trích xuất không đáp ứng ràng buộc nghiệp vụ.
- Quyền truy cập hoặc phiên bản thay đổi trước khi áp dụng.

Hệ thống không ghi đè dữ liệu nghiệp vụ bằng kết quả chưa được xác nhận hoặc không hợp lệ.

### 10.6. Postcondition

- Metadata được duyệt được cập nhật hợp lệ.
- Kết quả AI và quyết định của Reviewer được lưu.
- Giá trị, bằng chứng và thông tin phiên bản có thể được truy vết.
- Nội dung gốc và ACL không bị AI tự động thay đổi.

### 10.7. Traceability

PFR-07 → DOC-FR-07 → DOC-MF-07 → DOC-AC-07 → DOC-AI-02.

## 11. Quy tắc nghiệp vụ chung

- Mọi thao tác phải được kiểm tra quyền ở phía server.
- Không sử dụng việc ẩn nút giao diện thay thế ACL và Record Rule.
- Không ghi đè lịch sử phiên bản.
- Không cho phép AI trực tiếp thay đổi dữ liệu nghiệp vụ.
- Kết quả AI phải được kiểm tra trước khi áp dụng.
- Các thao tác thất bại không được làm dữ liệu mất tính nhất quán.
- Các AI job phải tuân thủ chính sách retry, idempotency và vòng đời tài liệu.
- Các yêu cầu chi tiết và tiêu chí nghiệm thu trong bộ yêu cầu gốc vẫn phải được đáp ứng đầy đủ.

## 12. Ma trận truy vết

| PFR    | Requirement | Main Flow | Acceptance Criteria |
| ------ | ----------- | --------- | ------------------- |
| PFR-01 | DOC-FR-01   | DOC-MF-01 | DOC-AC-01           |
| PFR-02 | DOC-FR-02   | DOC-MF-02 | DOC-AC-02           |
| PFR-03 | DOC-FR-03   | DOC-MF-03 | DOC-AC-03           |
| PFR-04 | DOC-FR-04   | DOC-MF-04 | DOC-AC-04           |
| PFR-05 | DOC-FR-05   | DOC-MF-05 | DOC-AC-05           |
| PFR-06 | DOC-FR-06   | DOC-MF-06 | DOC-AC-06           |
| PFR-07 | DOC-FR-07   | DOC-MF-07 | DOC-AC-07           |

## 13. Trách nhiệm thành viên

Mỗi thành viên có trách nhiệm:

1. Nắm rõ Main Flow được phân công.
2. Đối chiếu Main Flow với yêu cầu chức năng và tiêu chí nghiệm thu.
3. Hiểu các luồng thay thế và ngoại lệ.
4. Xác định các phụ thuộc kỹ thuật trước khi lập trình.
5. Xây dựng mã nguồn và kiểm thử theo yêu cầu được duyệt.
6. Giải thích được chức năng mình phụ trách khi review hoặc vấn đáp.

## 14. Tài liệu liên quan

- [SRS.md](SRS.md)
- [PROJECT_SCOPE.md](PROJECT_SCOPE.md)
- [FUNCTION_CATALOG.md](FUNCTION_CATALOG.md)
- [FUNCTIONAL_REQUIREMENTS.md](FUNCTIONAL_REQUIREMENTS.md)
- [AI_REQUIREMENTS.md](AI_REQUIREMENTS.md)
- [SECURITY_AND_ACCEPTANCE.md](SECURITY_AND_ACCEPTANCE.md)
- [G0_TECHNICAL_DESIGN.md](G0_TECHNICAL_DESIGN.md)
- [USE_CASE.md](diagrams/USE_CASE.md)
- [ACTIVITY_DIAGRAMS.md](diagrams/ACTIVITY_DIAGRAMS.md)
