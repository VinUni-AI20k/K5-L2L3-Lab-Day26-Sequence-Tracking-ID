# Báo cáo cá nhân — Nguyễn Trường Giang — 2A202603073

## 1. Thông tin thành viên

- Họ tên: Nguyễn Trường Giang
- MSSV: 2A202603073
- Email: Không cung cấp theo thống nhất trong `TEAM.md`
- STT trong nhóm (khớp `3.json`): 3
- Khúc phụ trách (frame): 7–11 (gối frame 7 với STT 2 – Lê Tuấn Khôi; gối frame 11 với STT 4 – Phạm Đức Manh)
- Vai trò trong nhóm: Giữ sổ ID (`SO_ID.csv`), rà tính nhất quán của `gid`; kiểm chéo khúc STT 4 theo lịch vòng

## 2. Phần việc phụ trách

Phụ trách gán nhãn cuboid 3D (Phase 1) và nối Track/gán `gid` (Phase 2) cho khúc frame **7–11** theo `GUIDELINE.md`, đối chiếu hai frame gối **7** (với STT 2) và **11** (với STT 4), thực hiện kiểm chéo khúc frame **11–16** của STT 4 theo lịch vòng `3 → 4`, và điều phối/giữ sổ `SO_ID.csv` đảm bảo tính nhất quán `gid` toàn nhóm ở Phase 2.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Ghi nhận trạng thái `QUYET_DINH.md` đã chốt mốc khóa Phase 1 (`phase-1`, `PHASE1_LOCK.md`); đã nêu rõ trong biên bản đề xuất chốt chiều dài chuẩn xe `Van` và đổi nốt lớp `Truck → Car` ở frame 0–2 cho xe VW T4 (`gid=4`) trên Phase 2 để tránh lỗi `một gid có nhiều lớp`.
- **Phase 1 (cuboid frame 7–11 — đã khóa tại tag `phase-1`, giữ nguyên trạng):** Hoàn thành bộ cuboid 3D chế độ `CUBOID SHAPE` (để trống `gid`, chưa tạo Track) gồm **72 khối** trong `nop_bai/p1/3.json` và lưu nguyên trạng bản gốc cá nhân tại `nop_bai/p1/goc/3.json` (SHA-256: `2cfa478528578a62a0b81b1acc13f88b3390b0ca68c3110604aadc3c3183ed17`):
  - Phân bố theo frame: frame 7 có **15** khối; frame 8 có **16** khối; frame 9 có **14** khối; frame 10 có **14** khối; frame 11 có **13** khối (tất cả đều ≤ 40 m, nhìn thấy trên ảnh RGB và có ≥ 11 điểm LiDAR trên thân vật).
  - Xử lý chặt các ca biên: xe SLK (`x≈31.65, y≈6.30`) gán từ frame 8 (24 điểm) do frame 7 chỉ có 8–9 điểm; xe đỗ thứ 4 (`x≈40.0, y≈6.15`) gán ở frame 7–10 (36 → 12 điểm, `occlusion=2`) và dừng ở frame 11 khi còn 7 điểm; 2 người đi bộ bên phải ngoài khung RGB (`y≈−7.5`, `y≈−8.3`) không gán; người đi bộ giữa vỉa hè phải (`y≈−9.15`) dừng ở frame 9 do bị thân cây chắn chỉ còn 3 điểm LiDAR.
- **Kiểm chéo & sửa lỗi (kiểm khúc STT 4 frame 11–16; đối chiếu frame gối 7 và 11):**
  - Kiểm tra đủ 6 frame (11–16) của `nop_bai/p1/4.json` trên point cloud và RGB, ghi **9 phát hiện cụ thể** cho cặp `3 → 4` vào `KIEM_CHEO.md` (gồm: 2 khối `Pedestrian` ở frame 16 giữ nguyên tọa độ từ frame 11 chứa 0 điểm LiDAR; 1 `Pedestrian` ngược hướng 180° ở frame 16; 3 `Pedestrian` ở frame 11 nổi đáy ~22–24 cm; xe VW T4 rộng 2,14–2,22 m; lỗi `truncated`/`occlusion` ở frame 11–16; `Pedestrian` frame 15 ngắn còn 1,37 m; xe SLK còn 34 điểm ở frame 16 và chiều dài xe `Van`).
  - Đối chiếu frame gối 7 với `2.json` và frame gối 11 với `4.json` bằng `tools/ghep.py`, ghi rõ 3 mục cần xác nhận tại frame 7 vào `KIEM_CHEO.md`.
- **Phase 2 (tracking frame 7–11 & quản lý `SO_ID.csv`):**
  - Lập và điền đầy đủ sổ [SO_ID.csv](../../SO_ID.csv) gồm **18 vật thể thực (`gid` 1–18)** phủ toàn bộ chuỗi 0–24 từ `nop_bai/p1/nhom.json` đã khóa: 17 vật đầu từ frame 0 (`nguoi_cap=1`) và 1 vật mới ở khúc 3 (`gid=18`, xe hatchback tối màu đỗ thứ 4 lề trái sau SLK, `frame_dau=8, frame_cuoi=24, nguoi_cap=3`).
  - Xây dựng bộ tracking Phase 2 từ đúng `nop_bai/p1/nhom.json` đã khóa cho khúc frame **7–11**, lưu tại `nop_bai/p2/3.json` và sao lưu nguyên trạng bản gốc tại `nop_bai/p2/goc/3.json` (SHA-256: `76909cbc2a73882f2d54a350a14669c7a5994654f5b39f816a4444cbf82b2763`):
    - Gồm **16 `CUBOID TRACK`** (`gid` 1–9, 12–18) và **2 `CUBOID SHAPE` 1-frame** (`gid=10` và `gid=11` chỉ xuất hiện ở frame gối 7 trong khúc 7–11, giữ Shape kèm `gid` đúng hướng dẫn để `tools/ghep.py --track` tự nối với Track của STT 2).
    - Xử lý đúng `Occluded` cho `gid=12` (người đi bộ giữa vỉa hè phải bị thân cây che tại frame 9, nội suy khít giữa frame 8 và 10 với `occluded=true`) và đặt `Outside` tại frame đầu tiên vật rời khỏi vùng/khúc (`gid=9` ở frame 9, `gid=8` ở frame 10, `gid=18` ở frame 11, các Track còn lại ngắt sạch sau frame 11).
    - Kiểm thử ghép thử `--track` 5 thành viên bằng `tools/ghep.py` đạt **18 Track liên tục, 0 lỗi `gid` / lớp / trùng khối**.
  - Kiểm chéo Phase 2 khúc STT 4 (`3 → 4`): chờ STT 4 đẩy `nop_bai/p2/4.json` lên repo để kiểm tra và ghi biên bản bổ sung vào `KIEM_CHEO.md`.

## 4. Bằng chứng

- Bản gốc cá nhân Phase 1 (khóa tại tag `phase-1`): `nop_bai/p1/goc/3.json` (72 khối, frame 7–11)
- Bản làm việc Phase 1 (khóa tại tag `phase-1`): `nop_bai/p1/3.json`
- Bản gốc cá nhân Phase 2: `nop_bai/p2/goc/3.json` (16 Track + 2 Shape 1-frame, đủ `gid` 1–18 trong frame 7–11)
- Bản làm việc Phase 2: `nop_bai/p2/3.json` (khớp byte-for-byte với `nop_bai/p2/goc/3.json` trước khi nhận sửa kiểm chéo)
- Sổ ID toàn nhóm (18 dòng `gid` 1–18): `SO_ID.csv`
- Biên bản kiểm chéo & đối chiếu: `KIEM_CHEO.md`
- Phiếu công việc cá nhân: `phancong/03-Derr.md`

## 5. Tự đánh giá và bài học rút ra

- Đối chiếu đồng thời ảnh RGB và point cloud trên cả 3 hình chiếu (Top, Side, Front) giúp loại bỏ lỗi gán vật đã rời mép ảnh camera, tách phần gương chiếu hậu khỏi thân xe và đặt đáy khối chính xác theo từng mặt đường/vỉa hè.
- Ở Phase 2, việc lập danh mục `SO_ID.csv` thống nhất theo vật thể thực trên toàn bộ 25 frame giúp tránh đứt Track khi vật bị che tạm thời (như `gid=3` bị che ở 4–7 & 16–20, `gid=12` bị thân cây che ở frame 9, `gid=18` bị xe VW T4 che ở 11–17) và giúp các khối 1-frame ở biên (`gid=10`, `gid=11` tại frame 7) ghép khớp trơn tru qua `tools/ghep.py --track`.
- Giữ nghiêm bản gốc trong `nop_bai/p1/goc/` và `nop_bai/p2/goc/`, không chỉnh sửa `nop_bai/p1/` sau mốc khóa `phase-1`, giúp đối chiếu lịch sử và tính điểm cá nhân minh bạch.
