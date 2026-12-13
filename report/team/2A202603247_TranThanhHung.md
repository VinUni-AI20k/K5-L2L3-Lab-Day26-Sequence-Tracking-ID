# Báo cáo cá nhân — Trần Thành Hùng-2A202603247

## 1. Thông tin thành viên

- Họ tên: Trần Thành Hùng
- MSSV: 2A202603247
- Email: 93825023+Hung-1812@users.noreply.github.com
- STT trong nhóm (khớp `1.json`): 1
- Khúc phụ trách (frame): 0–3
- Vai trò trong nhóm: Trưởng nhóm

## 2. Phần việc phụ trách

Gán cuboid (Phase 1) và gộp Track kèm `gid` (Phase 2) trong khúc frame 0–3; vai trò: Trưởng nhóm. Chi tiết phân công xem `TEAM.md`.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** cùng nhóm chốt frame 0 có 13 vật và frame 12 có 10 vật, kèm kích thước chuẩn từng lớp (`QUYET_DINH.md` #5, #6). Frame 0 nằm trong khúc của tôi nên bộ khối frame 0 trong `nhom.json` lấy từ bản của tôi.
- **Phase 1 (cuboid):** gán 53 cuboid trong khúc 0–3 (`nop_bai/p1/goc/1.json`; frame 0: 13, frame 1: 12, frame 2–3: 14).
- **Phase 2 (tracking & `gid`):** cấp 14 `gid` đầu tiên của nhóm (`gid` 1–13 từ frame 0, `gid=14` cho `Car` xuất hiện ở frame 2), ghi vào `SO_ID.csv` và bàn giao cho STT 2 tại frame gối 3: khớp 14/14 `gid` và lớp, lệch tâm 0,000 m, kích thước 0,0%, hướng 0,0°.
- **Kiểm chéo khúc 3–7 của STT 2 (Thịnh):** dòng `1 (Hùng) → 2 (Thịnh)` trong `KIEM_CHEO.md`; không phát hiện lỗi cần sửa (`2.json` trùng `goc/2.json`). Khúc của tôi được STT 5 kiểm, 4 mục, không phải sửa.
- **Trưởng nhóm:** lập repo và `TEAM.md`, chép bộ sổ từ `mau/`, ghép Phase 1 (253 cuboid) và Phase 2 (22 Track) bằng `tools/ghep.py`, chạy `tools/kiem_tra.py --so-nguoi 5` đạt 0 lỗi cả hai phase, đối chiếu `SO_ID.csv` với `nop_bai/p2/nhom.json` (khớp 22/22 `gid`).

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`
- Bản sau kiểm chéo: `nop_bai/p1/1.json`, `nop_bai/p2/1.json` (trùng bản gốc vì kiểm chéo 5 → 1 không yêu cầu sửa)
- Ghép nhóm: `nop_bai/p1/nhom.json`, `nop_bai/p2/nhom.json`
- Ghi nhận khác: `TEAM.md`, `SO_ID.csv`, `KIEM_CHEO.md`, `QUYET_DINH.md`

## 5. Tự đánh giá và bài học rút ra

**Làm tốt**

- Khúc 0–3 qua kiểm chéo không phải sửa khối nào, và frame gối 3 khớp hoàn toàn với khúc của Thịnh. Vì `gid` 1–14 do tôi cấp là gốc cho cả chuỗi, việc bàn giao đúng ở frame 3 giúp các khúc sau không bị lệch hay tráo ID.
- Bản ghép cả hai phase đạt 0 lỗi, `nhom.json` tạo lại từ 5 tệp cá nhân cho kết quả giống hệt, và `SO_ID.csv` khớp đủ 22 `gid` thực tế.


**Bài học**

- Commit và push mốc `Phase 1` ngay khi ghép xong, đúng lời nhắn đề yêu cầu, và khóa thư mục `nop_bai/p1/` sau mốc. Đây là việc của trưởng nhóm, không nên để đến cuối buổi.
- Chốt kích thước chuẩn cho từng lớp (nhất là `Pedestrian`) ngay ở bước hiệu chỉnh frame 0, vì frame 0 là chuẩn cho cả chuỗi.
- Ca nghi ngờ trong khúc của mình (như hướng `gid=4`) phải kiểm tra bằng ảnh camera và sửa trước khi bàn giao. Giữ nguyên chỉ để khớp nhau thì lỗi sẽ lan sang mọi khúc.
