# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 – cập nhật bản mới PR #12 | Quang ↔ Dũng | 3 | 15 khối mỗi bên | So với main 76ddd73: không báo thiếu/thừa hoặc khác lớp; còn 11 lệch kích thước >15%, 9 lệch hướng >15°. Các dòng kiểm trước là lịch sử của bản cũ. | Đã cập nhật tệp mới, chưa xác nhận hết khác biệt hoặc kiểm trực quan hoàn tất |
| P1 – chốt frame gối | Quang ↔ Trại | 7 | 12 khối mỗi bên | Còn 4 chênh lệch kích thước >15%; không báo thiếu/thừa, khác lớp hoặc lệch hướng. | Đã đối chiếu; Quang xác nhận hai người thống nhất giữ nguyên box, chấp nhận 4 chênh lệch kích thước và không yêu cầu sửa thêm. Xem quyết định #7 |
| P1 | Quang → Trại | 7–11 | Các vật đã kiểm | Không phát hiện lỗi qua kiểm chéo | Không cần sửa |
| P1 – đối chiếu sau ghép | Quang ↔ Trại | 7 | 12 cuboid mỗi bên trong bản hiện tại | Sau P1_Quang_v2.zip còn 5 lệch kích thước >15%; không còn khác biệt thiếu/thừa, lớp hoặc hướng theo phép so tệp. | Quang xác nhận đã sửa theo Trại và chốt giữ box v2, chấp nhận chênh lệch kích thước; chờ Dũng xác nhận khi ghép, chưa ghi hết khác biệt |
| P1 | Trại → Hương | 11 | Car góc dưới-trái, Pedestrian phía trước id 10 | Thiếu 2 vật có trong ảnh camera và đủ điểm LiDAR (Car thiếu truncated = có) | Chưa |
| P1 | Trại → Hương | 11 | Pedestrian id 9 | Gán thừa khối ma (trên ảnh 2D không có người) | Chưa |
| P1 | Trại → Hương | 11 | Cyclist id 1 | Cuboid chưa bao hết chiều dài xe đạp | Chưa |
| P1 | Trại → Hương | 11 | Pedestrian id 2, 3, 4, 11, 12 | Ngược hướng yaw 180 độ so với hướng di chuyển thực tế | Chưa |
| P1 | Trại → Hương | 11 | Pedestrian id 10 | Bị cắt mép phải ảnh, thiếu truncated = có | Chưa |
| P1 | Trại → Hương | 11–16 | Truck id 8, 22, 35, 45, 55, 56 | Là xe buýt (Bus) ngoài 5 lớp guideline; nhóm đã chốt không gán vật thể này, xóa khỏi 4.json | Chưa |
| P1 | Trại → Hương | 11–16 | Car id 6, 20, 34, 44, 53, 64 | Thiếu cờ uncertain = có và occlusion = 1 hoặc 2 do bị che khuất (id 64 cần occlusion = 2) | Chưa |
| P1 | Trại → Hương | 12 | Car cạnh Cyclist id 16, Pedestrian id 23 | Thiếu Car góc dưới-trái (cần truncated = có); id 23 thiếu truncated = có | Chưa |
| P1 | Trại → Hương | 12–13 | Pedestrian id 15 (F12), id 31 (F13) | Đáy cuboid hụt / lơ lửng khỏi mặt đất | Chưa |
| P1 | Trại → Hương | 13 | Cyclist id 26 | Bị cắt bánh trước ở mép trái ảnh, thiếu truncated = có | Chưa |
| P1 | Trại → Hương | 13 | Pedestrian id 25, 29 | Chiều cao quá lớn (2.09–2.35 m), đáy chìm sâu xuống dưới mặt đường | Chưa |
| P1 | Trại → Hương | 14–15 | Pedestrian id 37 (F14), id 49 (F15) | Đáy cuboid chìm sâu xuống mặt đất | Chưa |
| P1 | Trại → Hương | 15 | Pedestrian id 46, id 48 | id 46 bị cắt mép phải ảnh thiếu truncated = có; kiểm tra lại cao độ đáy id 48 | Chưa |
| P1 | Trại → Hương | 16 | Pedestrian id 57, 60, 61 | Bay lơ lửng trên mặt đường (id 60, 61 hụt chiều cao còn 1.20–1.43 m) | Chưa |
| P1 | Dũng → Quang | 3–7 | 59 Cuboid | Kiểm tra kỹ thuật: đủ frame, đúng Cuboid Shape, không có Track | Đạt về cấu trúc |
| P1 | Dũng → Quang | 3 | Pedestrian | 3 trường hợp chưa thống nhất điều kiện gán | Chờ đối chiếu |
| P1 | Dũng → Quang | 3 | Pedestrian, Cyclist, Car, Van | 8 khác biệt kích thước vượt 15% | Chờ xác minh |
| P1 | Dũng → Quang | 3 | Pedestrian, Cyclist | 7 khác biệt hướng vượt 15 độ | Chờ xác minh |
| P1 | Dũng → Quang | 3–7 | Toàn bộ vật thể | Chưa hoàn tất kiểm tra trực quan theo guideline | Đang kiểm tra |
| P1 | Hùng → Dũng | 0–3 | 60 Cuboid | Kiểm tra kỹ thuật: đủ 4 frame 0–3, đúng Cuboid Shape, không có Track, đã xóa hết vật x<0 phía sau camera | Đạt về cấu trúc |
| P1 | Hùng → Dũng | 0–1 | Van @(41.2, 3.3) và @(40.4, 3.2) | Khoảng cách 41.3 m (F0) và 40.5 m (F1), vượt ngưỡng 40 m trong guideline | Chờ xác minh |
| P1 | Hùng → Dũng | 3 | 6 Pedestrian lề phải và Cyclist @(26.5, 4.2) | Lệch hướng > 15 độ so với Quang (6 Pedestrian lệch ~17 độ, Cyclist lệch 23 độ) | Chờ xác minh |
| P1 | Hùng → Dũng | 3 | Pedestrian @(35.2, -4.7), Cyclist, Car, Van | Lệch kích thước > 15% so với Quang tại frame gối 3 | Chờ xác minh |
| P1 | Hùng → Dũng | 0–1 | Van | Chủ khúc đã kiểm tra lại phạm vi gán nhãn và xác nhận hai Van vẫn đủ điều kiện theo guideline | Giữ nguyên, không cần sửa |
| P1 | Hùng → Dũng | 3 | Pedestrian, Cyclist, Car, Van | Đã đối chiếu kích thước và hướng với Quang. Hai bên thống nhất giữ nguyên kết quả hiện tại | Không cần sửa |
| P1 | Dũng ↔ Quang | 3 | Các Cuboid có khác biệt hình học | Hai thành viên đã thống nhất chấp nhận sai lệch hình học còn lại | Đã thống nhất, giữ nguyên |
| P1 | Dũng → Quang | 3–7 | Toàn bộ Cuboid | Đã hoàn thành kiểm tra trực quan và đối chiếu theo guideline; không phát hiện thêm lỗi cần sửa ngoài các khác biệt đã thảo luận | Hoàn thành |
| P1 | Dũng ↔ Quang | 3 | Kích thước và hướng | Hai thành viên đã đối chiếu và thống nhất giữ nguyên nhãn hiện tại | Không cần sửa |
| P1 | Hùng → Dũng | 0–1 | Van | Đã kiểm tra lại và xác nhận vật thể nằm trong phạm vi gán nhãn hợp lệ | Không cần sửa |
| P1 | Hùng → Dũng | 3 | Pedestrian, Cyclist, Car, Van | Đã đối chiếu với Quang và thống nhất giữ nguyên hình học | Không cần sửa |
