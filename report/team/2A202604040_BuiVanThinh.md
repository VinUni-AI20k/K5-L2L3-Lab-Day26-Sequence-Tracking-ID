# Báo cáo cá nhân — Bùi Văn Thịnh-2A202604040

## 1. Thông tin thành viên

- Họ tên: Bùi Văn Thịnh
- MSSV: 2A202604040
- Email: 352787758+buivanthinhtxt-del@users.noreply.github.com
- STT trong nhóm (khớp `2.json`): 2
- Khúc phụ trách (frame): 3–7
- Vai trò trong nhóm: Giữ guideline

## 2. Phần việc phụ trách

Gán cuboid (Phase 1) và gộp Track kèm `gid` (Phase 2) trong khúc frame 3–7; vai trò: Giữ guideline. Chi tiết phân công xem `TEAM.md`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Gán độc lập frame 0 và 12, sau đó thống nhất quy ước với nhóm: xe buýt dài `gid=8` gán `Truck` vì bộ nhãn không có `Bus`; cụm người sát nhau `gid=9` giữ thành một khối; vật vượt mốc 40 m chỉ giữ khi còn đủ điểm LiDAR, riêng `gid=19` được xác định là cột đứng yên và loại khỏi nhãn.
- **Phase 1 (cuboid):** Bản gốc `nop_bai/p1/goc/2.json` có 63 cuboid trong khúc 3–7; bản cập nhật `nop_bai/p1/2.json` có 60 cuboid trong khúc này (commit `0a52b64`).
- **Kiểm chéo & sửa lỗi:** Đối chiếu khúc 7–11 của Việt (`nop_bai/p1/3.json`: 53 cuboid). Tại frame gối 7, bản Việt có 11 cuboid còn bản cập nhật của mình có 12; đã ghi nhận chênh lệch để rà lại trực quan. Phase 2 khớp 11/11 `gid` đang hiện diện ở frame 7 giữa khúc 2–3 và 10/10 ở frame 11 giữa khúc 3–4; chi tiết ở `KIEM_CHEO.md`.
- **Phase 2 (tracking & `gid`):** `nop_bai/p2/goc/2.json` có 15 đối tượng có `gid` (Track hoặc khối 1 frame) trong khúc 3–7.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`
- Bản sau sửa: `nop_bai/p1/2.json` (cập nhật tại commit `0a52b64`), `nop_bai/p2/2.json` (hiện trùng bản gốc)
- Ghi nhận khác (nếu có): `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

Tôi tự đánh giá khúc 3–7 đã được cập nhật đầy đủ cho Phase 1; bản mới có 60 cuboid và checker Phase 2 đạt 0 lỗi, 0 cảnh báo. Khó nhất là căn tâm, kích thước và hướng khi vật bị che hoặc chỉ còn ít điểm, cũng như phân biệt các cụm Pedestrian đứng gần nhau. Một việc cần chú ý nữa là giữ `gid` nhất quán tại frame gối 3 và 7, đồng thời đặt `occlusion`/`Outside` đúng khi vật bị che hoặc rời vùng. Kinh nghiệm rút ra là chốt quy ước lớp và phạm vi trước khi ghép, rồi kiểm lại số vật, tọa độ và `gid` ở các frame gối.
