# Đối chiếu sơ bộ frame 16 — Manh và Thường

Trợ lý đối chiếu dữ liệu theo yêu cầu Khôi. Đây là so sánh **P1** của Manh (`nop_bai/p1/4.json`) với frame 16 của bản QC Thường do Manh sửa (`QC_Thuong_P1_da_sua.zip`); chưa có P2 của Manh nên không kết luận `gid` hoặc trạng thái ở P2 đã khớp. `gid` trong bảng lấy theo bản tracking nháp `report/qc/p2_5_nhap_tu_dong.json`, cần kiểm trực quan, đặc biệt `gid=13/14`.

Sai lệch tâm là khoảng cách hai chiều XY. Sai lệch kích thước lớn nhất là |a−b| / max(min(|a|, |b|), 0,1 m) trên ba trục; sai lệch hướng là góc yaw ngắn nhất. Số liệu làm tròn và không tự quyết định box nào đúng.

| gid nháp | Lớp | Tâm Manh (x, y, z), m | Tâm QC Thường (x, y, z), m | Lệch XY, m | Lệch kích thước lớn nhất | Lệch hướng |
|---:|---|---|---|---:|---:|---:|
| 2 | Car | 23,36; 6,49; 0,29 | 23,65; 6,49; 0,33 | 0,29 | 15,2% | 1,3° |
| 4 | Car | 26,27; 3,86; 0,46 | 26,34; 3,86; 0,49 | 0,07 | 21,1% | 1,3° |
| 5 | Van | 38,71; 0,49; 0,76 | 40,24; 0,36; 0,78 | 1,54 | 57,4% | 3,0° |
| 13 | Pedestrian | 23,65; 8,61; −0,81 | 24,60; 9,00; 0,54 | 1,03 | 62,0% | 0,0° |
| 14 | Pedestrian | 23,70; 8,00; −0,89 | 24,61; 8,52; 0,53 | 1,05 | 24,1% | 0,0° |
| 15 | Pedestrian | 30,35; −3,33; 0,35 | 30,29; −3,31; 0,40 | 0,07 | 14,9% | 5,0° |
| 16 | Pedestrian | 30,61; −4,10; 0,35 | 30,57; −4,08; 0,40 | 0,05 | 23,2% | 175,3° |
| 17 | Pedestrian | 30,65; −4,77; 0,45 | 30,64; −4,78; 0,47 | 0,01 | 50,7% | 4,1° |

Các cặp 13/14 được ghép theo thứ tự tương đối trên vỉa hè, không phải theo khoảng cách gần nhất; cần kiểm tra danh tính khi Manh có P2. Biên bản `KIEM_CHEO.md` đã ghi hai box tương ứng trong P1 Manh bị giữ tọa độ cũ và không có điểm LiDAR, cùng với hướng khác gần 180° của người giữa nhóm ba người. Hai bản Van lần lượt dài khoảng 5,12 m và 8,06 m; cần nhóm chốt theo quan sát, không tự chọn dựa vào phép so sánh.

**Còn mở:** đối chiếu trên CVAT với dữ liệu P2 của Manh; xác nhận `gid`, hướng, kích thước, trạng thái và sửa trong P2 khi có đủ căn cứ. Không chỉnh snapshot P1 đã khóa.

## Kiểm tra bản Manh cập nhật trên remote

Commit `d1001c9` trên `origin/main` bổ sung `report/qc/manh_task49_sau_kiem_cheo.json`, SHA-256 `b0cebac76284d41f88e208337351729b632673c1f4ec853ebf12c66961eaba5f`; bản này có 66 Shape và chưa có Track. Đối chiếu tám box frame 16 với `nop_bai/p1/4.json` đang dùng trong bảng: tất cả ghép được, cùng lớp và cùng toàn bộ tọa độ/kích thước/hướng. Do đó các số liệu hình học trong bảng không đổi khi so với bản Manh mới; chưa kiểm tra các thuộc tính và các frame khác bằng phép đối chiếu này. Đây vẫn chưa phải P2 của Manh và không xác nhận `gid` hay trạng thái.

## Rà phép ghép P2 sau khi có tệp STT4

Tại commit `77f4008`, `nop_bai/p2/4.json` có 66 Shape, không có Track hay `gid`, nội dung annotation trùng bản QC P1 nêu trên. Chạy hàm `ghep(..., CHIA[5], track=True)` trong bộ nhớ với năm JSON hiện tại (không tạo bản ghép hay sửa đầu vào) cho 71 Track và 107 cảnh báo. Trong đó 53 cảnh báo thiếu `gid` đến từ Shape của STT4 ở các frame do STT4 đóng góp; có 25 cảnh báo kích thước lệch quá 15% trên toàn nhóm. Các số này là kết quả sàng lọc của công cụ, không phải 107 lỗi độc lập đã được kiểm trực quan.

Tại frame 16, công cụ thấy 7 box chỉ có ở STT5 (`gid` 1 và 7–12); Khôi xác nhận đã chủ ý gán vì các vật còn trong vùng, nhưng STT4 chưa có box tương ứng và các phạm vi đó đang khác `SO_ID.csv`. Ngoài ra có 7 cảnh báo kích thước, một cảnh báo hướng và 8 cặp không đối chiếu được `gid` do bản STT4 chưa có ID. Ghép theo tâm có thể tráo `gid=13/14`; cần rà trực quan và so P2 thực sự của Manh trước khi chốt.

**Lưu ý về công cụ:** trước lượt sửa tại máy này, `tools/ghep.py` đặt `source="manual"` cho mọi Track trong kết quả ghép, kể cả khi nguồn đầu vào là `auto` hoặc `semi-auto`. Công cụ đã được sửa để giữ nguồn khi nhất quán, ghi `semi-auto` khi trộn nguồn thủ công/tự động và giữ `file` khi có nguồn nhập tệp. Đã kiểm tra các trường hợp nguồn đơn và trộn bằng phép ghép mẫu; ghép thử dữ liệu hiện tại trong bộ nhớ cho 61 Track `manual`, 10 Track `semi-auto` và vẫn còn 107 cảnh báo. Thông tin này không thay thế kiểm tra nguồn gán nhãn theo quy định bài; không nộp bản ghép khi các cảnh báo chưa được xử lý.
