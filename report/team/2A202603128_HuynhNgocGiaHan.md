# Báo cáo cá nhân — HuynhNgocGiaHan-2A202603128

## 1. Thông tin thành viên

- Họ tên: Huỳnh Ngọc Gia Hân
- MSSV: 2A202603128
- Email: —
- STT trong nhóm (khớp `4.json`): 4
- Khúc phụ trách (frame): 11–16
- Vai trò trong nhóm: QC (KIEM_CHEO.md)

## 2. Phần việc phụ trách

Tổng hợp `KIEM_CHEO.md`, gán khúc 11–16 (gối frame 11 và 16), kiểm chéo khúc 16–24 của Nguyễn Thanh Phong.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Repo không có ghi chép riêng về kết quả hiệu chỉnh của Hân.
- **Phase 1 (cuboid):** Bản gốc có 61 cuboid ở frame 11–16; sau kiểm chéo có 63 (39 Pedestrian, 9 Car, 6 Van, 6 Truck, 3 Cyclist).
- **Kiểm chéo & sửa lỗi:** Theo `KIEM_CHEO.md`: kiểm khúc của Phong (cặp 4 → 5) về lớp Car/Van, đáy Van và tâm Truck; trong `4.json` bổ sung Truck frame 11–15, hai người xa và đồng bộ tâm Truck ở frame 16.
- **Phase 2 (tracking & `gid`):** rà và chốt `nop_bai/p2/4.json` cho frame 11–16 với 16 `gid`; kiểm tra frame gối 11 và 16, hướng gid 7, occlusion và tính liên tục của gid 15–18 trước khi lưu bản trong `goc/`.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`
- Bản sau sửa: `nop_bai/p1/4.json`, `nop_bai/p2/4.json`
- Ghi nhận khác (nếu có): `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

- **Làm được:** biên bản kiểm chéo ghi rõ frame, tọa độ và số điểm LiDAR, nên người khác kiểm lại được.
- **Cần cải thiện:** bản gốc thiếu Truck ở cả khúc 11–16; Car gid 7 ở frame 12 bị ngược hướng khoảng 180°.
- **Bài học:** tua nhanh cả khúc sau khi gán để phát hiện vật lớn bị sót và hướng bị lật giữa hai frame.
