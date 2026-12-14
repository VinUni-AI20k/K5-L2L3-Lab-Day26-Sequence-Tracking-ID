# P2 Quang — rà soát bản sau kiểm chéo

Nguồn: P2_Quang_sau_kiem_cheo.zip trên máy, thời gian sửa tệp 14/12/2026 10:13 (GMT+7). Đây là bản cập nhật kích thước, chưa phải xác nhận toàn bộ kiểm chéo đã hoàn tất.

Giữ nguyên 15 Track và gid 1–15, không đổi class; không có Shape lẻ F3–F7. Giữ nguyên bản gốc nop_bai/p2/goc/2.json, SHA-256: 85A9105DB884D002AD184828BE845C3530B1AB052DE0019414E450675E255BFC.

## Biến động kích thước trên keyframe đang hiện F3–F7

Đơn vị cm, mỗi ô là độ chênh lớn nhất dài / rộng / cao. Không tính keyframe Outside. Các Track vẫn còn sai số dưới 1 cm, không mô tả là hoàn toàn bằng nhau.

| gid | Lớp | Trước sửa | Sau sửa |
|---:|---|---|---|
| 1 | Car | 2.408 / 0.282 / 10.24 | 0.392 / 0.474 / 0.278 |
| 2 | Car | 0 / 0 / 0 | 0 / 0 / 0 |
| 3 | Cyclist | 34.692 / 27.061 / 17.185 | 0.136 / 0.069 / 0.408 |
| 4 | Van | 72.89 / 0.998 / 14.589 | 0.402 / 0.372 / 0.046 |
| 5 | Pedestrian | 23.947 / 16.04 / 19.007 | 0.42 / 0.187 / 0.063 |
| 6 | Pedestrian | 26.753 / 18.501 / 7.031 | 0.243 / 0.059 / 0.674 |
| 7 | Pedestrian | 46.771 / 34.053 / 24.646 | 0.035 / 0.3 / 0.421 |
| 8 | Pedestrian | 29.475 / 20.471 / 25.299 | 0.212 / 0.365 / 0.254 |
| 9 | Pedestrian | 26.507 / 15.032 / 28.862 | 0.069 / 0.263 / 0.016 |
| 10 | Pedestrian | 23.9 / 20.525 / 3.563 | 0.01 / 0.053 / 0.016 |
| 11 | Pedestrian | 45.145 / 18.975 / 2.299 | 0.409 / 0.011 / 0.421 |
| 12 | Pedestrian | 42.243 / 30.448 / 2.299 | 0.162 / 0.025 / 0.421 |
| 13 | Pedestrian | 26.941 / 10.622 / 12.65 | 0.345 / 0.722 / 0.28 |
| 14 | Pedestrian | 29.211 / 7.967 / 2.299 | 0.345 / 0.423 / 0.28 |
| 15 | Pedestrian | 42.489 / 23.9 / 2.299 | 0.345 / 0.722 / 0.28 |

## Giải trình và việc còn cần xác nhận

- GID 10: Quang xác nhận vật thực sự ra khỏi vùng tại F4 rồi xuất hiện lại F5–F6. Giữ Outside F4 và giữ cùng Track/gid 10; Outside lại tại F7. Không đổi sang Occluded khi đó là ra khỏi vùng thật. Đây là xác nhận của thành viên, chưa được trợ lý kiểm trực quan độc lập.
- GID 8 F6: bản mới đã sửa Z tâm từ -1.217 m lên khoảng -0.513 m (nâng 70.4 cm), đồng thời chỉnh XY. Đáy mới khoảng -1.383 m, cao hơn đáy F5/F7 khoảng 44 cm. Đã xem box trong CVAT nhưng góc nhìn hiện tại chưa đủ kết luận độ khớp mặt đường; cần người kiểm chéo xác nhận trực quan, không tự dịch box theo trung bình các frame. Outside F8/F9/F10 đều bật, Track không hiện lại ngoài khúc.
- GID 2: giữ cùng vị trí từ F3 đến F7, Outside tại F8. Nếu box vẫn khớp vật thể thì có thể giữ; hiện chưa có xác nhận cụ thể việc đối chiếu trực quan đủ F3–F7.
- GID 13 Outside từ F7 và GID 14 từ F6 giữ theo xác nhận trước của Quang.

## Bàn giao

Tập gid đang hiện tại F7 vẫn là 1–9, 11, 12, 15. So với bản gốc, vị trí và class của các trạng thái F7 không đổi; giữ bảng docs/P2_QUANG_F7.csv. Trại đã cấp gid 16 ở khúc sau, nên tiếp tục tra SO_ID.csv mới nhất, không dùng lại 16 cho vật mới khác.

Không sửa P1, SO_ID.csv hoặc bản gốc P2. Không ghi toàn bộ lỗi đã sửa, không giả định cao độ F6 đúng từ JSON. Dũng xem lại các mục còn chờ trước khi chốt.

## Cập nhật xác nhận sau rà soát

Dũng đã xác nhận PASS khúc Quang F3–F7 trong KIEM_CHEO.md tại commit aa7aa05 (đã vào main): GID 8 F6 cao độ hợp lệ, GID 2 F3–F7 khớp vật thể, chấp nhận giải trình GID 10. Các mục chờ trong phần lịch sử phía trên đã được Dũng xác nhận; không yêu cầu Quang sửa thêm các mục đó.

## Đồng bộ sau bản chuẩn hóa của Dũng

Theo yêu cầu Quang, đã đồng bộ LWH GID 2, 3, 4, 5, 6, 7, 8, 12 với F3 bản Dũng (151c263) trên mọi keyframe của tám Track, giữ nguyên đáy bằng dịch Z tương ứng nửa chênh H. File gốc giữ nguyên. Xác nhận PASS trước đây của Dũng áp dụng bản trước lần thay đổi này; lần sửa mới cần kiểm lại hình học và F7. Bảng F7 mới trong docs/P2_QUANG_F7.csv thay bảng cũ, chờ Trại tiếp nhận và nối kích thước đến F11.
