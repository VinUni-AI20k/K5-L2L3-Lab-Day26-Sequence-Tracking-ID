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

- **Hiệu chỉnh (frame 0 và 12):** Sổ `QUYET_DINH.md` hiện chưa được nhóm chốt nội dung; trong quá trình rà dữ liệu đã đề xuất bổ sung quy ước chung về chiều dài ước lượng cho xe `Van` (xe buýt/van phía trước chỉ thấy mặt sau trong LiDAR) để thống nhất qua các khúc nối.
- **Phase 1 (cuboid frame 7–11):** Hoàn thành bộ cuboid 3D chế độ `CUBOID SHAPE` (để trống `gid`, chưa tạo Track) gồm **72 khối** trong `nop_bai/p1/3.json` và lưu nguyên trạng bản gốc cá nhân tại `nop_bai/p1/goc/3.json` (SHA-256: `2cfa478528578a62a0b81b1acc13f88b3390b0ca68c3110604aadc3c3183ed17`):
  - Phân bố theo frame: frame 7 có **15** khối; frame 8 có **16** khối; frame 9 có **14** khối; frame 10 có **14** khối; frame 11 có **13** khối (tất cả đều trong phạm vi ≤ 40 m, nhìn thấy trong ảnh camera RGB và có ≥ 11 điểm LiDAR trên thân vật).
  - Các ca biên đã kiểm soát chặt theo `GUIDELINE.md`:
    - Xe `Car` đỗ thứ 3 lề trái (Mercedes SLK, `x≈31.65, y≈6.30`): tại frame 7 chỉ có 8–9 điểm LiDAR (< 10 điểm) nên không gán; gán đầy đủ từ frame 8 (24 điểm) đến frame 11 (72 điểm).
    - Xe `Car` đỗ thứ 4 lề trái (`x≈40.0, y≈6.15`): cách xe ghi hình 32,7–35,5 m, thấy rõ trên RGB giữa xe SLK và xe VW T4 với 36 / 17 / 16 / 12 điểm LiDAR nên gán ở frame 7–10 (`occlusion=2`); dừng ở frame 11 khi bị che chỉ còn 7 điểm (< 10).
    - Nhóm người đi bộ phía trước trên vỉa hè phải: 2 người ngoài cùng (`y≈−7.5` và `y≈−8.3`) đã ra khỏi mép phải ảnh RGB từ trước frame 7 nên không gán; 2 người kế tiếp (`y≈−6.7` và `y≈−6.1`) được đánh dấu `truncated=có` ở mép phải và dừng lần lượt sau frame 8 và frame 9 ngay khi rời khỏi ảnh RGB.
    - Người đi bộ giữa vỉa hè phải (`x≈21.4..22.6, y≈−9.15`): gán ở frame 7, 8, 10, 11 (11 / 11 / 105 / 96 điểm); tại frame 9 bị thân cây che chỉ còn 3 điểm LiDAR (< 10) nên không gán khối Phase 1 (dự kiến xử lý nội suy `Occluded` khi nối Track ở Phase 2).
- **Kiểm chéo & sửa lỗi (kiểm khúc STT 4 frame 11–16; đối chiếu frame gối 7 và 11):**
  - Kiểm tra toàn bộ 6 frame (11–16) của `nop_bai/p1/4.json` trên point cloud và RGB, ghi **9 mục phát hiện cụ thể** cho cặp `3 → 4` vào `KIEM_CHEO.md` (gồm: 2 khối `Pedestrian` ở frame 16 bị giữ nguyên tọa độ từ frame 11 chứa 0 điểm LiDAR; 1 `Pedestrian` ngược hướng 180° ở frame 16; 3 `Pedestrian` ở frame 11 nổi đáy ~22–24 cm; xe VW T4 rộng 2,14–2,22 m quá phần thân không gương; lỗi `truncated`/`occlusion` ở frame 11–16; `Pedestrian` vỉa hè trái ở frame 15 ngắn đột ngột còn 1,37 m; đề nghị rà xe SLK còn 34 điểm ở frame 16 và thống nhất chiều dài xe `Van`).
  - Đối chiếu frame gối 7 với `2.json` và frame gối 11 với `4.json` bằng `tools/ghep.py`, ghi rõ 3 mục cần xác nhận tại frame 7 vào `KIEM_CHEO.md` (2 người đi bộ đã rời khung RGB bên phải trong `2.json`, xe đỗ thứ 4 ở `x≈40.0` và 2 khối `Pedestrian` nổi đáy trong `2.json`). Chờ phản hồi xác nhận từ STT 2 và STT 4 trước khi cập nhật bản làm việc (giữ nguyên `goc/3.json`).
- **Phase 2 (tracking frame 7–11 & quản lý `SO_ID.csv`):** Đã kiểm tra `SO_ID.csv` ở thư mục gốc đúng cột tiêu đề (`gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap`). Hiện tại cả nhóm chưa chốt `nop_bai/p1/nhom.json` và chưa bắt đầu Phase 2 nên chưa tạo `nop_bai/p2/3.json` và chưa điền các dòng `gid` vào `SO_ID.csv` (tránh tự suy đoán ID trước khi STT 1 cấp ID đoạn 0–3).

## 4. Bằng chứng

- Bản gốc cá nhân Phase 1: `nop_bai/p1/goc/3.json` (72 khối, frame 7–11)
- Bản làm việc Phase 1: `nop_bai/p1/3.json` (trùng khớp byte-for-byte với `goc/3.json` trước khi nhận sửa kiểm chéo)
- Biên bản kiểm chéo & đối chiếu frame gối: `KIEM_CHEO.md` (mục `3 → 4` và đối chiếu frame gối 7, 11)
- Sổ ID đã khởi tạo đúng tiêu đề: `SO_ID.csv`
- Phiếu công việc cá nhân: `phancong/03-Derr.md`
- Phase 2 (`nop_bai/p2/3.json`, `nop_bai/p2/goc/3.json` và nội dung `SO_ID.csv`): chưa thực hiện do đang chờ nhóm chốt mốc `Phase 1`

## 5. Tự đánh giá và bài học rút ra

- Việc đối chiếu đồng thời ảnh RGB và đám điểm LiDAR trên đủ ba hình chiếu (Top, Side, Front) rất quan trọng: chỉ nhìn point cloud dễ gán nhầm các vật đã đi ra ngoài mép ảnh camera (như 2 người đi bộ bên phải ở frame 7) hoặc đặt sai thuộc tính `truncated`/`occlusion`.
- Cao độ mặt đường và mặt vỉa hè trái/phải chênh nhau (vỉa hè trái cao hơn mặt đường khoảng 8–10 cm, đồng thời mặt đường đổi độ cao rõ từ frame 14–16), nên cần kiểm tra riêng mặt đất cục bộ dưới từng vật để đáy khối không bị nổi hoặc chìm.
- Với xe có gương chiếu hậu nhô ra (như VW T4) và vật bị che một phần hoặc bị thân cây chắn LiDAR, cần tách phần thân chính khỏi điểm gương và kiểm đếm sát ngưỡng ≥ 10 điểm LiDAR để đồng nhất giữa Phase 1 và Phase 2.
