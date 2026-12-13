# P2 Quang — bàn giao gid tại F7

Nguồn: P2_Quang.zip do Quang xuất trên CVAT; đủ 15 Track với gid 1–15, không trùng hoặc trống mã, không còn Shape lẻ trong F3–F7. Đây là bản gốc trước kiểm chéo.

## Trại nhận tại F7

Dùng bản ghép P1 đã khóa để làm P2. Nhận diện vật bằng ảnh và point cloud rồi kế thừa đúng gid dưới đây; tọa độ chỉ hỗ trợ tìm vật. Không dùng số ID tự đánh của CVAT thay gid.

| gid | Lớp | X (m) | Y (m) | Keyframe nguồn |
|---:|---|---:|---:|---:|
| 1 | Car | 15.7 | 6.17 | 7 |
| 2 | Car | 23.64 | 6.09 | 3 |
| 3 | Cyclist | 22.22 | 4.12 | 7 |
| 4 | Van | 34.63 | 3.62 | 7 |
| 5 | Pedestrian | 22.75 | 8.62 | 7 |
| 6 | Pedestrian | 22.71 | 7.99 | 7 |
| 7 | Pedestrian | 33.68 | -3.8 | 7 |
| 8 | Pedestrian | 33.96 | -4.56 | 7 |
| 9 | Pedestrian | 33.83 | -5.19 | 7 |
| 11 | Pedestrian | 14.41 | -5.07 | 7 |
| 12 | Pedestrian | 14.13 | -6.77 | 7 |
| 15 | Pedestrian | 14.14 | -6.12 | 7 |

Có 12 vật đang hiện tại F7: gid 1–9, 11, 12, 15. Gid lớn nhất Quang đã dùng: **15**. Quang không cấp gid mới; vật mới tiếp theo cấp từ **16**, phối hợp Trại quản lý SO_ID.csv để tránh trùng.

Car gid 2 giữ nguyên box từ keyframe F3 đến F7, Outside ở F8; tọa độ F7 trong bảng là trạng thái giữ từ F3. Các Track còn lại trong bảng có keyframe F7.

## Các Track không hiện tại F7

- gid 10: Outside tại F4, hiện lại F5–F6, Outside tại F7; cần kiểm chéo trực quan đoạn khuất/ra khỏi vùng để xác nhận chọn Outside phù hợp.
- gid 13: Outside từ F7; Quang đã xác nhận đúng.
- gid 14: Outside từ F6; Quang đã xác nhận đúng.
- gid 8: Outside từ F8, các keyframe F9–F10 cũng Outside nên không hiện lại.

## Tệp nộp và kiểm tra

- nop_bai/p2/2.json: bản xuất cá nhân.
- nop_bai/p2/goc/2.json: bản gốc trước kiểm chéo, giống nguyên byte tệp trong ZIP; giữ nguyên khi sửa sau này.
- docs/P2_QUANG_F7.csv: bảng bàn giao để Trại tra cứu.
- SO_ID.csv: giữ người cấp Dung, bổ sung tọa độ F7 và frame cuối quan sát trong phạm vi đã làm tới F7; đây chưa phải frame cuối của toàn chuỗi 0–24. Trại tiếp tục cập nhật khi nối các khúc sau.

Đã kiểm cấu trúc cuboid, lớp, kích thước dương, gid 1–15 duy nhất, không có Shape lẻ F3–F7 và bản gốc khớp tệp nguồn. Chưa xác nhận chất lượng hình học/tracking qua kiểm chéo trực quan trên CVAT; chưa chạy kiểm tra/ghép Phase 2 toàn nhóm khi chưa đủ bài. Không sửa dữ liệu P1 đã khóa.
