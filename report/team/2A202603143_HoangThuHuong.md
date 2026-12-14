# Báo cáo cá nhân — Hoàng Thu Hương - 2A202603143

## 1. Thông tin thành viên

- Họ tên: Hoàng Thu Hương
- MSSV: 2A202603143
- STT trong nhóm (khớp `<số>.json`): 4 (`4.json`)
- Khúc phụ trách (frame): 11–16 (frame gối đầu: 11 với STT 3 Bùi Kim Trại; frame gối cuối: 16 với STT 5 Nguyễn Trọng Hùng)
- Vai trò trong nhóm: QC (`KIEM_CHEO.md`)

## 2. Phần việc phụ trách

- Gán nhãn cuboid 3D (Phase 1) và nối Track + gán `gid` (Phase 2) trên CVAT 2.81.0 cho toàn bộ vật thể hợp lệ (nằm trong ảnh camera, cách ≤ 40 m, có ≥ 10 điểm LiDAR) trong khúc frame **11–16**.
- Kiểm chéo vòng tròn theo phân công `4 → 5`: kiểm tra khúc frame **16–24** của thành viên STT 5 (Nguyễn Trọng Hùng) ở cả Phase 1 và Phase 2, ghi nhận cụ thể vào `KIEM_CHEO.md`.
- Nhận bàn giao `gid` tại frame gối 11 từ Trại; bàn giao `gid` tại frame gối 16 cho Hùng; phối hợp người giữ sổ ID cập nhật `SO_ID.csv`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):**
  - Thực hiện gán độc lập cùng cả nhóm trên frame 0 và frame 12 để thống nhất tiêu chuẩn chọn đối tượng, cao độ đáy chạm mặt đường và ước lượng kích thước thật.
- **Phase 1 (cuboid):**
  - Hoàn thành bản gốc cá nhân `nop_bai/p1/goc/4.json` cho khúc 11–16, đặt `occlusion`, `truncated`, `uncertain` và để trống `gid`.
  - Sửa theo kiểm chéo của Trại (`3 → 4`): bổ sung `Car` góc dưới-trái và `Pedestrian` bị sót, xóa khối ma, lật hướng `yaw` 180° cho 5 `Pedestrian`, xử lý khối lơ lửng/chìm đất ở F12–16, bật `truncated`/`occlusion`/`uncertain` đúng nơi vật bị cắt mép hoặc che khuất; thống nhất không gán xe buýt (ngoài 5 lớp guideline).
  - Chốt đồng thuận frame 11 với Trại tại quyết định `#8` (`QUYET_DINH.md`) và frame 16 với Hùng tại quyết định `#9` (giữ `Car (31.4, 6.4)` của Hương tại frame gối để nối tiếp sang F22–24 ở Phase 2).
- **Kiểm chéo khúc 16–24 của Hùng (`4 → 5`):**
  - Ghi nhận và xác nhận các lỗi Phase 1 trong `KIEM_CHEO.md`: xóa các cuboid thừa không quan sát được (Car, Cyclist, cụm Pedestrian góc dưới phải ở F17–24), giữ Car phía sau Van ở F19, và ghi chú bật `Occluded (Q)` ở Phase 2 cho các Car bị che hoàn toàn trong khúc Hùng.
  - Phần kiểm chéo Phase 2 `4 → 5` sẽ cập nhật tiếp khi Hùng hoàn tất đẩy Phase 2.
- **Phase 2 (tracking & `gid`):**
  - Tạo task `P2` từ bản ghép Phase 1 đã khóa (`nhom_p1.zip`), gộp toàn bộ cuboid khúc 11–16 thành **12 `CUBOID TRACK`**, không còn `CUBOID SHAPE` lẻ trong khúc.
  - Kế thừa đúng 12 `gid` bàn giao từ Trại tại frame 11 (`1–11, 16`), đối chiếu tọa độ X/Y với `SO_ID.csv`; không cấp `gid` mới vì không có vật mới xuất hiện ở F12–F16.
  - Xử lý vật rời vùng gán bằng **Outside (`O`)** ngay frame kế sau frame cuối: `gid 11` từ F13, `gid 1` và `gid 3` từ F14, `gid 10` từ F16, `gid 4` từ F17.
  - Cập nhật `SO_ID.csv`: sửa `frame_cuoi` và bổ sung tọa độ frame cuối trong khúc; bàn giao 8 `gid` còn sống tại F16 (`2, 4, 5, 6, 7, 8, 9, 16`) cho Hùng.
  - Lưu bản gốc `nop_bai/p2/goc/4.json` trước kiểm chéo.
  - **Sửa theo kiểm chéo Phase 2 của Trại (`3 → 4`):** chọn kích thước của Trại tại frame gối F11 làm tham chiếu chung và áp cho toàn Track trong `nop_bai/p2/4.json`, giữ nguyên cao độ đáy để khối vẫn chạm mặt đường: Van `gid 4` L/W/H = 4.47/2.09/1.94 m (trước lệch dài 64 cm, rộng 30 cm); Pedestrian `gid 6` L = 0.55 m (trước 0.40 m); `gid 8` H = 1.66 m, `gid 9` H = 1.51 m, `gid 10` H = 1.59 m (trước lệch cao 19–34 cm). Ghép thử `tools/ghep.py --track` đủ 5 người: hết dòng lệch tại F11. Đã xác nhận trực quan trên CVAT thời điểm Outside của `gid 1, 3, 10, 11` là đúng. `nop_bai/p2/goc/4.json` giữ nguyên.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/4.json` (commit `12d146a`), `nop_bai/p2/goc/4.json` (commit `dde1c4c`)
- Sổ ID: `SO_ID.csv` (cập nhật `frame_cuoi` và tọa độ tới F16, commit `5f5a173`)
- Quyết định: `QUYET_DINH.md` mục `#8` (frame 11 Trại – Hương) và `#9` (frame 16 Hương – Hùng)
- Kiểm chéo: `KIEM_CHEO.md` (biên bản `3 → 4` Phase 1, dòng bàn giao `4 → 5` Phase 2, mục "Kiểm chéo Phase 2: Trại → Hương" với trạng thái đã sửa/đã xác nhận)
- Bản sau sửa Phase 2: `nop_bai/p2/4.json` (nhánh `huong/p2-fix-trai-qc`)
- Bàn giao cho Hùng: `SO_ID.csv` (8 `gid` còn sống tại F16: `2, 4, 5, 6, 7, 8, 9, 16`)

## 5. Hạn chế còn lại và bài học rút ra

- **Hạn chế:** Track `Car` gid 2 và gid 16 không có keyframe ở F13 (CVAT nội suy từ F12 và F14); các chỗ sửa kích thước được sửa trực tiếp trong `nop_bai/p2/4.json` nên task `P2` trên CVAT chưa đồng bộ, nếu xuất lại phải sửa lại 5 `gid` này; Trại chưa xác nhận lại các chỗ đã sửa.
- **Kiểm chéo Phase 2 Hùng (`4 → 5`) đã ghi vào `KIEM_CHEO.md`:** cấu trúc đạt (9 Track, điểm nối F16 không tráo ID); 4 lỗi "chờ Hùng sửa": kích thước Track dao động vượt ngưỡng, kích thước F16 lệch >15% với khúc Hương ở gid 7/8/9 và gid 2/16, chưa bật `Occluded` cho Car bị che ở F18–21, `gid 17` sát ngưỡng 40 m. Hương đã xác nhận trực quan Car bị che hoàn toàn; chưa chạy `Color by → Instance` toàn khúc.
- **Kết quả `python3 tools/kiem_tra.py --phase 2 --so-nguoi 5` (đã chạy lại sau khi sửa):** CHƯA ĐẠT — 1 lỗi, 4 cảnh báo. Lỗi duy nhất là thiếu `nop_bai/p2/nhom.json` (trưởng nhóm tạo khi ghép `--track`). Cảnh báo: 4 tệp `.zip` ngoài `cvat/` không đưa vào Git. Ghép thử `--track` còn 5 dòng lệch kích thước Pedestrian tại F16 (`gid 5–9`), giống hệt trước khi sửa, thuộc phạm vi đã chấp nhận ở quyết định `#9`. `git diff --check`: sạch.
- **Bài học rút ra:**
  1. Khi merge Track, cần tua từng frame và kiểm tra keyframe; bỏ sót keyframe ở frame giữa làm vị trí đó bị nội suy, có thể lệch khỏi vật.
  2. Điểm nối frame gối phải đối chiếu cả lớp, kích thước, hướng và `gid` với người giữ khúc trước, không chỉ đếm số khối.
  3. Vật bị che nhiều (như Car gid 16 ở F15–16, `occlusion = 2`) vẫn phải giữ Track liên tục để nối sang khúc sau; chỉ bật `Occluded (Q)` khi frame đó không còn điểm LiDAR.
