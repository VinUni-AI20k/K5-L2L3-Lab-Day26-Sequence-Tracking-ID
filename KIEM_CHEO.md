# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|

## Đối chiếu tệp P1 Quang – Khôi

Quang đã xác nhận kiểm chéo với Khôi trong trao đổi. Chưa có mô tả chi tiết kết quả sửa từ hai thành viên.

Các dòng dưới do hàm `so_sanh` trong `tools/ghep.py` phát hiện trên `nop_bai/p1/1.json` và `nop_bai/p1/2.json` hiện tại. Cần Quang/Khôi xem camera và point cloud, xác nhận cách xử lý rồi cập nhật trạng thái.

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Car tại x=31.9, y=6.3 m | chỉ người 1 gán | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Pedestrian tại x=12.9, y=-5.0 m | kích thước lệch quá 15% | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Pedestrian tại x=35.2, y=-5.3 m | kích thước lệch quá 15% | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Pedestrian tại x=12.7, y=-6.0 m | kích thước lệch quá 15% | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Pedestrian tại x=35.1, y=-4.6 m | kích thước lệch quá 15% | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Pedestrian tại x=21.5, y=8.0 m | kích thước lệch quá 15% | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Pedestrian tại x=21.5, y=8.7 m | kích thước lệch quá 15% | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Pedestrian tại x=35.1, y=-3.8 m | kích thước lệch quá 15% | Chờ Quang/Khôi xác nhận trên CVAT |
| 1 | 1 → 2 (đối chiếu tệp bằng script) | 3 | Truck tại x=38.4, y=3.7 m | khác lớp: Truck / Car | Chờ Quang/Khôi xác nhận trên CVAT |

Nguồn: `1.json` SHA-256 `38b3723cf6ca76554b8e006d7ba3e91bc34951c2947948ef3912c12cca5b6abf`; `2.json` SHA-256 `9bd155a8948e3f0cf3b9528415ad7252de16f2d50b781cb152fcc9f0b42bdab8`. CSV chi tiết tạm: `khac_biet_p1_quang_khoi.csv` (được Git bỏ qua).
