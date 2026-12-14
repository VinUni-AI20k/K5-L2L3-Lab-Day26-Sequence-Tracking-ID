# P1 Quang v2 — tình trạng sau sửa

> Lịch sử bản v2 đầu tiên. Bản gửi lại mới nhất và số liệu hiện tại xem [P1_QUANG_GUI_LAI.md](P1_QUANG_GUI_LAI.md).

- Nguồn: `P1_Quang_v2.zip` do Quang gửi; tệp của Dũng và Trại tại main commit `a6a5d1c`.
- Lấy nguyên byte `annotations.json` từ backup để cập nhật `nop_bai/p1/2.json`.
- Giữ nguyên `nop_bai/p1/goc/2.json`.
- Có 60 cuboid ở frame 3–7, mỗi frame 12 khối; 0 Track, gid để trống. Ngoài khúc có 10 khối ở frame 0 và 9 khối ở frame 1, giữ nguyên theo bản xuất.
- So với lần nộp trước, chỉ frame 5, 6 và 7 thay đổi; frame 3 chưa thay đổi.

## Frame 3 với Dũng

Còn 18 dòng khác biệt, khớp `Dung-Quang-v2.csv`: 3 vật chỉ Dũng gán, 8 lệch kích thước >15%, 7 lệch hướng >15°. Chưa xác nhận bên nào sai. Ba Pedestrian chỉ Dũng gán có tâm XY gần (21.6, 8.6), (21.6, 8.1), (35.2, -4.7).

## Frame 7 với Trại

Còn 5 lệch kích thước >15%, ở các vật sau (tọa độ tâm XY làm tròn của Quang, không phải ID CVAT):

| Lớp | X (m) | Y (m) | Cần đối chiếu |
|---|---:|---:|---|
| Pedestrian | 33.8 | -5.2 | Kích thước |
| Pedestrian | 14.1 | -6.8 | Kích thước |
| Pedestrian | 34.0 | -4.6 | Kích thước |
| Van | 34.6 | 3.6 | Kích thước |
| Cyclist | 22.2 | 4.1 | Kích thước |

Hai bên đều có 12 cuboid tại frame 7; phép so không còn báo thiếu/thừa, khác lớp hoặc lệch hướng. Điều này chưa chứng minh chất lượng nhãn đã đúng.

## Giới hạn kiểm tra

Đã kiểm JSON, lớp hợp lệ, Shape, kích thước dương, đủ frame 3–7 và bảo toàn bản gốc. Phép so được tính bằng JavaScript theo quy tắc trong `tools/ghep.py`: ghép tâm XY gần nhất trong 2 m, kích thước theo mẫu số nhỏ hơn, chênh lệch yaw theo vòng 360°. Chưa chạy lệnh Python ghép toàn nhóm, chưa kiểm chất lượng hình học trên CVAT. Kết quả chỉ giúp tìm vị trí cần xem, không tự kết luận nhãn đúng/sai.

## Xác nhận tiếp theo của Quang

Quang thông báo Dũng đã sửa, đồng thời xác nhận bản Quang v2 đã sửa theo Trại. Quang chốt giữ box hiện tại và chấp nhận chênh lệch kích thước còn lại, lấy Trại làm tham chiếu. Đây là quyết định do Quang cung cấp; các con số phía trên vẫn là kết quả so với main a6a5d1c, chưa phải kết quả ghép mới. Dũng xác nhận phương án này khi ghép lại. Chưa đánh dấu 0 khác biệt hoặc hoàn thành P1.
