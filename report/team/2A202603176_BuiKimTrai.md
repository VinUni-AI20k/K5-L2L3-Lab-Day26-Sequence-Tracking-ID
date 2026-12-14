# Báo cáo cá nhân — Bùi Kim Trại - 2A202603176

## 1. Thông tin thành viên

- Họ tên: Bùi Kim Trại
- MSSV: 2A202603176
- Email: GitHub `@KtraiVla` (ẩn email cá nhân trên repo công khai theo `RULES.md`)
- STT trong nhóm (khớp `<số>.json`): 3 (`3.json`)
- Khúc phụ trách (frame): 7–11 (frame gối đầu: 7 với STT 2 Ngô Thị Minh Quang; frame gối cuối: 11 với STT 4 Hoàng Thu Hương)
- Vai trò trong nhóm: Giữ sổ ID (`SO_ID.csv`)

## 2. Phần việc phụ trách

- Gán nhãn cuboid 3D (Phase 1) và nối Track + gán `gid` (Phase 2) trên CVAT 2.81.0 cho toàn bộ các vật thể hợp lệ (nằm trong ảnh camera, cách ≤ 40 m, có ≥ 10 điểm LiDAR) trong khúc frame **7–11**.
- Kiểm chéo vòng tròn theo phân công `3 → 4`: kiểm tra khúc frame **11–16** của thành viên STT 4 (Hoàng Thu Hương) ở cả Phase 1 và Phase 2, ghi nhận cụ thể vào `KIEM_CHEO.md`.
- Giữ và cập nhật sổ **`SO_ID.csv`**: thu thập, kiểm tra tính duy nhất của `gid`, theo dõi vòng đời xuất hiện/rời vùng/tái xuất hiện của từng vật qua các khúc và bàn giao danh sách `gid` tại frame gối 11 cho thành viên STT 4.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):**
  - Thực hiện gán độc lập trên frame 0 (`16` khối) và frame 12 (`12` khối) cùng cả nhóm để thống nhất tiêu chuẩn chọn đối tượng, cao độ đáy chạm mặt đường và ước lượng kích thước thực.
- **Phase 1 (cuboid):**
  - Hoàn thành bản gốc cá nhân `nop_bai/p1/goc/3.json` (`87` shapes tổng, trong đó khúc chính 7–11 gồm `59` shapes trên 5 frame, đặt đúng `occlusion`, `truncated`, `uncertain` và để trống `gid`).
  - Đối chiếu lại bằng LiDAR tại frame 7 cho các ca dễ co giãn kích thước (nhận biết các hộp bị quét thưa ở khoảng cách xa ~34 m như `#18`, `#19` để điều chỉnh theo kích thước thật thay vì co theo đám điểm, đồng thời đối chiếu `#21` và `Van #27` đúng với đám điểm thực tế).
- **Kiểm chéo & sửa lỗi:**
  - **Nhận kiểm chéo & xử lý bất đồng:** Phối hợp cùng Quang (`STT 2`) đối chiếu frame 7 (thống nhất giữ bản tham chiếu theo quyết định `#7` trong `QUYET_DINH.md`); chỉnh sửa hoàn thiện tại frame 7 và frame 11 vào `nop_bai/p1/3.json` (`89` shapes, bổ sung 2 `Pedestrian` tại `(23.70, 7.99)` và `(23.67, 8.61)`, bật `truncated = có` cho `Car (15.75, 6.05)`, điều chỉnh chiều cao `Car (31.61, 6.26)` và chiều dài `Pedestrian (15.77, -5.16)`), giữ nguyên bản gốc `nop_bai/p1/goc/3.json`.
  - **Kiểm chéo khúc 11–16 của Hương (`3 → 4`):** Ghi nhận 14 nhóm lỗi vào `KIEM_CHEO.md` (gồm sót `Car` góc dưới-trái F11–12 và `Pedestrian` F11, khối ma `Pedestrian` ở F11, 5 `Pedestrian` ngược hướng `yaw` ở F11, các ca lơ lửng/chìm đất ở F12–16, thiếu cờ `truncated`/`occlusion`/`uncertain`, và ca xe buýt trắng-đỏ ngoài 5 lớp guideline). Sau khi nhóm thống nhất không gán xe buýt và Hương cập nhật `4.json`, đã kiểm tra lại và chốt đồng thuận frame 11 tại quyết định `#8` trong `QUYET_DINH.md`.
- **Phase 2 (tracking & `gid`):**
  - Tạo task `P2` từ bản ghép Phase 1 đã khóa của nhóm (`nhom_p1.zip`), gộp toàn bộ cuboid khúc 7–11 thành **14 `CUBOID TRACK`** (0 Shape lẻ sót lại) và chuẩn hóa kích thước ổn định dọc từng Track trên các frame 8–11.
  - Kế thừa đúng 12 `gid` bàn giao từ Quang tại frame 7 (`1–9, 11, 12, 15`), xử lý chính xác 2 người đi bộ rời khỏi vùng quan sát bằng nút **Outside (`O`)** (`gid = 12` từ F9; `gid = 15` từ F10), nối lại đúng **`gid = 10`** cho người đi bộ áo trắng tái xuất hiện ở F10–11 sau khi bị cây che khuất trong F7–9, và cấp mới **`gid = 16`** cho chiếc `Car (31.56, 6.38)` xuất hiện từ F8–11.
  - Cập nhật `SO_ID.csv` đến F11 (16 dòng `gid 1–16`), kiểm tra khớp nối `tools/ghep.py --track` tại frame 7 với bài Quang (`2.json`) đạt `0` lỗi, lưu bản gốc `nop_bai/p2/goc/3.json` và bàn giao 12 `gid` tại frame 11 (`1–11, 16`) cho Hương.
  - **Kiểm chéo Phase 2 khúc 11–16 của Hương (`3 → 4`):** Đối chiếu `nop_bai/p2/4.json` xác nhận đạt 12/12 Track (`gid 1–11, 16`), 0 Shape lẻ, khớp tập `gid` F11 và F16 (`SO_ID.csv`); đã ghi nhận vào `KIEM_CHEO.md` các điểm cần Hương kiểm tra lại gồm 2 lệch kích thước tại F11 (`gid 6, 9`), biến động kích thước của `Van gid 4` và chiều cao `gid 9, 10`, cùng xác minh trực quan `Outside` ở `gid 1, 3, 10, 11`.
  - **Cập nhật sau phản hồi & đồng thuận cuối:** Tiếp nhận phản hồi kiểm chéo từ Quang (`docs/P2_QUANG_KIEM_TRA_TRAI.md`), giữ nguyên `nop_bai/p2/goc/3.json`, tự chỉnh sửa chuẩn hóa các Track trên CVAT vào `nop_bai/p2/3.json` (`gid 2` Car và `gid 4` Van hết lệch >15% với Quang tại F7; `gid 1, 3, 6, 11, 12` ổn định lại kích thước dọc Track). Sau khi nhóm trưởng và Quang xác nhận nguyên tắc ưu tiên độ khớp point cloud thực tế, đã ghi nhận 9 chênh lệch kích thước còn lại tại F7 vào quyết định `#12` (`QUYET_DINH.md`), cập nhật `KIEM_CHEO.md` và bàn giao lại bảng `LWH` tại F11 (đặc biệt `gid 2` và `gid 3`) cho Hương đồng bộ khúc tiếp theo; `SO_ID.csv` toàn nhóm đã nối đủ 17 `gid` từ F0 tới F24.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json` (commit `da17ab6`), `nop_bai/p2/goc/3.json` (commit `a38a4dd`)
- Bản sau sửa: `nop_bai/p1/3.json` (commit `d9a1a67`, PR `#11`), `nop_bai/p2/3.json` (bản chuẩn hóa sau đối chiếu, giữ nguyên `nop_bai/p2/goc/3.json`)
- Ghi nhận khác: `QUYET_DINH.md` (mục `#7`, `#8` và `#12`, PR `#17`, `#20` và bản cập nhật Phase 2), `KIEM_CHEO.md` (biên bản `3 → 4` Phase 1, bàn giao Phase 2, kiểm chéo `3 → 4` và biên bản bàn giao lại F11), `SO_ID.csv` (đủ `gid 1–17` tới F24)

## 5. Tự đánh giá và bài học rút ra

- **Tự đánh giá:** Hoàn thành đầy đủ trách nhiệm cả ở Phase 1, Phase 2, kiểm chéo kỹ lưỡng khúc 11–16 của thành viên kế tiếp và giữ đúng quy tắc không sửa bản gốc trong `goc/`.
- **Bài học rút ra:**
  1. Khi vật ở xa (~34 m) chỉ còn ít điểm LiDAR, tuyệt đối không co nhỏ kích thước cuboid theo đám điểm mà phải giữ theo kích thước thật từ frame thấy rõ nhất để không sai chuẩn Phase 1 và giữ được độ ổn định kích thước Track ở Phase 2.
  2. Khi tiếp nhận vật ở khúc giữa của Phase 2, phải đối chiếu kỹ lịch sử `SO_ID.csv` từ các frame đầu (như trường hợp `gid = 10` bị che khuất ở F7–9 rồi hiện lại ở F10) để tránh cấp nhầm `gid` mới làm đứt chuỗi Track của nhóm.
  3. Cần quy ước dứt khoát và ghi ngay vào `QUYET_DINH.md` các đối tượng ngoại lệ ngoài 5 lớp guideline (như xe buýt) trước khi ghép để tránh bất đồng giữa các khúc.
