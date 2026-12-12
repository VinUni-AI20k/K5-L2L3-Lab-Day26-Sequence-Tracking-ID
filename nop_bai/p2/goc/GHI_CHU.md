# Nguồn gốc các tệp trong thư mục này

- `1.json`: bản gốc do Nguyễn Việt Anh gộp Track, giữ nguyên.
- `2.json` đến `4.json`: các bản đang có trong repo; nguồn và mức độ đối chiếu cần người phụ trách từng khúc xác nhận.
- `5.json`: Phong chưa có bản export Phase 2 cá nhân từ CVAT trước khi ghép. Tệp này được dựng lại từ bản nháp Track của Phong lập trước khi nhóm ghép Phase 2, dựa trên 63 cuboid ở frame 16–24 trong `nop_bai/p1/nhom.json`; sau đó điền 11 `gid` theo `SO_ID.csv`. Đây là bản dựng lại phần cá nhân, không phải bản export gốc có thể xác thực. Bản `nop_bai/p2/5.json` hiện có 12 Track từ bộ nhóm, gồm cả `gid` 18 không có cuboid trong bản nháp này; hai tệp không tương đương.
