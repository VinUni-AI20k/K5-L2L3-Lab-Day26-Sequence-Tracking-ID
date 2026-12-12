# Báo cáo cá nhân — Phạm Tiến Phát (2A202603063)

## 1. Thông tin thành viên

- Họ tên: Phạm Tiến Phát
- MSSV: `2A202603063`
- Email: `s7phatnm@gmail.com`
- STT trong nhóm: 5
- Khúc phụ trách: frame 12–17 (gồm cả hai đầu)
- Vai trò: Kiểm hướng và kích thước

## 2. Phần việc phụ trách

Rà hướng và kích thước cuboid tại các frame gối 3, 6, 9, 12 và 17, đồng thời đối chiếu `khac_biet_p1.csv` và `khac_biet_p2.csv`. Ghi nhận sai lệch vượt 15° về hướng hoặc 15% về kích thước và kiểm tra lại sau khi chủ khúc sửa.

## 3. Công việc được giao theo từng phase

- **Hiệu chỉnh:** Gán độc lập frame 0 và 12, sau đó so số lượng vật, lớp, hướng và kích thước với cả nhóm.
- **Phase 1:** Gán cuboid ở chế độ Shape cho frame 12–17. Xuất `nop_bai/p1/5.json` và lưu bản gốc trước kiểm chéo.
- **Kiểm chéo:** Kiểm khúc 17–24 của Lê Việt Long (STT 6) ở cả hai phase. Đối chiếu tại frame gối 12 và 17 với người phụ trách khúc liền kề, ghi lỗi vào `KIEM_CHEO.md` và sửa các lỗi trong khúc của mình.
- **Phase 2:** Gộp cuboid của cùng vật thành Track, gán `gid` nhất quán và tua kiểm tra bằng **Color by → Instance**. Nhận `gid` từ Lương Đức Mạnh tại frame 12, ghi `gid` mới vào sổ và bàn giao `gid` tại frame 17 cho Long. Xuất `nop_bai/p2/5.json` và lưu bản gốc trước kiểm chéo.

## 4. Bằng chứng cần nộp

- Bản gốc cá nhân: `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`
- Bản sau kiểm chéo: `nop_bai/p1/5.json`, `nop_bai/p2/5.json`
- Sản phẩm theo vai trò: Các mục kiểm hướng và kích thước trong `KIEM_CHEO.md`.

## 5. Kết quả thực tế và tự đánh giá

- Công việc đã hoàn thành:
  - Hoàn thành gán cuboid 3D Phase 1 cho khúc được giao (frame `12–17`, gồm cả hai frame gối `12` và `17`) và xuất đủ `nop_bai/p1/5.json` cùng bản gốc `nop_bai/p1/goc/5.json` (70 cuboid trên 15 đối tượng: 3 `Car`, 1 `Van`, 1 `Truck`, 1 `Cyclist`, 9 `Pedestrian`; 0 vi phạm điều kiện `≤ 40 m` và `≥ 10` điểm LiDAR; kích thước nhất quán theo từng vật và đáy bám mặt đường).
  - Đã chuẩn bị sẵn bộ Track Phase 2 cho khúc `12–17` (chỉ cần nhận `gid` bàn giao từ Lương Đức Mạnh tại frame `12`, cấp tiếp `gid` mới vào `SO_ID.csv` và bàn giao lại cho Lê Việt Long tại frame `17` là xuất được `nop_bai/p2/5.json` và `nop_bai/p2/goc/5.json`).
  - Sẵn sàng rà lệch hướng (`> 15°`) và lệch kích thước (`> 15%`) tại các frame gối `3, 6, 9, 12, 17` và kiểm chéo khúc `17–24` của Lê Việt Long ngay khi các thành viên khác đẩy file lên repo.
- Bài học rút ra: Chuỗi dữ liệu dùng tọa độ world nên khoảng cách `≤ 40 m` phải tính theo vị trí xe ghi hình ở từng frame; đồng thời mặt đất thay đổi cao độ rõ ở các frame `15–17` nên cần bám theo mặt phẳng đất cục bộ và khóa kích thước cố định cho từng vật để không bị lệch khi nối Track qua frame gối.

[Xem quy trình phân công nhóm 6 người](../../PHOI_HOP.md).
