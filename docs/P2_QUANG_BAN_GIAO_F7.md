# Bàn giao F7 sau đồng bộ kích thước với Dũng

Đã đồng bộ kích thước 8 GID theo Dũng, giữ nguyên đáy Cuboid và bàn giao F7 cho Trại.

Theo yêu cầu trực tiếp của Quang, lấy L/W/H tại F3 trong `nop_bai/p2/1.json` (commit nguồn 151c263, main 7b938be) làm kích thước thống nhất cho GID 2, 3, 4, 5, 6, 7, 8, 12. Áp dụng mọi keyframe của tám Track, kể cả Outside; không đổi trạng thái Outside/Occluded, X/Y, class, GID hoặc yaw. Các Track khác giữ nguyên.

Khi đổi H: Z mới = Z cũ + (H mới − H cũ)/2; giữ nguyên cao độ đáy từng keyframe. Đây là đồng bộ theo lựa chọn của thành viên, chưa phải xác nhận lại độ khớp point cloud sau sửa. Xác nhận PASS trước đây của Dũng áp dụng bản trước lần cập nhật này.

## Trại nhận F7

| GID | Lớp | L | W | H | Z tâm | Z đáy |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Car | 3.490000 | 1.610000 | 1.450000 | -1.049759 | -1.774759 |
| 2 | Car | 4.114481 | 2.119251 | 1.561478 | -0.877858 | -1.658597 |
| 3 | Cyclist | 1.104441 | 0.891296 | 1.877770 | -0.835288 | -1.774173 |
| 4 | Van | 4.714885 | 1.833702 | 2.075431 | -0.736099 | -1.773814 |
| 5 | Pedestrian | 1.098217 | 0.654763 | 1.820629 | -0.807461 | -1.717776 |
| 6 | Pedestrian | 0.711430 | 0.542828 | 1.714447 | -0.809547 | -1.666771 |
| 7 | Pedestrian | 1.118059 | 1.000000 | 1.869835 | -0.828864 | -1.763782 |
| 8 | Pedestrian | 1.118059 | 1.000000 | 1.869835 | -0.896378 | -1.831296 |
| 9 | Pedestrian | 0.670000 | 0.700000 | 1.870000 | -0.928171 | -1.863171 |
| 11 | Pedestrian | 0.915908 | 0.770115 | 1.834207 | -0.859011 | -1.776115 |
| 12 | Pedestrian | 0.913451 | 0.724228 | 1.857200 | -0.807706 | -1.736306 |
| 15 | Pedestrian | 0.910000 | 0.717004 | 1.860000 | -0.806874 | -1.736874 |

CSV đầy đủ tọa độ/yaw và kích thước chính xác: `docs/P2_QUANG_F7.csv`. GID 2 lấy trạng thái giữ từ keyframe F3; không cần tạo thêm keyframe F7 chỉ để bàn giao.

## Trại cần làm tiếp

- Kế thừa cùng GID và L/W/H của tám vật đã đổi tại F7; đối chiếu box với camera/point cloud ở F7–F11 trước khi sửa.
- Duy trì L/W/H nhất quán trên Track; khi chỉnh H giữ đáy tiếp đất bằng công thức trên, không sao chép Z tâm giữa các frame.
- Tự cập nhật `nop_bai/p2/3.json`; giữ nguyên `nop_bai/p2/goc/3.json`. Nếu kích thước không hợp vật thể, báo Dũng và Quang để thống nhất lại.
- Kiểm lại F11 và bàn giao thay đổi cho Hương, tránh chỉ sửa F7 rồi tạo chênh lệch mới ở đầu nối sau.
- SO_ID.csv hiện đã có GID 16; không cấp lại ID hoặc đổi người cấp vì lần này chỉ sửa hình học.

Trạng thái: đã chuẩn bị dữ liệu bàn giao, chưa có xác nhận Trại đã tiếp nhận hoặc chỉnh bài.
