# P1 Quang — bản gửi lại mới nhất

Nguồn: `P1_Quang_v2.zip` mới nhất được Quang gửi lại, cập nhật tiếp trong PR #12. Cùng tên ZIP nhưng khác nội dung bản trước; tài liệu này mô tả bản có 15 khối tại frame 3.

- Cập nhật nguyên byte annotations.json vào `nop_bai/p1/2.json`; không thay đổi `nop_bai/p1/goc/2.json`.
- Frame 3: 15 cuboid; frame 4, 5, 6, 7: mỗi frame 12 cuboid. Tổng khúc 3–7: 63 cuboid; 0 Track; gid trống.
- Giữ nguyên 10 khối ở frame 0 và 9 khối ở frame 1 theo bản xuất. Công cụ ghép lọc theo khúc cá nhân.
- Đã kiểm cấu trúc, lớp hợp lệ, kích thước dương, đủ frame 3–7 và bản gốc không thay đổi.

## Kết quả so với tệp trên main 76ddd73

| Frame | Cặp | Khác biệt |
|---|---|---|
| 3 | Dũng – Quang | Hai bên đều 15 khối; 20 dòng gồm 11 lệch kích thước >15%, 9 lệch hướng >15°; không báo thiếu/thừa hoặc khác lớp |
| 7 | Quang – Trại | Hai bên đều 12 khối; 4 lệch kích thước >15%; không báo thiếu/thừa, khác lớp hoặc lệch hướng |

Ba Pedestrian trước đây chỉ Dũng gán ở frame 3 hiện đều có cặp tương ứng theo phép ghép tâm XY. Kết quả ghép cặp không tự chứng minh vật đủ điều kiện gán hoặc box đúng hình học.

Phép so bằng JavaScript theo thuật toán `tools/ghep.py` (ghép tâm XY gần nhất trong 2 m, kích thước theo mẫu số nhỏ hơn, chênh lệch yaw theo vòng 360°). Chưa chạy ghép toàn nhóm bằng Python hoặc kiểm hình học trên CVAT. Không tự sửa nhãn từ kết quả so tệp.

Frame 7: Quang xác nhận Quang và Trại đã đối chiếu, thống nhất giữ nguyên box hiện tại, chấp nhận 4 chênh lệch kích thước và không yêu cầu sửa thêm. Đã ghi quyết định #7 trong QUYET_DINH.md và chốt dòng kiểm chéo tương ứng. Đây là kết quả đồng thuận của hai thành viên; phép so tự động vẫn có 4 chênh lệch. Việc ghép cuối và khóa Phase 1 do Dũng thực hiện theo tiến độ chung của nhóm.
