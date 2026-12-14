# Quang kiểm chéo Phase 2 của Trại (F7–F11)

Nguồn: main 540ee43, `nop_bai/p2/3.json`, rà soát ngày 14/12/2026. Đây là kiểm tra JSON, chưa thay thế đối chiếu camera/point cloud trên CVAT. Quang xác nhận chưa kiểm trực quan. Không sửa JSON của Trại hoặc thư mục gốc.

## ID, phạm vi và bàn giao

- 14 Track, GID 1–12, 15, 16, không trùng GID; không có Shape lẻ F7–F11.
- F7 có 12 GID: 1–9, 11, 12, 15; F11 có 12 GID: 1–11, 16. Khớp tập ID và class của Quang ở F7 và Hương ở F11.
- GID 12 Outside F9, GID 15 Outside F10; các Track còn hiện ở F11 kết thúc bằng Outside F12.
- GID 16 có keyframe F8, F10, F11: F9 được nội suy, không tự kết luận thiếu keyframe.
- GID 10 bắt đầu F10, giữ ID cũ. Cần đối chiếu F7–F9: báo cáo Trại mô tả bị cây che; Quang đã giải trình ra khỏi vùng ở khúc trước. Người gán cần xác minh lại diễn biến thực tế và dùng Outside/Occluded đúng guideline.
- Bản gốc và bản làm việc của Trại hiện giống nhau theo byte; không tự kết luận thiếu bài sửa khi chưa chốt kiểm chéo.

## Kích thước cần Trại rà soát

Theo GUIDELINE.md §4: kích thước Track giữ ổn định; Pedestrian chỉ cho phép dài/rộng biến động tối đa 0,2 m theo bước chân, không áp dụng ngưỡng này cho chiều cao. Không chọn kích thước đúng chỉ bằng cách lấy trung bình. Chọn frame thấy rõ trên CVAT và sửa theo vật thể.

Bảng chỉ tính keyframe đang hiện trong F7–F11. Giá trị mét; số làm tròn để trình bày.

| GID | Lớp | Dài min–max (frame) | Rộng min–max (frame) | Cao min–max (frame) | Chênh L/W/H (cm) |
|---:|---|---|---|---|---|
| 1 | Car | 3.506 F8 → 3.573 F10 | 1.602 F7 → 1.822 F10 | 1.345 F7 → 1.404 F8 | 6.7 / 22.0 / 5.9 |
| 2 | Car | 3.714 F11 → 3.835 F10 | 1.741 F10 → 1.867 F9 | 1.567 F7 → 1.639 F9 | 12.1 / 12.6 / 7.2 |
| 3 | Cyclist | 1.451 F7 → 2.115 F8 | 0.598 F8 → 0.700 F11 | 1.641 F11 → 1.706 F7 | 66.4 / 10.2 / 6.5 |
| 4 | Van | 3.986 F7 → 4.467 F11 | 1.824 F7 → 2.092 F10 | 1.857 F8 → 1.984 F9 | 48.1 / 26.9 / 12.6 |
| 5 | Pedestrian | 0.515 F7 → 0.580 F11 | 0.477 F10 → 0.664 F7 | 1.702 F11 → 1.854 F8 | 6.5 / 18.7 / 15.1 |
| 6 | Pedestrian | 0.518 F7 → 0.600 F10 | 0.531 F11 → 0.701 F7 | 1.585 F11 → 1.812 F9 | 8.2 / 16.9 / 22.7 |
| 7 | Pedestrian | 0.650 F7 → 0.712 F8 | 0.618 F9 → 0.717 F7 | 1.683 F11 → 1.834 F7 | 6.1 / 9.9 / 15.2 |
| 8 | Pedestrian | 0.585 F11 → 0.804 F10 | 0.349 F7 → 0.563 F10 | 1.524 F9 → 1.728 F8 | 21.9 / 21.4 / 20.4 |
| 9 | Pedestrian | 0.700 F10 → 0.839 F9 | 0.527 F9 → 0.646 F10 | 1.512 F11 → 1.623 F9 | 13.9 / 11.8 / 11.1 |
| 10 | Pedestrian | 0.571 F11 → 0.634 F10 | 0.502 F10 → 0.509 F11 | 1.588 F11 → 1.620 F10 | 6.3 / 0.7 / 3.2 |
| 11 | Pedestrian | 0.680 F8 → 0.916 F7 | 0.529 F9 → 0.770 F7 | 1.614 F8 → 1.864 F11 | 23.6 / 24.1 / 24.9 |
| 12 | Pedestrian | 0.548 F8 → 0.768 F7 | 0.420 F7 → 0.553 F8 | 1.813 F8 → 1.834 F7 | 22.0 / 13.3 / 2.1 |
| 15 | Pedestrian | 0.491 F7 → 0.650 F9 | 0.565 F8 → 0.717 F7 | 1.598 F9 → 1.834 F7 | 15.9 / 15.2 / 23.6 |
| 16 | Car | 3.650 F8 → 3.650 F11 | 1.867 F11 → 1.867 F8 | 1.500 F8 → 1.500 F11 | 0.0 / 0.0 / 0.0 |

Ưu tiên: GID 3 dài lệch 66,4 cm; GID 4 dài 48,1 cm và rộng 26,9 cm; GID 1 rộng 22 cm. Pedestrian GID 8, 11, 12 vượt 20 cm ở dài hoặc rộng; GID 6, 8, 11, 15 cao lệch hơn 20 cm. Các Track khác vẫn cần giữ chiều cao và kích thước ổn định theo guideline, dù độ chênh nhỏ hơn.

## Kết luận

Đạt về tập GID và cấu trúc nối khúc. Chưa chốt PASS về hình học: Trại cần rà kích thước theo bảng, xác minh GID 10 F7–F9, xuất bản sửa vào `nop_bai/p2/3.json` và giữ nguyên `nop_bai/p2/goc/3.json`. Không tự thay nhãn của thành viên khác.
