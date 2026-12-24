# USE CASE DIAGRAM – ODOO DOCUMENTS

## 1. Mục đích

Sơ đồ Use Case mô tả các nhóm chức năng chính của hệ thống
và mối quan hệ giữa các actor với bảy Main Flow bắt buộc.

Sơ đồ tập trung vào nghiệp vụ tổng thể, không phân rã
các thao tác giao diện nhỏ lẻ.

## 2. Use Case Diagram

```mermaid
flowchart LR
    EU["End-User"]
    RV["Reviewer"]
    AD["Administrator"]
    AI["Local AI Service"]

    subgraph DOC["Odoo Documents System"]
        direction TB

        UC01(["UC-01: Quản lý thư mục"])
        UC02(["UC-02: Tải lên và quản lý nội dung"])
        UC03(["UC-03: Quản lý phiên bản"])
        UC04(["UC-04: Chia sẻ, tìm kiếm và truy cập"])
        UC05(["UC-05: Quản lý vòng đời tài liệu"])
        UC06(["UC-06: AI phân loại và đề xuất thư mục"])
        UC07(["UC-07: AI trích xuất metadata"])
    end

    EU --- UC01
    EU --- UC02
    EU --- UC03
    EU --- UC04
    EU --- UC05
    EU --- UC06
    EU --- UC07

    RV --- UC06
    RV --- UC07

    AD --- UC04
    AD --- UC05

    UC06 --- AI
    UC07 --- AI
```

## 3. Danh mục Use Case

| Use Case | Main Flow | Chức năng                       | Người phụ trách      |
| -------- | --------- | ------------------------------- | -------------------- |
| UC-01    | DOC-MF-01 | Quản lý thư mục                 | Dương Vĩnh Hưng      |
| UC-02    | DOC-MF-02 | Tải lên và quản lý nội dung     | Nhật                 |
| UC-03    | DOC-MF-03 | Quản lý phiên bản               | Trương Anh Tuấn      |
| UC-04    | DOC-MF-04 | Chia sẻ, tìm kiếm và truy cập   | Võ Nguyễn Anh Chương |
| UC-05    | DOC-MF-05 | Quản lý vòng đời tài liệu       | Võ Nguyễn Anh Chương |
| UC-06    | DOC-MF-06 | AI phân loại và đề xuất thư mục | Nguyễn Trọng Sơn     |
| UC-07    | DOC-MF-07 | AI trích xuất metadata          | Nguyễn Trọng Sơn     |

## 4. Quy tắc tương tác

- End-User thực hiện các Use Case trong phạm vi quyền được cấp.
- Reviewer kiểm duyệt kết quả của UC-06 và UC-07.
- Administrator quản lý cấu hình và chính sách có liên quan.
- Local AI Service chỉ tham gia các chức năng xử lý AI.
- Quan hệ giữa actor và Use Case không đồng nghĩa với việc
  actor được cấp toàn bộ quyền thực hiện chức năng.
- Quyền cụ thể được xác định trong thiết kế G0 và ma trận phân quyền.

## 5. Phạm vi triển khai

| Increment   | Use Case                   |
| ----------- | -------------------------- |
| Increment 1 | UC-01, UC-02, UC-04, UC-06 |
| Increment 2 | UC-03, UC-05, UC-07        |

Nền tảng phiên bản của UC-03 phải được triển khai ngay
trong Increment 1 để phục vụ upload và AI input snapshot.

Cả bảy Use Case đều thuộc phạm vi bắt buộc cuối cùng.

## 6. Tài liệu liên quan

- [SRS](../SRS.md)
- [Main Flows](../MAIN_FLOWS.md)
- [Function Catalog](../FUNCTION_CATALOG.md)
- [Activity Diagrams](ACTIVITY_DIAGRAMS.md)
- [Security and Acceptance](../SECURITY_AND_ACCEPTANCE.md)
