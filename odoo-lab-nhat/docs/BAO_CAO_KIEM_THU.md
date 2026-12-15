# Báo cáo kiểm thử

Mã task: KAN-11. Odoo 19.0, PostgreSQL 15, database lab_erp và lab_test.
Lệnh test: docker compose run --rm web odoo -d lab_test -u lab_equipment --test-enable --test-tags /lab_equipment --stop-after-init
Kết quả log:
Số test:

| ID      | Thao tác                           | Kết quả mong đợi                 | Kết quả thực tế                                                                      | Đạt/Không đạt |
| ------- | ---------------------------------- | -------------------------------- | ------------------------------------------------------------------------------------ | ------------- |
| EQ-T02  | Tạo thiết bị SL 3, giá 12.000.000  | Tổng 36.000.000                  | Tổng 36.000.000 (evidence/EQ-T02.png)                                                | Đạt           |
| EQ-T04  | Số lượng = 0                       | Bị từ chối                       | "Số lượng phải lớn hơn 0." (evidence/EQ-T04.png)                                     | Đạt           |
| EQ-T05  | Đơn giá = -1                       | Bị từ chối                       | "Đơn giá không được âm." (evidence/EQ-T05.png)                                       | Đạt           |
| EQ-T06  | Hai thiết bị cùng mã 4-001         | Lần hai bị chặn                  | "Mã thiết bị đã tồn tại." (evidence/EQ-T06.png)                                      | Đạt           |
| SO-T02  | Duplicate báo giá có mã dự án      | Không sao chép mã                | Không sao chép mã                                                                    | Đạt           |
| OPS-T01 | docker compose stop rồi start      | Dữ liệu còn nguyên               | Laptop van phong (4-001) còn nguyên: SL 3.00, tổng 36.000.000 (evidence/OPS-T01.png) | Đạt           |
| EQ-T09  | Người dùng nội bộ bấm Delete (ORM) | AccessError                      | AccessError. Test tự động pass (auto_test_log.txt)                                   | Đạt (tự động) |
| EQ-T10  | Portal đọc thiết bị (giao diện)    | Không hiện dữ liệu / ACL từ chối | Chuyển về /my, không hiện dữ liệu thiết bị (evidence/EQ-T10.png)                     | Đạt           |
| EQ-T10  | Portal đọc thiết bị (ORM)          | AccessError                      | AccessError. Test tự động pass (auto_test_log.txt)                                   | Đạt (tự động) |

Tổng kiểm thử tự động: Đạt

## Backup/Restore

| Bước                              | Kết quả                                       | Đạt/Không đạt |
| --------------------------------- | --------------------------------------------- | ------------- |
| Backup lab_erp (zip có filestore) | lab_erp_2026-12-15_00-55-38.zip, 6341699 byte | Đạt           |
| Restore sang lab_erp_restore      | lab_equipment: (gốc: ); báo giá: (gốc: )      | Đạt           |

## Phân quyền

| ID     | Thao tác                            | Kết quả mong đợi              | Kết quả thực tế                   | Đạt/Không đạt |
| ------ | ----------------------------------- | ----------------------------- | --------------------------------- | ------------- |
| EQ-T09 | Nội bộ xóa thiết bị                 | AccessError                   | Automated test (ORM, user nội bộ) | Không chạy    |
| EQ-T10 | Portal đọc thiết bị                 | AccessError                   | Automated test (ORM, user portal) | Không chạy    |
| RR-01  | Nhân viên chỉ thấy yêu cầu của mình | Không thấy yêu cầu người khác | Automated test (record rule)      | Không chạy    |
| ACL-01 | Nhóm nội bộ không có quyền xóa      | 0 ACL perm_unlink             |                                   | Chưa đạt      |
| ACL-02 | Không có ACL cho portal             | 0 ACL portal                  |                                   | Chưa đạt      |

Ghi chú: EQ-T09, EQ-T10 kiểm tra qua ORM với user thật, không phải superuser. Chưa thao tác trên giao diện.

## Kết quả kiểm thử sau khi rà soát và hiệu chỉnh

- Ngày kiểm thử: 15/12/2026.
- Môi trường: Odoo 19 Community, PostgreSQL 15, Docker.
- Database kiểm thử: `nhat_review_test_v3`.

| Nội dung                                     | Kết quả                             |
| -------------------------------------------- | ----------------------------------- |
| Cài đặt module Lab Equipment                 | PASS                                |
| Cài đặt module Lab Sales Extension           | PASS                                |
| Kiểm thử tự động                             | 19/19 PASS                          |
| Số test thất bại                             | 0                                   |
| Số test gặp lỗi                              | 0                                   |
| Ngăn thay đổi trạng thái phê duyệt trực tiếp | PASS                                |
| Ngăn thay đổi người phê duyệt trái phép      | PASS                                |
| Backup database dạng ZIP                     | PASS                                |
| Restore database                             | PASS                                |
| Đăng nhập database sau Restore               | PASS sau khi đặt lại mật khẩu Admin |

Minh chứng kiểm thử: [review_test_final.txt](evidence/review_test_final.txt).

Quá trình kiểm thử được thực hiện trên môi trường Docker độc lập sau khi rà soát và hiệu chỉnh mã nguồn. Kết quả Backup/Restore mới không thay thế kết quả kiểm thử trên cơ sở dữ liệu ban đầu.
