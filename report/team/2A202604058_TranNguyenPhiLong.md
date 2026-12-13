# Báo cáo cá nhân — TranNguyenPhiLong-2A202604058

## 1. Thông tin thành viên

- Họ tên: Trần Nguyễn Phi Long
- MSSV: `2A202604058`
- Email: `167805376+CybevisKeishaa@users.noreply.github.com`
- STT trong nhóm (khớp `<số>.json`): 4 (`4.json`)
- Khúc phụ trách (frame): 11–16 (frame gối đầu: 11 với STT 3 Việt; frame gối cuối: 16 với STT 5 Hưng)
- Vai trò trong nhóm: QC (giữ `KIEM_CHEO.md`, kiểm chéo khúc STT 5 Hưng — frame 16–24)

## 2. Phần việc phụ trách

- Gán nhãn độc lập cuboid 3D (Phase 1) cho toàn bộ các đối tượng thuộc 5 lớp (`Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`) trên khúc frame 11–16, xuất bản gốc lưu tại `nop_bai/p1/goc/4.json` và bản hoàn thiện tại `nop_bai/p1/4.json`.
- Gộp Track và gắn mã định danh chung `gid` (Phase 2) xuyên suốt khúc frame 11–16 theo `SO_ID.csv`, xuất bản gốc lưu tại `nop_bai/p2/goc/4.json` và bản hoàn thiện tại `nop_bai/p2/4.json`.
- Đảm nhiệm vai trò QC: kiểm chéo khúc 16–24 của STT 5 (Hưng) ở cả Phase 1 và Phase 2, lập và duy trì biên bản `KIEM_CHEO.md`, theo dõi trạng thái sửa lỗi và đối chiếu hai frame gối 11 và 16.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Tham gia gán độc lập frame 0 và frame 12 (frame 12 nằm trực tiếp trong khúc phụ trách 11–16), đối chiếu số vật, phân lớp, hướng mũi khối và kích thước tham khảo với các thành viên để thống nhất tiêu chí xử lý vật bị che khuất một phần và vật ở gần ranh giới 40 m.
- **Phase 1 (cuboid):** Hoàn thành 51 cuboid trên 6 frame (11–16), phân bố theo lớp: 20 `Car`, 21 `Pedestrian`, 6 `Truck`, 4 `Cyclist` (frame 11: 10 khối; frame 12: 10 khối; frame 13: 8 khối; frame 14: 8 khối; frame 15: 8 khối; frame 16: 7 khối). Toàn bộ thuộc tính `occlusion`, `truncated`, `uncertain` được điền đầy đủ và để trống `gid` đúng quy định Phase 1.
- **Kiểm chéo & sửa lỗi:**
  - Đối chiếu frame gối 11 với STT 3 (Việt): khớp 10/10 vật, độ lệch tâm 0,00 m, lệch kích thước 0,0%, lệch hướng 0,0°.
  - Đối chiếu frame gối 16 với STT 5 (Hưng): khớp 7/7 vật, độ lệch tâm 0,00 m, lệch kích thước 0,0%, lệch hướng 0,0°.
  - Kiểm chéo khúc 16–24 của STT 5 (Hưng) và ghi nhận 10 mục rà soát cụ thể trong `KIEM_CHEO.md` (tập trung vào vật vượt ngưỡng 40 m như `gid=8`, `gid=19`, biến thiên chiều cao Track của `gid=18`, `gid=19`, trường hợp tái xuất hiện 1 frame của `gid=16` tại frame 18 và cờ `Outside` ở các frame 19, 20, 21, 24).
- **Phase 2 (tracking & `gid`):** Gộp thành công 11 Track trên khúc 11–16 (`gid`: 4, 5, 6, 7, 8, 9, 14, 15, 16, 17, 18), gồm 4 `Car`, 5 `Pedestrian`, 1 `Truck`, 1 `Cyclist`. Nhận đầy đủ 10 `gid` nối tiếp từ khúc 3 ở frame 11, cấp mới `gid=18` (Pedestrian xuất hiện từ frame 15) và bàn giao 7 `gid` liên tục sang khúc 5 ở frame 16. Đánh dấu `Outside` chính xác cho các vật rời vùng trong khúc (`gid=6` và `gid=17` tại frame 13; `gid=7` tại frame 15; `gid=16` tại frame 16). Kích thước các Track phương tiện (`Car`, `Truck`, `Cyclist`) ổn định tuyệt đối (`d_var = 0,00 m`).

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`
- Bản sau sửa: `nop_bai/p1/4.json`, `nop_bai/p2/4.json`
- Ghi nhận khác: `KIEM_CHEO.md`, `TEAM.md`

## 5. Tự đánh giá và bài học rút ra

- Việc kiểm tra đồng thời trên 3 hình chiếu (Top, Side, Front) kết hợp đối chiếu ảnh camera giúp hạn chế đáng kể lỗi đáy khối lơ lửng hoặc ăn xuống mặt đường, đặc biệt với các đối tượng nhỏ như `Pedestrian` và `Cyclist` ở cự ly 30–40 m.
- Trong Phase 2, duy trì kích thước cố định cho Track phương tiện và kiểm tra lại bằng chế độ `Color by -> Instance` cùng script ghép `tools/ghep.py --track` giúp phát hiện nhanh các lỗi vỡ Track hoặc lệch `gid` tại frame gối (frame 11 và 16).
- Với vai trò QC, ghi nhận lỗi kèm tọa độ, `gid` và frame cụ thể trong `KIEM_CHEO.md` giúp chủ khúc định vị và đối chiếu nhanh hơn thay vì mô tả chung chung.
