# Báo cáo cá nhân — ChuThienPhu-2A202603114

## 1. Thông tin thành viên

- Họ tên: Chu Thiên Phú
- MSSV: 2A202603114
- Email: —
- STT trong nhóm (khớp `3.json`): 3
- Khúc phụ trách (frame): 7–11
- Vai trò trong nhóm: Giữ sổ ID (SO_ID.csv)

## 2. Phần việc phụ trách

- **Hiệu chỉnh đồng thuận (frame 0 và 12):** Gán độc lập frame 0 và frame 12 trên CVAT, đối chiếu kết quả cùng nhóm để thống nhất tiêu chuẩn gán nhãn trước khi làm Phase 1.
- **Phase 1 — Gán cuboid (frame 7–11):** Gán nhãn 3D cuboid chế độ Shape cho các vật đạt điều kiện trong khúc frame 7–11, bao gồm frame gối 7 (với Trần Anh Tùng) và frame gối 11 (với Huỳnh Ngọc Gia Hân). Xuất bản gốc vào `nop_bai/p1/goc/3.json` và bản sau kiểm chéo vào `nop_bai/p1/3.json`.
- **Kiểm chéo vòng tròn:** Kiểm tra chéo khúc frame 11–16 của thành viên 4 (Huỳnh Ngọc Gia Hân) và gửi ghi nhận cho QC (`KIEM_CHEO.md`); tự sửa các lỗi thuộc khúc 7–11 trên `nop_bai/p1/3.json` và `nop_bai/p2/3.json` (giữ nguyên bản trong `goc/`).
- **Phase 2 — Tracking và giữ sổ ID (`SO_ID.csv`):** Gộp cuboid thành Track trong khúc 7–11 trên task `P2`, nhận `gid` ở frame 7 từ thành viên 2, cấp số mới nếu có vật mới xuất hiện để chuyển tiếp tại frame 11 cho thành viên 4; đồng thời quản lý và cập nhật đầy đủ `SO_ID.csv` (`gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap`) cho cả nhóm. Xuất `nop_bai/p2/goc/3.json` và `nop_bai/p2/3.json`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Tham gia gán hiệu chỉnh frame 0 (10 đối tượng) trên CVAT, đối chiếu và thống nhất với quyết định chốt hiệu chỉnh frame 0 và 12 của trưởng nhóm.
- **Phase 1 (cuboid):** Hoàn thành gán cuboid cho khúc frame 7–11 (gồm 2 frame gối 7 và 11) với tổng cộng 71 khối dạng `Shape` (`frame 7–9`: 13 khối/frame; `frame 10–11`: 16 khối/frame; gồm `Pedestrian`: 46, `Car`: 15, `Cyclist`: 5, `Truck`: 5), xuất bản gốc `nop_bai/p1/goc/3.json` và bản nộp `nop_bai/p1/3.json`.
- **Kiểm chéo & sửa lỗi:** Kiểm chéo khúc 11–16 của thành viên 4 (Huỳnh Ngọc Gia Hân) và ghi nhận thiếu `Truck` giữa đường ở các frame 11–15 vào `KIEM_CHEO.md` (`3 → 4`, Hân đã bổ sung xong). Đồng bộ `nop_bai/p1/3.json` (giữ nguyên bản gốc `nop_bai/p1/goc/3.json`) theo `QUYET_DINH.md` và hai frame gối 7, 11: đổi `Car` → `Van` cho xe ngược chiều, bỏ 2 `Pedestrian` có `x < 0` phía sau camera, đồng bộ `Truck` toàn khúc 7–11 sang `6,0 × 2,5 × 2,6`, cùng các `Pedestrian` và `Car` ở frame gối 7 và 11 (tổng sau sửa: 67 khối; `tools/ghep.py` đạt 0 chênh lệch tại frame gối 11 với `4.json`; tại frame gối 7, Pedestrian `(21,3; −9,2)` đã được bổ sung và hai bản hiện khớp hoàn toàn).
- **Phase 2 (tracking & `gid`):** rà và chốt `nop_bai/p2/3.json` cho frame 7–11 với 16 `gid`, nhận ID tại frame 7 và bàn giao tại frame 11; quản lý, đối chiếu và cập nhật `SO_ID.csv` theo bản ghép cuối.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`
- Bản sau sửa: `nop_bai/p1/3.json`, `nop_bai/p2/3.json`
- Ghi nhận khác (nếu có): `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

- **Làm được:** đồng bộ cả hai frame gối 7 và 11, không còn chênh lệch với khúc kề.
- **Cần cải thiện:** sót chiếc Mercedes đen ở frame 8–11, và `occlusion` để 0 cho mọi vật dù có vật bị che.
- **Bài học:** vật đỗ yên có ở khúc trước thì cần tìm lại ở khúc mình trước khi kết luận là không còn.
