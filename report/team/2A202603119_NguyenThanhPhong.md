# Báo cáo cá nhân — NguyenThanhPhong-2A202603119

## 1. Thông tin thành viên

- Họ tên: Nguyễn Thanh Phong
- MSSV: 2A202603119
- Email: —
- STT trong nhóm (khớp `5.json`): 5
- Khúc phụ trách (frame): 16–24
- Vai trò trong nhóm: Kiểm hướng & kích thước + Viết báo cáo nhóm

## 2. Phần việc phụ trách

- Gán và kiểm lại cuboid của khúc frame 16–24, kể cả frame gối 16 với Hân.
- Kiểm chéo khúc frame 0–3 của Việt Anh; rà hướng và kích thước ở các frame gối và trong báo cáo ghép.
- Tổng hợp báo cáo nhóm khi có kết quả ghép Phase 1 và Phase 2.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Nhóm ghi quy ước lớp và ngưỡng gán nhãn trong `QUYET_DINH.md`. Cần bổ sung kết quả hiệu chỉnh cá nhân nếu có ghi chép riêng.
- **Phase 1 (cuboid):** Bản gốc `goc/5.json` có 61 cuboid. Sau kiểm chéo, `5.json` có 63 cuboid ở frame 16–24: 8 Car, 7 Van, 9 Truck và 39 Pedestrian. Tại frame 16 đã thống nhất Car đỗ (23,5; 6,5), Van xanh (26,2; 3,9), ba người ở x≈30 và hai người ở (24,6; 8,8). Đáy Van được chỉnh về z=−0,520 m để khớp bản Hân. Việt Anh chốt giữ hai người xa x≈50 và Hân đã bổ sung vào `4.json`. Bản ghép nhóm Phase 1 có 281 cuboid, tự kiểm đạt 0 lỗi và 0 cảnh báo.
- **Kiểm chéo & sửa lỗi:** Đã gửi Việt Anh ba nhóm vấn đề trong `1.json`; bản mới và `KIEM_CHEO.md` ghi đã sửa 32 box ngoài ảnh, lớp Van ở frame 2–3, đáy và thuộc tính `truncated` của Pedestrian sát mép phải frame 3. Khi so frame gối 11 của Phú–Hân, phát hiện bảy cặp Pedestrian lệch kích thước >15%, trong đó hai cặp lệch hướng 23–25°; Phú và Hân đã đồng bộ, kiểm lại bằng `ghep.py` còn 0 khác biệt. Đối chiếu mặt sau Truck trên LiDAR f15–17 cho thấy box Phong f16 lùi 0,435 m; đã chỉnh tâm Truck f16 về x=39,31 và căn lại f17–24. Hân đã đồng bộ tâm f16 trong `4.json`; toàn bộ bốn frame gối của Phase 1 hiện có 0 khác biệt.
- **Phase 2 (tracking & `gid`):** Chưa bắt đầu trong repo. Cần `gid` tại frame 16 từ Hân/Phú trước khi tạo `p2/5.json` và bản gốc.

## 4. Bằng chứng

- Bản gốc cá nhân Phase 1: `nop_bai/p1/goc/5.json`; Phase 2 chưa tạo.
- Bản sau sửa Phase 1: `nop_bai/p1/5.json`; Phase 2 chưa tạo.
- Ghi nhận khác (nếu có): `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

Đối chiếu cả ảnh camera, hình chiếu LiDAR và tọa độ trước khi kết luận vật có nằm trong vùng gán. Khoảng cách 40 m phải tính từ xe ghi hình, không lấy trị tuyệt đối của tọa độ x trong PCD. Với vật xa hoặc bị che, cần ghi rõ mức bất định và chốt cùng người gán frame gối.
