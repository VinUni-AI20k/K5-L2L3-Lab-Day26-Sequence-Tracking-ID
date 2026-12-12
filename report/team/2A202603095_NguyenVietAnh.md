# Báo cáo cá nhân — NguyenVietAnh-2A202603095

## 1. Thông tin thành viên

- Họ tên: Nguyễn Việt Anh
- MSSV: 2A202603095
- Email: —
- STT trong nhóm (khớp `1.json`): 1
- Khúc phụ trách (frame): 0–3
- Vai trò trong nhóm: Trưởng nhóm

## 2. Phần việc phụ trách

Quản lý repo và `TEAM.md`, ghép tệp, gán khúc 0–3, cấp `gid` đầu tiên, kiểm chéo khúc 3–7.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Cùng Trần Anh Tùng ghi sáu quy ước đầu trong `QUYET_DINH.md`.
- **Phase 1 (cuboid):** Bản gốc có 86 cuboid ở frame 0–3; sau kiểm chéo còn 58 (38 Pedestrian, 10 Car, 4 Cyclist, 4 Truck, 2 Van).
- **Kiểm chéo & sửa lỗi:** Theo `KIEM_CHEO.md`: bỏ 32 box phía sau xe ghi hình, đổi Car thành Van ở frame 2–3, hạ đáy Pedestrian mép phải frame 3, đồng bộ frame gối 3; chốt ca hai người xa ở frame 16 và box Pedestrian frame 7.
- **Phase 2 (tracking & `gid`):** gộp Track và cấp `gid` 1–18 cho khúc 0–3 (bản gốc `nop_bai/p2/goc/1.json`); rà và bổ sung gid 15, 16, 17 ở frame 0–2, sửa hướng Van frame 2 và cố định kích thước Track.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`
- Bản sau sửa: `nop_bai/p1/1.json`, `nop_bai/p2/1.json`
- Ghi nhận khác (nếu có): `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

- **Làm được:** 18 `gid` đầu tiên không trùng nhau và đều nối tiếp được sang khúc sau.
- **Cần cải thiện:** bản gốc có 32 box nằm sau xe ghi hình, và sót hai người sau xe đỗ cùng chiếc Mercedes đen ở frame 0–2.
- **Bài học:** đối chiếu ảnh camera trước khi giữ một cụm điểm, vì LiDAR quét 360° còn ảnh chỉ nhìn phía trước.
