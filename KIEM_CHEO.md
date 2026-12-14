# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P2 – bàn giao trước kiểm chéo | Hương → Hùng | 11–16, bàn giao F16 | 12 Track, gid 1–11 và 16; F16 còn 8 vật (2, 4, 5, 6, 7, 8, 9, 16) | Đã kiểm đủ gid, không trùng, không còn Shape lẻ trong khúc; Outside đúng frame kế sau frame cuối (gid 11→F13, 1 và 3→F14, 10→F16, 4→F17); cập nhật SO_ID.csv, không cấp gid mới | Đã lưu bản gốc trước kiểm chéo (nop_bai/p2/goc/4.json); bàn giao F16 cho Hùng qua SO_ID.csv |
| P2 – cập nhật sau góp ý Dũng | Quang (chủ khúc) | 3–7 | GID 1, 3, 4 và Pedestrian 5–15 | Đã nhận backup sau sửa kích thước; biến động dài/rộng/cao trên các keyframe đang hiện đều dưới 1 cm, không còn biến động hàng chục cm như bản gốc. Giữ nguyên gid/class. | Đã cập nhật bản sau sửa; cần Dũng kiểm lại hình học, chi tiết docs/P2_QUANG_SAU_KIEM_CHEO.md |
| P2 – giải trình Outside | Quang (chủ khúc) | 4–6 | GID 10 | Quang xác nhận vật thực sự ra khỏi vùng tại F4 rồi quay lại F5–F6, nhận diện là cùng một người. | Giữ Outside tại F4, cùng Track và gid 10; giải trình theo xác nhận Quang |
| P2 – còn cần kiểm trực quan | Quang (chủ khúc) | 6 và 3–7 | GID 8, GID 2 | GID 8 F6 đã nâng tâm khoảng 70.4 cm, đáy mới -1.383 m, cao hơn F5/F7 khoảng 44 cm; GID 2 giữ box từ F3 đến F7. | Đã nhận bản chỉnh cao độ; còn cần xác nhận khớp mặt đường GID 8 và khớp vật thể GID 2, không ghi hoàn tất hai mục này |
| P2 – bàn giao trước kiểm chéo | Trại → Hương | 7–11, bàn giao F11 | 14 Track, gid 1–12, 15, 16; F11 có 12 vật | Đã kiểm khớp F7 với Quang (0 lỗi --track), đủ gid, không trùng, không còn Shape lẻ trong khúc; cập nhật SO_ID.csv (cấp mới gid 16) | Đã lưu bản gốc trước kiểm chéo (nop_bai/p2/goc/3.json); bàn giao F11 cho Hương |
| P2 – bàn giao trước kiểm chéo | Quang → Trại | 3–7, bàn giao F7 | 15 Track, gid 1–15; F7 có 12 vật | Đã kiểm cấu trúc, đủ mã, không trùng, không còn Shape lẻ trong khúc; bảng nhận F7 tại docs/P2_QUANG_BAN_GIAO_F7.md và docs/P2_QUANG_F7.csv | Đã lưu bản gốc trước kiểm chéo; chưa xác nhận kiểm chéo trực quan hoàn tất |
| P1 – cập nhật bản mới PR #12 | Quang ↔ Dũng | 3 | 15 khối mỗi bên | So với main 76ddd73: không báo thiếu/thừa hoặc khác lớp; còn 11 lệch kích thước >15%, 9 lệch hướng >15°. Các dòng kiểm trước là lịch sử của bản cũ. | Đã cập nhật tệp mới, chưa xác nhận hết khác biệt hoặc kiểm trực quan hoàn tất |
| P1 – chốt frame gối | Quang ↔ Trại | 7 | 12 khối mỗi bên | Còn 4 chênh lệch kích thước >15%; không báo thiếu/thừa, khác lớp hoặc lệch hướng. | Đã đối chiếu; Quang xác nhận hai người thống nhất giữ nguyên box, chấp nhận 4 chênh lệch kích thước và không yêu cầu sửa thêm. Xem quyết định #7 |
| P1 | Quang → Trại | 7–11 | Các vật đã kiểm | Không phát hiện lỗi qua kiểm chéo | Không cần sửa |
| P1 – đối chiếu sau ghép | Quang ↔ Trại | 7 | 12 cuboid mỗi bên trong bản hiện tại | Sau P1_Quang_v2.zip còn 5 lệch kích thước >15%; không còn khác biệt thiếu/thừa, lớp hoặc hướng theo phép so tệp. | Quang xác nhận đã sửa theo Trại và chốt giữ box v2, chấp nhận chênh lệch kích thước; chờ Dũng xác nhận khi ghép, chưa ghi hết khác biệt |
| P1 | Trại → Hương | 11 | Car góc dưới-trái, Pedestrian phía trước id 10 | Thiếu 2 vật có trong ảnh camera và đủ điểm LiDAR (Car thiếu truncated = có) | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 11 | Pedestrian id 9 | Gán thừa khối ma (trên ảnh 2D không có người) | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 11 | Cyclist id 1 | Cuboid chưa bao hết chiều dài xe đạp | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 11 | Pedestrian id 2, 3, 4, 11, 12 | Ngược hướng yaw 180 độ so với hướng di chuyển thực tế | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 11 | Pedestrian id 10 | Bị cắt mép phải ảnh, thiếu truncated = có | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 11–16 | Truck id 8, 22, 35, 45, 55, 56 | Là xe buýt (Bus) ngoài 5 lớp guideline; nhóm đã chốt không gán vật thể này, xóa khỏi 4.json | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 11–16 | Car id 6, 20, 34, 44, 53, 64 | Thiếu cờ uncertain = có và occlusion = 1 hoặc 2 do bị che khuất (id 64 cần occlusion = 2) | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 12 | Car cạnh Cyclist id 16, Pedestrian id 23 | Thiếu Car góc dưới-trái (cần truncated = có); id 23 thiếu truncated = có | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 12–13 | Pedestrian id 15 (F12), id 31 (F13) | Đáy cuboid hụt / lơ lửng khỏi mặt đất | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 13 | Cyclist id 26 | Bị cắt bánh trước ở mép trái ảnh, thiếu truncated = có | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 13 | Pedestrian id 25, 29 | Chiều cao quá lớn (2.09–2.35 m), đáy chìm sâu xuống dưới mặt đường | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 14–15 | Pedestrian id 37 (F14), id 49 (F15) | Đáy cuboid chìm sâu xuống mặt đất | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 15 | Pedestrian id 46, id 48 | id 46 bị cắt mép phải ảnh thiếu truncated = có; kiểm tra lại cao độ đáy id 48 | Đã sửa; Trại đã xác nhận |
| P1 | Trại → Hương | 16 | Pedestrian id 57, 60, 61 | Bay lơ lửng trên mặt đường (id 60, 61 hụt chiều cao còn 1.20–1.43 m) | Đã sửa; Trại đã xác nhận |
| P1 – chốt frame gối | Trại ↔ Hương | 11 | 12 khối mỗi bên | Còn 6 chênh lệch kích thước Pedestrian >15%; không còn thiếu/thừa, khác lớp hoặc lệch hướng. | Đã đối chiếu; thống nhất giữ nguyên bản hiện tại, chấp nhận 6 chênh lệch kích thước. Xem quyết định #8 |
| P1 | Dũng → Quang | 3–7 | 59 Cuboid | Kiểm tra kỹ thuật: đủ frame, đúng Cuboid Shape, không có Track | Đạt về cấu trúc |
| P1 | Dũng → Quang | 3 | Pedestrian | 3 trường hợp chưa thống nhất điều kiện gán | Chờ đối chiếu |
| P1 | Dũng → Quang | 3 | Pedestrian, Cyclist, Car, Van | 8 khác biệt kích thước vượt 15% | Chờ xác minh |
| P1 | Dũng → Quang | 3 | Pedestrian, Cyclist | 7 khác biệt hướng vượt 15 độ | Chờ xác minh |
| P1 | Dũng → Quang | 3–7 | Toàn bộ vật thể | Chưa hoàn tất kiểm tra trực quan theo guideline | Đang kiểm tra |
| P1 | Hùng → Dũng | 0–3 | 60 Cuboid | Kiểm tra kỹ thuật: đủ 4 frame 0–3, đúng Cuboid Shape, không có Track, đã xóa hết vật x<0 phía sau camera | Đạt về cấu trúc |
| P1 | Hùng → Dũng | 0–1 | Van @(41.2, 3.3) và @(40.4, 3.2) | Khoảng cách 41.3 m (F0) và 40.5 m (F1), vượt ngưỡng 40 m trong guideline | Chờ xác minh |
| P1 | Hùng → Dũng | 3 | 6 Pedestrian lề phải và Cyclist @(26.5, 4.2) | Lệch hướng > 15 độ so với Quang (6 Pedestrian lệch ~17 độ, Cyclist lệch 23 độ) | Chờ xác minh |
| P1 | Hùng → Dũng | 3 | Pedestrian @(35.2, -4.7), Cyclist, Car, Van | Lệch kích thước > 15% so với Quang tại frame gối 3 | Chờ xác minh |
| P1 | Hương → Hùng | 16 | Car id 199 | Thiếu thuộc tính `occluded`; kiểm tra trên ảnh/point cloud và bật `Occluded` nếu vật bị che hoàn toàn nhưng vẫn tiếp tục xuất hiện trong Track | Hùng đã kiểm tra; Phase 1 dùng Shape nên giữ theo thuộc tính occlusion, sẽ bật Occluded (Q) ở Phase 2; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 17 | Car id 213 | Thừa cuboid; không quan sát được vật tương ứng trong ảnh 2D, cần xác minh point cloud rồi xóa nếu không có vật hợp lệ | Hùng đã xóa box thừa; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 17 | Cyclist | Thừa cuboid; không quan sát được vật tương ứng trong ảnh 2D, cần xác minh point cloud rồi xóa nếu không có vật hợp lệ | Hùng đã xóa box thừa; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 17 | Cụm Pedestrian góc dưới phải, gồm id 206 | Thừa cuboid/cụm không có vật hợp lệ quan sát được; cần xóa sau khi xác minh ảnh 2D và point cloud | Hùng đã xóa box thừa; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 18 | Car id 229 | Thiếu thuộc tính `occluded`; kiểm tra vật bị che và bật `Occluded` nếu đúng trường hợp | Hùng đã kiểm tra; Phase 1 dùng Shape nên giữ theo thuộc tính occlusion, sẽ bật Occluded (Q) ở Phase 2; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 18 | Car id 230 | Thừa cuboid; không quan sát được vật tương ứng, cần xác minh rồi xóa nếu không có vật hợp lệ | Hùng đã xóa box thừa; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 18 | Cyclist | Thừa cuboid; không quan sát được vật tương ứng, cần xác minh rồi xóa nếu không có vật hợp lệ | Hùng đã xóa box thừa; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 18–19 | Car phía sau xe Van | Thiếu cuboid; vật xuất hiện ở cả F18 và F19 nhưng chưa được gán | Hùng đã giữ Car ở F19; F18 bị Van che nhiều nên giữ bản hiện tại; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 19 | Car và Cyclist | Thừa cuboid; cần xác minh ảnh 2D và point cloud rồi xóa các box không tương ứng vật hợp lệ | Hùng đã xóa box thừa; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 19–22 | Các Car liên quan | Thiếu thuộc tính `occluded` lặp lại từ F19 đến F22; kiểm tra từng frame và bật thuộc tính đúng nơi vật bị che hoàn toàn | Hùng đã kiểm tra; Phase 1 dùng Shape nên giữ theo thuộc tính occlusion, sẽ bật Occluded (Q) ở Phase 2; Đã xác nhận bởi Hương |
| P1 | Hương → Hùng | 18–24 | Cụm Pedestrian góc dưới phải | Lỗi thừa cuboid lặp lại; không quan sát được vật hợp lệ trong ảnh 2D, cần xác minh từng frame rồi xóa box tương ứng | Hùng đã xóa box thừa; Đã xác nhận bởi Hương |
| P1 | Hùng → Dũng | 0–1 | Van | Chủ khúc đã kiểm tra lại phạm vi gán nhãn và xác nhận hai Van vẫn đủ điều kiện theo guideline | Giữ nguyên, không cần sửa |
| P1 | Hùng → Dũng | 3 | Pedestrian, Cyclist, Car, Van | Đã đối chiếu kích thước và hướng với Quang. Hai bên thống nhất giữ nguyên kết quả hiện tại | Không cần sửa |
| P1 | Dũng ↔ Quang | 3 | Các Cuboid có khác biệt hình học | Hai thành viên đã thống nhất chấp nhận sai lệch hình học còn lại | Đã thống nhất, giữ nguyên |
| P1 | Dũng → Quang | 3–7 | Toàn bộ Cuboid | Đã hoàn thành kiểm tra trực quan và đối chiếu theo guideline; không phát hiện thêm lỗi cần sửa ngoài các khác biệt đã thảo luận | Hoàn thành |
| P1 | Dũng ↔ Quang | 3 | Kích thước và hướng | Hai thành viên đã đối chiếu và thống nhất giữ nguyên nhãn hiện tại | Không cần sửa |
| P1 | Hùng → Dũng | 0–1 | Van | Đã kiểm tra lại và xác nhận vật thể nằm trong phạm vi gán nhãn hợp lệ | Không cần sửa |
| P1 | Hùng → Dũng | 3 | Pedestrian, Cyclist, Car, Van | Đã đối chiếu với Quang và thống nhất giữ nguyên hình học | Không cần sửa |
| P2 | Hùng → Dũng | 0–3 | 15 Track (gid 1–15) | Đủ 15/15 Track, 0 Shape sót, khớp 15/15 gid và lớp với SO_ID.csv và bản Quang ở F3, 0 lệch hướng >15° | Đạt về ID và cấu trúc Track |
| P2 | Hùng → Dũng | 0–3 | nop_bai/p2/1.json | Mới có bản gốc nop_bai/p2/goc/1.json, chưa có file làm việc nop_bai/p2/1.json để ghép và chạy kiem_tra.py | Chờ Dũng bổ sung |
| P2 | Hùng → Dũng | 0–3 | gid 2 (Car), gid 3 (Cyclist), gid 6 và 9–15 (Pedestrian) | Biến thiên kích thước nội bộ Track F0–3 vượt 0.2 m (Car dài lệch 0.42 m, Cyclist cao lệch 0.35 m, Pedestrian lệch 0.21–0.45 m); gid 2 đặt Outside ở cả F4 và F5 | Chờ Dũng chỉnh/xác nhận |
| P2 | Hùng → Dũng | 3 | gid 2, 3, 4, 5, 6, 7, 8, 12 | Lệch kích thước >15% tại frame gối 3 so với bản Phase 2 đã chuẩn hóa của Quang (nop_bai/p2/2.json) | Chờ Dũng chỉnh/xác nhận |

### Xác nhận kiểm chéo Phase 2: Dũng → Quang

- Phạm vi: F3–F7, 15 Track, GID 1–15.
- GID và class được giữ nguyên.
- Kích thước Track đã được chỉnh sửa theo phản hồi QC.
- GID 8 tại F6: Đã kiểm tra trực quan, cao độ hợp lệ.
- GID 2 tại F3–F7: Cuboid phù hợp với vật thể.
- GID 10 tại F4: Chấp nhận giải trình Outside.
- Kết luận: PASS, không yêu cầu sửa thêm các mục đã kiểm.
- Người xác nhận: Nguyễn Tấn Dũng.

## Rà soát JSON Phase 2: Quang → Trại

Nguồn: main 540ee43, nop_bai/p2/3.json; ngày 14/12/2026. Chưa kiểm trực quan trên CVAT, chưa chốt PASS hình học.

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P2 | Quang → Trại | 7–11 | 14 Track | Đủ GID 1–12, 15, 16; không trùng, không Shape lẻ; khớp tập ID/class tại F7 với Quang và F11 với Hương | Đạt về cấu trúc và ID |
| P2 | Quang → Trại | 7–11 | GID 1, 2, 3, 4 | Kích thước xe chưa ổn định; nổi bật Cyclist 3 dài F7–F8 lệch 66,4 cm, Van 4 dài F7–F11 lệch 48,1 cm, Car 1 rộng F7–F10 lệch 22 cm | Chờ Trại đối chiếu CVAT và sửa/xác nhận; xem docs/P2_QUANG_KIEM_TRA_TRAI.md |
| P2 | Quang → Trại | 7–11 | Pedestrian 5–12, 15 | Chiều cao còn biến động; GID 8, 11, 12 có dài/rộng vượt 0,2 m; GID 6, 8, 11, 15 cao chênh hơn 0,2 m | Chờ chủ khúc rà từng frame theo bảng; không áp dụng dung sai bước chân cho chiều cao |
| P2 | Quang → Trại | 7–10 | GID 10 | Bắt đầu lại F10; báo cáo Trại mô tả bị cây che ở F7–9, cần xác minh với giải trình Outside khúc Quang | Chờ đối chiếu camera/point cloud; chưa tự đổi Outside/Occluded |

### Xác nhận kiểm chéo Phase 2: Hùng → Dũng

- Phạm vi: F0–F3, 15 Track, GID 1–15 (`nop_bai/p2/1.json`, cập nhật sau PR #35 commit `151c263`).
- Đã bổ sung đầy đủ `nop_bai/p2/1.json` song song bản gốc `nop_bai/p2/goc/1.json`.
- Đã chuẩn hóa kích thước Track sau phản hồi QC; khớp 15/15 GID, lớp và hướng với `SO_ID.csv` và bản Quang tại F3.
- Khi ghép thử đủ 5 thành viên bằng `tools/ghep.py --track`, toàn chuỗi 25 frame đạt 0 lỗi GID.
- Kết luận: PASS.
- Người xác nhận: Nguyễn Trọng Hùng.
## Kiểm chéo Phase 2: Trại → Hương

Nguồn: `origin/main` (`89092d7`), `nop_bai/p2/4.json` (F11–F16). Đã đối chiếu JSON và khớp nối F11 (`--track`); chờ Hương kiểm tra lại trực quan trên CVAT.

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P2 | Trại → Hương | 11–16 | 12 Track (`gid 1–11, 16`) | Đủ 12 Track, 0 Shape lẻ, không trùng/thiếu `gid`; khớp 12 `gid` tại F11 và khớp 8 `gid` (`2, 4–9, 16`) trong `SO_ID.csv` tại F16 | Đạt về cấu trúc và ID |
| P2 | Trại → Hương | 11 | Pedestrian `gid 6`, `gid 9` | Lệch kích thước >15% tại frame gối F11 (`gid 6`: 0,40 m vs 0,55 m; `gid 9`: cao 1,76 m vs 1,51 m) | Đã sửa: Hương chọn kích thước Trại tại F11 làm tham chiếu chung (gid 6 L=0.55 m; gid 9 H=1.51 m) và áp cho toàn Track. Ghép thử `--track` 5 người: hết dòng lệch F11. Chờ Trại xác nhận lại trên CVAT |
| P2 | Trại → Hương | 11–16 | Van `gid 4`, Pedestrian `gid 9, 10` | `Van gid 4` lệch dài 64,0 cm (4,47–5,11 m) và rộng 30,1 cm (2,03–2,33 m); chiều cao `gid 9` lệch 24,5 cm (1,51–1,76 m) và `gid 10` lệch 34,3 cm (1,59–1,93 m) | Đã sửa: Hương chuẩn hóa LWH cả Track theo kích thước Trại tại F11 (Van 4.47/2.09/1.94; gid 9 H=1.51; gid 10 H=1.59; thêm gid 8 H=1.66), giữ nguyên cao độ đáy. Sửa trực tiếp `nop_bai/p2/4.json`; `goc/4.json` giữ nguyên. Chờ Trại xác nhận lại trên CVAT |
| P2 | Trại → Hương | 13–16 | `gid 1, 3, 10, 11` | `gid 11` Outside F13; `gid 1` và `gid 3` Outside F14 (`gid 1` có keyframe F11–12 trước Outside F14); `gid 10` Outside F16 — cần xác minh trực quan thời điểm vật rời vùng/khuất hết trên camera | Hương đã xác nhận trực quan: Outside đúng thời điểm vật rời vùng. Không cần sửa |

## Kiểm chéo Phase 2: Hương → Hùng

Nguồn: `origin/main` (`d5a63c5`), `nop_bai/p2/5.json` (F16–F24), đối chiếu `nop_bai/p2/4.json` và `SO_ID.csv`. Cấu trúc đạt: 9 Track (gid 2, 4, 5, 6, 7, 8, 9, 16, 17), 0 Shape lẻ, không trùng/thiếu `gid`, mỗi `gid` một lớp. Điểm nối F16: 8 `gid` bàn giao nối đúng vật, đúng lớp, vị trí lệch 0.00–0.38 m, không tráo ID. Hùng đã cấp mới `gid 17` (Car, F19–24) và ghi vào `SO_ID.csv`.

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P2 | Hương → Hùng | 16–24 | 9 Track | Kích thước dao động trong cùng Track, vượt ngưỡng: `gid 4` Van dài 77 cm; `gid 2` Car rộng 58 cm; `gid 7` Ped dài 55 cm; `gid 6` Ped dài 45 cm; `gid 8` Ped dài 37 cm; `gid 9` Ped dài 37 cm; `gid 5` Ped dài 33 cm; cao vượt 0,2 m ở `gid 2, 4, 7, 8, 9, 16` (lớn nhất 36 cm). Dài/rộng Pedestrian cho phép 0,2 m; chiều cao không được nới | Chờ Hùng sửa: chọn kích thước tham chiếu mỗi Track và áp ổn định, giữ đáy chạm đường |
| P2 | Hương → Hùng | 16 | 8 `gid` nối (2, 4, 5–9, 16) | Kích thước lệch quá 15% so với khúc Hương tại F16: `gid 7, 8, 9` dài 0.99 m (Hùng) vs 0.71/0.58/0.82 m (Hương); `gid 2` rộng 2.04 vs 1.78 m; `gid 16` rộng 2.04 vs 1.87 m. `gid 4` Van lệch dài 5.11 vs 4.47 m (12.5%, dưới ngưỡng) | Chờ Hùng sửa: thống nhất kích thước tại F16 với khúc Hương; lưu ý Hùng đang dùng cùng một kích thước cho `gid 2` và `gid 16`, và cho `gid 7` và `gid 8`, cần vẽ lại theo từng vật |
| P2 | Hương → Hùng | 18–21 | `gid 16` Car, `gid 2` Car | Không có keyframe (`gid 16` F18–21, `gid 2` F22–23) và không bật `Occluded`; trước đó cả hai bên đã ghi ở P1 là "sẽ bật Occluded (Q) ở Phase 2" cho các Car bị che hoàn toàn | Chờ Hùng sửa: tua F18–F24, bật `Occluded (Q)` ở frame Car bị che hoàn toàn nhưng vẫn còn trong vùng |
| P2 | Hương → Hùng | 19 | `gid 17` Car @(39.2, 6.4) | Vật mới cách xe ghi hình ~39.7 m, sát ngưỡng 40 m; cần xác minh đủ ≥ 10 điểm LiDAR theo guideline | Chờ Hùng sửa: xác minh điểm LiDAR tại F19; nếu không đủ điều kiện thì xóa hoặc ghi quyết định vào `QUYET_DINH.md` |

Hương đã xem trực quan trên CVAT và xác nhận: các Car `gid 2` và `gid 16` thực tế bị che hoàn toàn ở các frame không có keyframe, `gid 17` cần kiểm tra lại điểm LiDAR. Chưa chạy `Color by → Instance` toàn khúc.
## Đồng bộ LWH F3 theo yêu cầu Quang — bản sau PR #35

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P2 | Dũng ↔ Quang | 3–7 | GID 2, 3, 4, 5, 6, 7, 8, 12 | Quang yêu cầu lấy LWH F3 của Dũng tại nop_bai/p2/1.json (151c263) làm tham chiếu | Đã áp dụng cùng LWH cho mọi keyframe của 8 Track, kể cả Outside; 0 chênh LWH tại F3 so với nguồn; giữ đáy từng frame bằng điều chỉnh Z, giữ GID/class/yaw và các trạng thái |
| P2 | Quang → Trại | 7 | 8 GID vừa đồng bộ | Kích thước bàn giao F7 đã đổi so với bản Trại hiện tại | Đã cập nhật docs/P2_QUANG_F7.csv và docs/P2_QUANG_BAN_GIAO_F7.md; chờ Trại kiểm CVAT, cập nhật 3.json và đối chiếu tiếp F11 với Hương; chưa xác nhận hai khúc đã khớp |

Đây là đồng bộ số liệu theo lựa chọn trực tiếp của Quang, không phải kết luận kiểm trực quan mới. Xác nhận PASS của Dũng ở phần lịch sử áp dụng bản trước lần đổi LWH này. Không sửa P1, SO_ID.csv hay bất kỳ JSON gốc nào.

Trạng thái bàn giao: Đã đồng bộ kích thước 8 GID theo Dũng, giữ nguyên đáy Cuboid và bàn giao F7 cho Trại. Nội dung nhận bàn giao đã đăng trên PR #36; chờ Trại xác nhận và thực hiện khúc tiếp theo.

## Cập nhật sau sửa Phase 2 của Trại (7–11) & bàn giao lại F11 cho Hương

Nguồn: `nop_bai/p2/3.json` (bản Trại tự chỉnh trên CVAT và xuất lại; giữ nguyên `nop_bai/p2/goc/3.json` và Phase 1), đối chiếu `nop_bai/p2/2.json` (`F7`) và `nop_bai/p2/4.json` (`F11`, sau PR `#41`).

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề / Kết quả đối chiếu | Trạng thái |
|---|---|---|---|---|---|
| P2 | Quang ↔ Trại | 7–11 | `gid 1, 2, 4, 6, 11, 12` | Đã chỉnh tay trên CVAT chuẩn hóa kích thước Track: `gid 2` (`4.114 × 2.110 × 1.561`) và `gid 4` (`4.363 × 2.092 × 1.857`) tại F7 **hết lệch >15%** với Quang; `gid 1, 6, 11, 12` giảm biến động nội bộ (`gid 1` `dW=0.079`, `gid 6` `dH=0.003`, `gid 11` `dL/W/H=0.147/0.094/0.064`, `gid 12` `dL/W/H=0.002/0.003/0.021`). | Đã cập nhật `nop_bai/p2/3.json` |
| P2 | Quang ↔ Trại | 7–11 | `gid 3, 5, 6, 7, 8, 9, 11, 12, 15` | Còn 9 cảnh báo lệch >15% tại F7 so với Quang (tuy nhiên phía Trại ôm sát point cloud hơn, chi tiết số đo từng GID ghi tại quyết định `#12` trong `QUYET_DINH.md`). Lưu ý thêm trong `3.json`: `gid 8` ở F10 còn `L=0.804 m` (`dL=0.219 m`), `gid 15` ở F9 `H=1.598 m`, `gid 3` F11 `L=1.619 m` vs F7–10 `1.450 m`. | Ghi nhận đồng thuận theo chốt của Dũng & Quang (`QUYET_DINH.md` `#12`) |
| P2 | Trại → Hương | 11 | 12 Track bàn giao (`gid 1–11, 16`) | Chạy `ghep.py --track` với bản `4.json` mới nhất của Hương: hết cảnh báo tại `gid 6, 9` ở F11; chỉ còn **2 cảnh báo >15% tại F11**: `gid 2` Car (`4.110 × 2.110 × 1.560` vs `3.714 × 1.783 × 1.576`) và `gid 3` Cyclist (`1.619 × 0.700 × 1.630` vs `2.052 × 0.700 × 1.641`). | Bàn giao bảng LWH F11 bên dưới để Hương đồng bộ |

Bảng LWH tại **F11** bàn giao cho Hương (`3.json` sau sửa):
- `gid 1` (`Car`): `3.530 × 1.700 × 1.374 m`
- `gid 2` (`Car`): `4.110 × 2.110 × 1.560 m` *(cần Hương đồng bộ)*
- `gid 3` (`Cyclist`): `1.619 × 0.700 × 1.630 m` *(cần Hương đồng bộ; nhóm đối chiếu chung với Dũng/Quang F0–F13)*
- `gid 4` (`Van`): `4.467 × 2.090 × 1.944 m` *(đã khớp)*
- `gid 5` (`Pedestrian`): `0.580 × 0.602 × 1.702 m`
- `gid 6` (`Pedestrian`): `0.550 × 0.531 × 1.710 m`
- `gid 7` (`Pedestrian`): `0.705 × 0.651 × 1.683 m` *(đã khớp)*
- `gid 8` (`Pedestrian`): `0.585 × 0.497 × 1.700 m`
- `gid 9` (`Pedestrian`): `0.820 × 0.634 × 1.512 m` *(đã khớp)*
- `gid 10` (`Pedestrian`): `0.571 × 0.509 × 1.588 m` *(đã khớp)*
- `gid 11` (`Pedestrian`): `0.680 × 0.694 × 1.864 m`
- `gid 16` (`Car`): `3.650 × 1.867 × 1.500 m`
