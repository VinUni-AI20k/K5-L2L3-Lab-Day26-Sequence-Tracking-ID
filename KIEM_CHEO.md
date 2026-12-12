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

## Đối chiếu P1 Quang (STT1) – Thường (STT5)

Các nhận xét dưới đây được kiểm tra trên task review CVAT, frames 0 và 3. Chờ STT1 xác nhận và cập nhật annotation; giữ nguyên bản gốc `goc/1.json`.

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| 1 | 5 → 1 (review CVAT) | 0 | Cyclist tại x=29.56, y=4.29 m | Box chưa đúng kích thước/vị trí: đáy cao hơn mặt đường và còn điểm LiDAR phía dưới; phần trên dư nhiều so với đỉnh đầu. Kích thước hiện tại 1.269 × 0.644 × 1.814 m, cần căn lại để ôm vật thể theo guideline. | Chờ STT1 chỉnh annotation |
| 1 | 5 → 1 (review CVAT) | 0 | Car gần Truck nhất, Car tại x=31.87, y=6.39 m | Đáy box ước tính z=−1.712 m, thấp hơn nhẹ so với các điểm LiDAR mặt đường gần nhất (khoảng z=−1.67 đến −1.70 m; chênh khoảng 1–4 cm). Điểm mặt đường thưa nên cần STT1 xác nhận trên Side view. | Chờ STT1 xác nhận/chỉnh nếu cần |
| 1 | 5 → 1 (review CVAT) | 3 | Car được chỉ trong ảnh kiểm tra | Box ngắn, chưa bao hết phần đuôi xe theo quan sát RGB và point cloud; cần kéo dài theo thân xe để bao hết vật thể. | Chờ STT1 chỉnh annotation |
| 1 | 5 → 1 (review CVAT) | 3 | Box tại x=38.4, y=3.7 m | Đang gán class Truck nhưng vật thể là Car; đổi class Truck → Car. | Chờ STT1 sửa class |
