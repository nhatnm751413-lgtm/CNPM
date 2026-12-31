# MF03 – ERD Data Dictionary

## 1. Phạm vi

Tài liệu mô tả các thực thể, thuộc tính và quan hệ dữ liệu phục vụ Main Flow MF03 – Quản lý phiên bản tài liệu.

Thiết kế sử dụng lại metadata có sẵn của Odoo, đặc biệt là model `ir.attachment`.

## 2. Danh sách thực thể

| Thực thể               | Ý nghĩa                                       |
| ---------------------- | --------------------------------------------- |
| `erp.document`         | Tài liệu logic trong hệ thống                 |
| `erp.document.version` | Các phiên bản của một tài liệu                |
| `ir.attachment`        | File vật lý được Odoo lưu trữ                 |
| `res.users`            | Người tạo hoặc cập nhật tài liệu và phiên bản |

## 3. Thuộc tính của các thực thể

### 3.1. `erp.document`

| Thuộc tính           | Vai trò                                            |
| -------------------- | -------------------------------------------------- |
| `id`                 | Primary Key                                        |
| `name`               | Tên tài liệu                                       |
| `current_version_id` | Foreign Key đến phiên bản hiện hành                |
| `state`              | Trạng thái tài liệu                                |
| `create_date`        | Thời điểm tạo                                      |
| `create_uid`         | Người tạo, tham chiếu `res.users.id`               |
| `write_date`         | Thời điểm cập nhật gần nhất                        |
| `write_uid`          | Người cập nhật gần nhất, tham chiếu `res.users.id` |

### 3.2. `erp.document.version`

| Thuộc tính      | Vai trò                            |
| --------------- | ---------------------------------- |
| `id`            | Primary Key                        |
| `document_id`   | Foreign Key đến `erp.document.id`  |
| `attachment_id` | Foreign Key đến `ir.attachment.id` |
| `version_no`    | Số thứ tự phiên bản                |
| `state`         | Trạng thái xử lý hoặc phê duyệt    |
| `description`   | Mô tả thay đổi của phiên bản       |
| `create_uid`    | Người tạo phiên bản                |
| `create_date`   | Thời điểm tạo phiên bản            |

### 3.3. `ir.attachment`

| Thuộc tính                 | Vai trò                            |
| -------------------------- | ---------------------------------- |
| `id`                       | Primary Key                        |
| `name`                     | Tên file                           |
| `datas` hoặc `store_fname` | Dữ liệu hoặc vị trí lưu file       |
| `mimetype`                 | Kiểu MIME của file                 |
| `checksum`                 | Mã kiểm tra tính toàn vẹn của file |
| `res_model`                | Model liên kết                     |
| `res_id`                   | ID bản ghi liên kết                |

### 3.4. `res.users`

| Thuộc tính     | Vai trò              |
| -------------- | -------------------- |
| `id`           | Primary Key          |
| `name`         | Tên người dùng       |
| `login`        | Tài khoản đăng nhập  |
| `email`        | Địa chỉ email        |
| `display_name` | Tên hiển thị         |
| `active`       | Trạng thái hoạt động |

## 4. Các mối quan hệ

| Quan hệ                                                       | Kiểu   | Ý nghĩa                                                |
| ------------------------------------------------------------- | ------ | ------------------------------------------------------ |
| `erp.document` – `erp.document.version` qua `document_id`     | 1:N    | Một tài liệu có nhiều phiên bản                        |
| `erp.document.current_version_id` – `erp.document.version.id` | 0..1:1 | Một tài liệu có tối đa một phiên bản hiện hành         |
| `erp.document.version` – `ir.attachment`                      | 1:1    | Mỗi phiên bản gắn với một file vật lý                  |
| `res.users` – `erp.document`                                  | 1:N    | Một người dùng có thể tạo hoặc cập nhật nhiều tài liệu |
| `res.users` – `erp.document.version`                          | 1:N    | Một người dùng có thể tạo nhiều phiên bản              |

## 5. Ràng buộc dữ liệu

- `id` là Primary Key của mỗi thực thể.
- `document_id`, `attachment_id`, `create_uid` và `write_uid` là các Foreign Key.
- Cặp `(document_id, version_no)` phải là duy nhất.
- Khi tạo phiên bản mới, các phiên bản cũ được giữ lại.
- `current_version_id` chỉ tham chiếu phiên bản hợp lệ của chính tài liệu đó.
- Không tạo thực thể `File` riêng; hệ thống sử dụng lại model `ir.attachment` của Odoo.
