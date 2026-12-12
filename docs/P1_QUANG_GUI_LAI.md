# P1 Quang — bản gửi lại sau v2

Nguồn: `P1_Quang_v2.zip` được Quang gửi lại. Tuy cùng tên ZIP, nội dung annotations.json khác bản trong PR #10 đã merge.

- Cập nhật nguyên byte annotations.json vào `nop_bai/p1/2.json`; không thay đổi `nop_bai/p1/goc/2.json`.
- Frame 3: 14 cuboid; frame 4, 5, 6, 7: mỗi frame 12 cuboid. Tổng khúc 3–7: 62 cuboid; 0 Track; gid trống.
- Giữ nguyên 10 khối ở frame 0 và 9 khối ở frame 1 theo bản xuất. Công cụ ghép lọc theo khúc cá nhân.
- Đã kiểm cấu trúc, lớp hợp lệ, kích thước dương, đủ frame 3–7 và bản gốc không thay đổi.

## Kết quả so với tệp trên main 352340a

| Frame | Cặp | Khác biệt |
|---|---|---|
| 3 | Dũng – Quang | 20 dòng: 1 vật chỉ Dũng gán, 10 lệch kích thước >15%, 9 lệch hướng >15° |
| 7 | Quang – Trại | 5 lệch kích thước >15%; không báo thiếu/thừa, khác lớp hoặc lệch hướng |

Pedestrian còn chỉ Dũng gán tại frame 3 có tâm XY gần (35.2, -4.7). Hai Pedestrian ở gần (21.6, 8.1) và (21.6, 8.6) hiện đã có cặp tương ứng trong bản Quang gửi lại, còn chênh lệch kích thước/hướng.

Phép so bằng JavaScript theo thuật toán `tools/ghep.py` (ghép tâm XY gần nhất trong 2 m, kích thước theo mẫu số nhỏ hơn, chênh lệch yaw theo vòng 360°). Chưa chạy ghép toàn nhóm bằng Python hoặc kiểm hình học trên CVAT. Không tự sửa nhãn từ kết quả so tệp.

Quyết định Quang giữ box đã sửa theo Trại ở frame 7 vẫn được ghi trong QUYET_DINH.md. Các ghi nhận kiểm chéo của Dũng trong KIEM_CHEO.md là lượt kiểm trước bản gửi lại; cần Dũng cập nhật sau khi kiểm bản mới. Chưa ghi nhận P1 hết bất đồng.
