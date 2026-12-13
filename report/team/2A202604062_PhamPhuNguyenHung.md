# Báo cáo cá nhân — Phạm Phú Nguyễn Hưng-2A202604062

## 1. Thông tin thành viên

- Họ tên: Phạm Phú Nguyễn Hưng
- MSSV: 2A202604062
- Email: 87779412+hungpixi@users.noreply.github.com
- STT trong nhóm (khớp `5.json`): 5
- Khúc phụ trách (frame): 16–24
- Vai trò trong nhóm: Kiểm hướng và kích thước + Viết báo cáo

## 2. Phần việc phụ trách

Gán cuboid (Phase 1) và gộp Track kèm `gid` (Phase 2) trong khúc frame 16–24; vai trò: Kiểm hướng và kích thước + Viết báo cáo. Chi tiết phân công xem `TEAM.md`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12) & chốt quy ước:** Tổng hợp các điểm chốt của nhóm vào `QUYET_DINH.md` (gán xe buýt `gid=8` thành `Truck`, giữ liên tục vật vượt 40 m khi còn đủ điểm LiDAR/ảnh camera, giữ `gid=9` thống nhất 5 khúc và ngưỡng khớp frame gối).
- **Phase 1 (cuboid):** Hoàn thành 75 cuboid trong khúc 16–24 (`nop_bai/p1/5.json`; bản gốc trước sửa là 56 cuboid tại `nop_bai/p1/goc/5.json`), sau khi tự rà soát lại dữ liệu LiDAR và ảnh camera trên CVAT:
  - Thêm 2 người đi bộ đi cùng `gid=9` trên vỉa hè bên phải ở f17–24 (`gid=21`, `gid=22`).
  - Thêm xe đỗ màu tối tại `(38,2; 6,4)` ở f19–24 (`gid=23`) và kéo `gid=20` về sớm f17–20 (`occluded=True`).
  - Sửa `gid=14` ở f22–23 tăng tiến đều theo LiDAR (`x=20,32` → `19,47 m`, hết giật lùi), hạ cao độ đáy `gid=15` chạm đất ở f17–19, nối `gid=16` thành Track liên tục f17–18, và xóa `gid=19` do xác minh LiDAR là cột đứng yên cao 2,5–2,6 m tại `(52,3; -8,9)`.
- **Kiểm hướng, kích thước & kiểm chéo:**
  - Rà soát độ lệch kích thước và hướng tại toàn bộ 4 frame gối (`3`, `7`, `11`, `16`) giữa 5 cặp khúc kề nhau: khớp 100% vật (14/14, 11/11, 10/10, 7/7), lệch tâm `0,000 m`, lệch kích thước `0,0%` (≤ 15%), lệch hướng `0,0°` (≤ 15°).
  - Tiếp nhận 10 mục kiểm chéo từ STT 4 (Long) đối với khúc 16–24 trong `KIEM_CHEO.md` và hoàn tất sửa các điểm thuộc khúc 16–24.
  - Thực hiện kiểm chéo khúc 0–3 của STT 1 (Hùng) ở cả Phase 1 và Phase 2, ghi nhận 4 mục vào `KIEM_CHEO.md`.
  - Tổng hợp báo cáo nhóm `report/team/group_report.md` và cập nhật `SO_ID.csv`, `QUYET_DINH.md`.
- **Phase 2 (tracking & `gid`):** Hoàn thành 12 Track (`gid`: 4, 5, 8, 9, 14, 15, 16, 18, 20, 21, 22, 23) trong khúc 16–24 (`nop_bai/p2/5.json`; bản gốc `nop_bai/p2/goc/5.json` có 9 Track + 1 shape), khớp 0 dòng lệch trong `khac_biet_p2.csv`.

- **Ghi chú chuyển tiếp cho các khúc khác (ngoài phạm vi 16–24):**
  - `gid=4` và `gid=5` (f0–18, khúc Hùng/Thịnh/Việt/Long): hướng `gid=4` ngược 180° và đè mép ~0,5 m.
  - `gid=2` (f5, khúc Thịnh) và `gid=15` (f6–9, khúc Thịnh/Việt): đáy hộp lệch mặt đất.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`
- Bản sau sửa: `nop_bai/p1/5.json`, `nop_bai/p2/5.json`
- Ghi nhận khác: `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`, `report/team/group_report.md`

## 5. Tự đánh giá và bài học rút ra

- Việc kiểm tra chéo kích thước và hướng tại các frame gối (`3`, `7`, `11`, `16`) bằng số đo trực tiếp giúp phát hiện nhanh lệch kích thước/góc quay trước khi chạy `tools/ghep.py`, tránh phát sinh lỗi nối Track ở Phase 2.
- Đối với các đối tượng di chuyển ra ngoài ngưỡng 40 m (`gid=8`, `gid=19`) hoặc bị che khuất hoàn toàn rồi tái xuất hiện (`gid=16` tại frame 18), cần thống nhất quy ước ngay trong `QUYET_DINH.md` để cả nhóm không bị lệch `gid` hoặc cắt đứt Track khi ghép.
- Đối chiếu đồng thời ảnh camera với cụm điểm LiDAR giúp phát hiện sớm các ca khó như cụm 3 người đi bộ gộp chung (`gid=9`) hoặc hướng xe đỗ (`gid=4`) để rút kinh nghiệm cho các bài gán nhãn 3D tiếp theo.
