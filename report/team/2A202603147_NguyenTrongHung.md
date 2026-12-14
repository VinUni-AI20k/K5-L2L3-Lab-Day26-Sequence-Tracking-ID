# Báo cáo cá nhân — Nguyễn Trọng Hùng — 2A202603147

## 1. Thông tin thành viên

- Họ tên: Nguyễn Trọng Hùng
- MSSV: 2A202603147
- Liên hệ: GitHub cá nhân (không công khai email cá nhân trên repo public)
- STT trong nhóm (khớp `5.json`): 5
- Khúc phụ trách (frame): 16–24 (gối với Hương ở frame 16)
- Vai trò trong nhóm: Viết báo cáo nhóm và hỗ trợ kiểm hướng/kích thước

## 2. Phần việc phụ trách

- Tham gia hiệu chỉnh độc lập 2 frame mẫu `0` và `12` để thống nhất chuẩn gán nhãn với cả nhóm.
- Phase 1: Gán cuboid 3D (chế độ `Shape`, để trống `gid`) cho khúc `16–24`; đối chiếu frame gối `16` với Hương; kiểm chéo khúc `0–3` của Dũng; hỗ trợ rà soát kích thước và hướng tại các frame gối.
- Phase 2: Nối Track và kế thừa/cấp `gid` cho khúc `16–24` từ bản chốt Phase 1; kiểm chéo Phase 2 khúc `0–3` của Dũng; cập nhật `SO_ID.csv` cho phần cuối chuỗi; tổng hợp báo cáo nhóm `report/team/group_report.md`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Gán độc lập 2 frame mẫu (`F0`: 18 vật gồm 15 Pedestrian, 3 Car; `F12`: 15 vật gồm 11 Pedestrian, 3 Car, 1 Cyclist) và gửi kết quả so sánh cùng nhóm để thống nhất tiêu chí gán vật thấy trong ảnh camera 2D, phạm vi ≤ 40 m và bỏ qua xe buýt ngoài 5 lớp.
- **Phase 1 (cuboid):**
  - Xuất bản gốc `nop_bai/p1/goc/5.json` (159 khối cho khúc `16–24`) qua PR #1 (`hung-p1`) và giữ nguyên không chỉnh sửa.
  - Sửa theo kiểm chéo của Hương và đối chiếu frame gối `16` qua các PR #13 (`hung-p1-fix`), PR #21 (`hung-p1-qc-fix`) và PR #23 (`hung-p1-side-fix`): xóa toàn bộ khối phía sau camera (`x < 0`), khối quá 40 m, cụm cuboid thừa nằm ngoài khung ảnh camera 2D (6 Pedestrian góc dưới phải, Car `15 m`, Cyclist), đổi đúng lớp `Van` cho xe `(26.1, 3.9)`, bổ sung 2 Pedestrian góc trái ở `F16–18`, xoay đồng bộ hướng 3 Pedestrian cụm `30 m`, và chỉnh phẳng cao độ đáy trên mặt Side (F16 `z_bot` trong khoảng `-0,49` đến `-0,59`, F17 `-0,15` đến `-0,29`).
  - Ghi nhận Quyết định số 9 đồng thuận frame `16` với Hương trong `QUYET_DINH.md` (PR #24) để nhóm chốt khóa Phase 1 (256 Cuboid, giảm từ 70 xuống 37 khác biệt).
- **Kiểm chéo & sửa lỗi:**
  - Phase 1: Kiểm chéo khúc `0–3` của Dũng (ghi vào `KIEM_CHEO.md` về vật `> 40 m`, hướng và kích thước tại F3); đồng thời rà soát bảng lệch kích thước (> 15%) và hướng (> 15°) cả 4 frame gối (`3, 7, 11, 16`) hỗ trợ nhóm giảm khác biệt.
  - Phase 2: Kiểm chéo khúc `0–3` của Dũng (PR #32), phát hiện thiếu file làm việc `nop_bai/p2/1.json` và biến thiên kích thước nội bộ Track; sau khi Dũng sửa ở PR #35 (`151c263`), xác nhận đạt PASS trong `KIEM_CHEO.md`.
- **Phase 2 (tracking & `gid`):**
  - Nối đủ **9 Track** cho khúc `16–24` (0 Shape lẻ): kế thừa chính xác **8 `gid`** từ Hương tại frame gối `16` (`2, 4, 5, 6, 7, 8, 9, 16`), đặt `Outside` tại F19 cho 2 Pedestrian góc trái (`gid 5, 6`), và cấp mới **`gid = 17`** cho `Car @(39.2, 6.4)` xuất hiện ở `F19–24`.
  - Cập nhật `SO_ID.csv` đủ 17 `gid` (`1–17`) với `frame_cuoi` đến 24; chạy ghép thử 5 người bằng `tools/ghep.py --track` đạt đúng **17 Track, 0 Shape sót, 0 lỗi `gid`**.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`
- Bản sau sửa: `nop_bai/p1/5.json`, `nop_bai/p2/5.json`
- Các PR/commit đã merge: PR #1 (`hung-p1`), PR #13 (`hung-p1-fix`), PR #21 (`hung-p1-qc-fix`), PR #23 (`hung-p1-side-fix`), PR #24 (`hung-f16-consensus`), PR #32 (`hung-p2-qc-dung`), và PR `hung-p2`
- Ghi nhận trên bộ sổ & báo cáo: `QUYET_DINH.md` (#9), `KIEM_CHEO.md` (P1/P2 `Hùng → Dũng`, xác nhận 11 mục `Hương → Hùng`), `SO_ID.csv` (`gid 17` và `frame_cuoi` F18/F24), `report/team/group_report.md`

## 5. Tự đánh giá và bài học rút ra

- Hoàn thành đầy đủ khúc phụ trách `16–24`, kiểm chéo hai phase cho Dũng, rà soát hình học và tổng hợp báo cáo nhóm đúng quy trình và bảo toàn bản gốc `goc/`.
- Bài học rút ra: khi gán nhãn LiDAR 3D bắt buộc phải đối chiếu liên tục với ảnh camera 2D (để tránh gán vật phía sau xe `x < 0` hoặc đã trôi ra ngoài mép ảnh) và soi đủ 3 hình chiếu đặc biệt là mặt Side để đáy khối chạm đúng mặt đường. Ở Phase 2, bàn giao `gid` tuần tự theo `SO_ID.csv` và kiểm tra bằng `tools/ghep.py --track` giúp phát hiện ngay các lỗi thiếu/trùng/đổi `gid` trước khi chốt bài.
