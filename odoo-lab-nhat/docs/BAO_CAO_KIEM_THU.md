# Báo cáo kiểm thử

Mã task: KAN-11. Odoo 19.0, PostgreSQL 15, database lab_erp và lab_test.
Lệnh test: docker compose run --rm web odoo -d lab_test -u lab_equipment --test-enable --test-tags /lab_equipment --stop-after-init
Kết quả log: 
Số test: 

| ID | Thao tác | Kết quả mong đợi | Kết quả thực tế | Đạt/Không đạt |
|---|---|---|---|---|
| EQ-T02 | Tạo thiết bị SL 3, giá 12.000.000 | Tổng 36.000.000 | Automated test (ORM) | Không chạy |
| EQ-T04 | Số lượng = 0 | Bị từ chối | Automated test: ValidationError | Không chạy |
| EQ-T05 | Đơn giá = -1 | Bị từ chối | Chưa viết automated test | Chưa thực hiện |
| EQ-T06 | Hai thiết bị cùng mã | Lần hai bị chặn | Chưa viết automated test | Chưa thực hiện |
| SO-T02 | Duplicate báo giá có mã dự án | Không sao chép mã | Mã trống ở bản sao | Đạt |
| OPS-T01 | docker compose stop rồi start | Dữ liệu còn nguyên | Đếm trước: , sau:  | Chưa đạt |
| EQ-T09 | Người dùng nội bộ không được xóa (ORM) | AccessError | Đạt theo auto_test_log.txt | Đạt |
| EQ-T10 | Portal không đọc được thiết bị (ORM) | AccessError | Đạt theo auto_test_log.txt | Đạt |

Tổng kiểm thử tự động: Chưa đạt

## Backup/Restore

| Bước | Kết quả | Đạt/Không đạt |
|---|---|---|
| Backup lab_erp (zip có filestore) | lab_erp_2026-12-15_00-55-38.zip, 6341699 byte | Đạt |
| Restore sang lab_erp_restore | lab_equipment:  (gốc: ); báo giá:  (gốc: ) | Đạt |

## Phân quyền

| ID | Thao tác | Kết quả mong đợi | Kết quả thực tế | Đạt/Không đạt |
|---|---|---|---|---|
| EQ-T09 | Nội bộ xóa thiết bị | AccessError | Automated test (ORM, user nội bộ) | Không chạy |
| EQ-T10 | Portal đọc thiết bị | AccessError | Automated test (ORM, user portal) | Không chạy |
| RR-01 | Nhân viên chỉ thấy yêu cầu của mình | Không thấy yêu cầu người khác | Automated test (record rule) | Không chạy |
| ACL-01 | Nhóm nội bộ không có quyền xóa | 0 ACL perm_unlink |  | Chưa đạt |
| ACL-02 | Không có ACL cho portal | 0 ACL portal |  | Chưa đạt |

Ghi chú: EQ-T09, EQ-T10 kiểm tra qua ORM với user thật, không phải superuser. Chưa thao tác trên giao diện.