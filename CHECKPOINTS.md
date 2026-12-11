# Checkpoints

Tổng thời lượng buổi lab: **240 phút** (tính từ lúc bắt đầu buổi học).

## CP1 — Chuẩn bị môi trường, fork repo và phân công (phút 0–20)

- **Mục tiêu:** Cả nhóm mở được chuỗi 25 frame 3D trên CVAT 2.81.0 và chốt rõ vai trò, khúc frame của từng người.
- **Cần làm:**
  1. Trưởng nhóm fork repo đề theo đúng mẫu tên trong [SUBMISSION.md](SUBMISSION.md), để **public**, thêm thành viên; chép `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md` từ `mau/` ra gốc và điền bảng thành viên vào `TEAM.md`.
  2. Mỗi người bật CVAT 2.81.0, tạo task `P1` bằng **Create from backup** từ `cvat/d26_nhom_backup.zip`.
  3. Cả nhóm đọc [GUIDELINE.md](GUIDELINE.md) và [PHOI_HOP.md](PHOI_HOP.md).
- **Sản phẩm:** Repo fork nhóm đã có `TEAM.md` (STT `1..n` khớp khúc frame), 3 tệp sổ ở gốc và task `P1` mở được trên máy từng thành viên.
- **Cần hiểu:** 5 lớp (`Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`), phạm vi 40 m + ≥ 10 điểm LiDAR, và quy tắc gối 1 frame giữa hai khúc kề nhau.
- **Tự kiểm tra:** Mở job `P1` thấy đủ point cloud, ảnh camera, 5 nhãn, số frame chạy `0–24` và chưa có khối nào.

## CP2 — Hiệu chỉnh đồng thuận trên frame 0 và frame 12 (phút 20–40)

- **Mục tiêu:** Thống nhất tiêu chuẩn vẽ khối giữa các thành viên trước khi tách ra làm độc lập.
- **Cần làm:** Mỗi người gán độc lập frame 0 và frame 12; cả nhóm đặt cạnh nhau để so số lượng vật, lớp, kích thước và hướng; ghi mọi ca khó và cách chốt vào `QUYET_DINH.md`.
- **Sản phẩm:** `QUYET_DINH.md` đã ghi nhận các quy ước bổ sung của nhóm.
- **Cần hiểu:** Khi nào tính một vật là đủ điều kiện gán, cách ôm sát thân vật, căn đáy chạm mặt đường và xác định hướng mũi khối.
- **Tự kiểm tra:** Cả nhóm thống nhất số lượng vật và tên lớp ở cả frame 0 và frame 12 trước khi bắt đầu Phase 1.

## CP3 — Phase 1: Gán cuboid, kiểm chéo, ghép và push mốc Phase 1 (phút 40–130)

- **Mục tiêu:** Hoàn thiện bộ cuboid 3D khít, đúng lớp, đúng hướng trên đủ 25 frame và chốt bài Phase 1 trước phút 130.
- **Cần làm:**
  1. Phút 40–110: mỗi người gán cuboid chế độ **Shape** cho đúng khúc của mình (kể cả frame gối), xuất `annotations.json` vào `nop_bai/p1/<số>.json` và chép nguyên bản sang `nop_bai/p1/goc/<số>.json`.
  2. Phút 110–130: kiểm chéo theo vòng tròn (ghi vào `KIEM_CHEO.md`), chạy `tools/ghep.py`, xử lý hết bất đồng trong `khac_biet_p1.csv`, ghép lại và chép `nhom_p1.json` thành `nop_bai/p1/nhom.json`.
  3. Chạy `tools/kiem_tra.py --phase 1 --so-nguoi <4|5|6>`, commit với lời nhắn `Phase 1` và push trước phút 130.
- **Sản phẩm:** Commit `Phase 1` chứa `nop_bai/p1/1.json..n.json`, `nop_bai/p1/goc/1.json..n.json`, `nop_bai/p1/nhom.json`, `TEAM.md`, `QUYET_DINH.md`.
- **Cần hiểu:** Vì sao phải giữ bản gốc trong `goc/` (chấm cá nhân) và vì sao hai khúc kề nhau phải thống nhất tại frame gối.
- **Tự kiểm tra:** `khac_biet_p1.csv` đã được rà và xử lý; `tools/kiem_tra.py --phase 1 --so-nguoi <4|5|6>` báo `0 lỗi`.

## CP4 — Phase 2: Tracking, cấp `gid` và ghép chuỗi thống nhất (phút 140–225)

- **Mục tiêu:** Nối cuboid của cùng một vật thành một Track duy nhất và gán `gid` nhất quán xuyên suốt 25 frame, kể cả qua chỗ nối giữa các khúc.
- **Cần làm:**
  1. Mỗi người `git pull`, chạy lại lệnh ghép Phase 1 (đủ 4/5/6 tệp) để tạo `nhom_p1.zip`, mở thành task `P2`.
  2. Phút 140–200: dùng `M` gộp cuboid từng vật thành Track trong khúc của mình; điền `gid` (kể cả vật 1-frame chưa Merge được) theo `SO_ID.csv` từ người 1 sang người cuối; bật **Color by → Instance** tua kiểm tra; lưu vào `nop_bai/p2/<số>.json` và bản gốc `nop_bai/p2/goc/<số>.json`.
  3. Phút 200–225: chạy `tools/ghep.py ... --track`, xử lý toàn bộ dòng trong `khac_biet_p2.csv`, mở `nhom_p2.zip` tua đủ 25 frame kiểm tra chỗ nối, rồi chép `nhom_p2.json` thành `nop_bai/p2/nhom.json`.
- **Sản phẩm:** `nop_bai/p2/1.json..n.json`, `nop_bai/p2/goc/1.json..n.json`, `nop_bai/p2/nhom.json`, `SO_ID.csv` đầy đủ.
- **Cần hiểu:** Phân biệt ID tự đánh của CVAT với `gid` chung của nhóm; phân biệt `Occluded (Q)`, `Outside (O)` và thuộc tính `occlusion (0/1/2)`.
- **Tự kiểm tra:** Mở `nhom_p2.zip` với **Color by → Instance**: mỗi vật giữ nguyên một màu từ lúc vào đến lúc ra, không đổi màu tại frame nối; `khac_biet_p2.csv` không còn lỗi `thiếu gid`, `khác gid`, `một gid cho hai khối`, `một gid có nhiều lớp`.

## CP5 — Báo cáo, tự kiểm và nộp bài trên LMS (phút 225–240)

- **Mục tiêu:** Hoàn tất báo cáo nhóm, báo cáo từng cá nhân và xác nhận bài nộp hợp lệ trên GitHub + LMS.
- **Cần làm:**
  1. Hoàn thiện `report/team/group_report.md`, `TEAM.md` (phần đóng góp cá nhân) và từng tệp `report/team/<MSSV>_<HoTen>.md`.
  2. Chạy `tools/kiem_tra.py --phase 2 --so-nguoi <4|5|6>` và kiểm tra `git status --short`.
  3. Commit, push lên repo nhóm; mở link repo ở cửa sổ ẩn danh; **mỗi thành viên** tự nộp link repo lên LMS.
- **Sản phẩm:** Repo fork public đầy đủ hiện vật Phase 1, Phase 2, bộ sổ, báo cáo nhóm và báo cáo cá nhân; mỗi thành viên đã nộp link trên LMS.
- **Cần hiểu:** Quy định nộp cá nhân trên LMS cho bài nhóm và cách đối chiếu sản phẩm với [RUBRIC.md](RUBRIC.md).
- **Tự kiểm tra:** `tools/kiem_tra.py --phase 2 --so-nguoi <4|5|6>` báo `0 lỗi`; repo mở được không cần đăng nhập GitHub; không có `.zip` tạo thêm hay dữ liệu giải nén trong commit.
