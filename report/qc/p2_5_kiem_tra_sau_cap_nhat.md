# Kiểm tra task 67 sau khi Khôi cập nhật

Khôi báo đã hoàn thành Phase 2; bản task được xuất lưu trước khi rà tại `report/qc/p2_5_task67_sau_khoi_hoan_thanh.json`, SHA-256 `790288fb00e8f2c4d64c6d5a2cb77f7d95190c8c64a744f837e7b628f484676b`. Task có 17 Track, 0 Shape. Các Track `gid=2, 3, 4, 5, 13, 14, 15, 16, 17, 18` là các Track đã có trong bản nháp, có chỉnh sửa trạng thái/điểm; 7 Track mới có `source=manual` nhưng `gid` trống.

| Thứ tự Track trong JSON (đánh số từ 0) | Lớp | Tâm frame 16 (x, y), m | `gid` |
|---:|---|---|---|
| 10 | Pedestrian | 23,54; −8,54 | trống |
| 11 | Pedestrian | 17,05; −4,82 | trống |
| 12 | Pedestrian | 16,66; −5,57 | trống |
| 13 | Pedestrian | 16,70; −6,30 | trống |
| 14 | Pedestrian | 16,80; −6,94 | trống |
| 15 | Pedestrian | 16,25; −7,91 | trống |
| 16 | Car | 15,41; 6,43 | trống |

Các Track mới có tâm cách các Track đã điền ID nhiều mét tại frame 16, nên chưa có căn cứ coi chúng là bản trùng và không tự xóa. Cần xác định vật thực tế, so với sổ ID và các khúc trước, gán đúng `gid` hoặc xử lý theo kết luận của người gán. Các Track cũ vẫn có `source=auto` hoặc `semi-auto`; cần kiểm tra phù hợp quy định của bài. Không tự ghi đè task hoặc xuất vào đường dẫn nộp bài khi còn các điểm này.

Rà thêm tâm theo các bản P2 trước đó: Track 10 cách vị trí `gid=12` ở frame 11 khoảng 1,04 m; Track 16 cách vị trí `gid=1` gần nhất trong frame 0–11 khoảng 0,35 m. Các Track Pedestrian 11–15 cũng nằm gần các vị trí trước đó của nhóm `gid=7–11`. Đây chỉ là gợi ý về vị trí, không xác nhận cùng người/vật; trước cập nhật, sổ ID ghi `gid=1` kết thúc ở frame 13 và `gid=7–12` kết thúc từ frame 7 đến 15. Khôi sau đó chọn giữ các Track như ghi dưới đây; nhóm vẫn cần đối chiếu.

## Cập nhật sau xác nhận của Khôi

Khôi xác nhận có chủ ý gán thêm cả 7 vật ở frame 16–24 sau khi kiểm tra chúng còn trong vùng gán, và sau đó chọn giữ nguyên các Track khi được nêu khả năng chúng nằm ngoài ảnh. Trợ lý đối chiếu thứ tự và vị trí ở các khúc trước, sau đó điền lần lượt cho Track 10–16 các `gid`: 12, 7, 8, 9, 10, 11, 1. Ánh xạ dựa vào vị trí và thứ tự, chưa chứng minh danh tính thực tế; cần nhóm xác nhận, nhất là nhóm năm người gần nhau. `SO_ID.csv` đã cập nhật phạm vi cuối tới frame 24 theo dữ liệu STT5 và ghi chú chờ nhóm đối chiếu; chưa coi khoảng trống giữa các khúc đã được xác nhận.

Rà thêm chuyển động: lấy các vị trí P2 trước frame 12 và không vượt quá frame cuối ghi trong sổ, khớp đường thẳng XY theo thời gian rồi ngoại suy tới frame 16. Sai lệch so với các tâm mới lần lượt là `gid=1`: 0,56 m; `7`: 0,63 m; `8`: 0,74 m; `9`: 0,58 m; `10`: 0,70 m; `11`: 0,60 m; `12`: 0,67 m. Các sai số phù hợp một giả thuyết về thứ tự chuyển động, nhưng phép ngoại suy không chứng minh danh tính, sự hiện diện trong ảnh hay việc vật còn trong vùng gán.

Đã xuất task 67 vào `nop_bai/p2/5.json` và `nop_bai/p2/goc/5.json`; hai tệp cùng SHA-256 `98dd5d47e88b23d6c74e166c774dd2a0691cbb3c7f74f2028c60becaf6e9f240`. Mỗi frame 16–24 không có `gid` trống hoặc trùng. Task có 7 Track `source=manual`, 8 `auto`, 2 `semi-auto`; quy định bài yêu cầu thành viên tự gán, vì vậy nguồn các Track tự động vẫn phải được xử lý và xác nhận. Bản xuất không có nghĩa nhóm đã chốt khúc gối hoặc hoàn tất bài.

### Rà point cloud và kích thước trên bản xuất

Đếm các điểm LiDAR thô nằm trong từng cuboid ở frame 16–24: `gid=10` có 8 điểm tại frame 23 và 6 điểm tại frame 24; các box còn lại có ít nhất 10 điểm thô. Một điểm trong hộp chưa chắc thuộc vật và hộp hiện tại có thể chưa ôm đúng cụm; cần xem trực tiếp trước khi quyết định có đủ 10 điểm thực sự thuộc vật hoặc cần dùng trạng thái nào.

Kích thước thay đổi theo keyframe ở nhiều Track. Một số khoảng dao động dài × rộng × cao lớn nhất (m): `gid=2` 0,63 × 0,11 × 0,07; `gid=3` 0,82 × 0,22 × 0,03; `gid=4` 0,20 × 0,37 × 0,08; `gid=7` 0,53 × 0 × 0,09; `gid=12` 0,34 × 0,12 × 0,12; `gid=18` 1,44 × 0,06 × 0,09. Guideline yêu cầu kích thước ổn định, với ngoại lệ dài/rộng người đi bộ tối đa 0,2 m do bước chân. Không tự lấy kích thước trung vị làm đáp án: cần xác định khung thấy rõ và rà độ ôm, mặt đất trước khi sửa.

### Bản Manh vừa có trên main

Tại commit `77f4008`, `nop_bai/p2/4.json` có 66 Shape, 0 Track và không có `gid`; nội dung JSON trùng `report/qc/manh_task49_sau_kiem_cheo.json` (bản P1 sau kiểm chéo). Do đó chưa thể đối chiếu Track/ID của Manh ở frame 16 dù tên đường dẫn là P2. Không tự chuyển Shape của Manh thành Track hoặc ghi đè bài của Manh.
