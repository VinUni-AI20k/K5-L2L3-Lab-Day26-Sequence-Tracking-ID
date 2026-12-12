# Team

## Thông tin nhóm

- Tên nhóm: N36
- Lớp / Level: K5 · L2
- Repo nhóm: `K5-L2-DAY26-N36-SequenceTrackingID` — https://github.com/vietanhngx/K5-L2-DAY26-N36-SequenceTrackingID
- **Số thành viên: 3 người** (ít hơn mức 4–6 trong đề). Nhóm dùng bảng chia khúc 3 người bên dưới; `tools/ghep.py` đã bổ sung `CHIA[3] = (0–6), (6–12), (12–24)` và `tools/kiem_tra.py` chấp nhận `--so-nguoi 3`.

## Thành viên

Số thứ tự (`STT`) trong bảng này phải khớp với tên tệp cá nhân `1.json`, `2.json`, `3.json` và khúc frame theo [PHOI_HOP.md](PHOI_HOP.md) (mục chia khúc nhóm 3).

| STT | Họ tên | MSSV | Email | Khúc (frame) | Vai trò |
| --: | ------ | ---- | ----- | ------------ | ------- |
|   1 | Việt Anh | 2A202603095 | — | 0–6          | Trưởng nhóm (TEAM.md, quản lý repo, chạy ghép `tools/ghep.py`, nộp form Phase 1) + Viết báo cáo nhóm (`group_report.md`) |
|   2 | Trần Anh Tùng | 2A202603280 | — | 6–12         | Giữ guideline (`QUYET_DINH.md`) + QC (`KIEM_CHEO.md`) |
|   3 | Chu Thiên Phú | 2A202603114 | — | 12–24        | Giữ sổ ID (`SO_ID.csv`) + Kiểm hướng & kích thước (frame gối, `khac_biet*.csv`) |

### Quy ước chung cho nhóm 3 người

- **Frame gối:** 6 (người 1 ↔ 2) và 12 (người 2 ↔ 3). Cả hai người kề nhau đều gán frame gối; khi ghép, frame gối lấy theo người trước.
- **Hiệu chỉnh (phút 20–40):** cả 3 người gán độc lập frame 0 và frame 12, người 2 ghi kết quả chốt vào `QUYET_DINH.md`.
- **Kiểm chéo vòng tròn:** người 1 → kiểm khúc người 2; người 2 → kiểm người 3; người 3 → kiểm người 1. Người 2 (QC) tổng hợp vào `KIEM_CHEO.md`, chủ khúc tự sửa.
- **Cấp `gid` (Phase 2):** người 1 cấp trước cho khúc 0–6 → người 2 nhận `gid` ở frame 6 rồi mới cấp số mới → người 3 nhận `gid` ở frame 12 rồi cấp tiếp. Mọi số mới báo người 3 ghi vào `SO_ID.csv`.
- **Lệnh ghép (3 tệp):**
  - Phase 1: `python tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv`
  - Phase 2: `python tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track`
  - Tự kiểm: `python tools/kiem_tra.py --phase 1 --so-nguoi 3` và `python tools/kiem_tra.py --phase 2 --so-nguoi 3`
- **Form nộp Phase 1 (trưởng nhóm nộp 1 lần):** điền họ tên + MSHV trưởng nhóm, MSHV **đủ 3 thành viên** (để trống ô 4–6), ghi rõ "Nhóm 3 người" ở phần ghi chú (nếu có), link repo, 7 ký tự đầu commit `Phase 1`, tải lên `nop_bai/p1/nhom.json`.

## Cá nhân

Mỗi thành viên đồng thời tạo một báo cáo riêng trong `report/team/` theo dạng `report/team/MSSV_HoTen.md` (không dấu, không khoảng trắng), ví dụ `report/team/20241234_NguyenVanAn.md`.

### VietAnh-2A202603095

- **STT & khúc phụ trách:** 1 — frame 0–6
- **Vai trò & phần việc cụ thể:** Trưởng nhóm + viết báo cáo nhóm. Fork/quản lý repo, điền `TEAM.md`, gán cuboid & Track khúc 0–6, cấp `gid` đầu tiên, chạy `ghep.py` Phase 1/2, nộp form Phase 1, kiểm chéo khúc người 2, tổng hợp `report/team/group_report.md`.
- **Bằng chứng:** `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`, các dòng trong `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.

### TranAnhTung-2A202603280

- **STT & khúc phụ trách:** 2 — frame 6–12
- **Vai trò & phần việc cụ thể:** Giữ guideline + QC. Ghi mọi ca khó & quyết định vào `QUYET_DINH.md`, tổng hợp biên bản `KIEM_CHEO.md`, gán cuboid & Track khúc 6–12, nhận `gid` ở frame 6, kiểm chéo khúc người 3.
- **Bằng chứng:** `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`, các dòng trong `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.

### ChuThienPhu-2A202603114

- **STT & khúc phụ trách:** 3 — frame 12–24
- **Vai trò & phần việc cụ thể:** Giữ sổ ID + kiểm hướng/kích thước. Quản lý `SO_ID.csv`, rà lệch kích thước/hướng ở frame gối 6 và 12 và trong `khac_biet_p1.csv` / `khac_biet_p2.csv`, gán cuboid & Track khúc 12–24, nhận `gid` ở frame 12, kiểm chéo khúc người 1.
- **Bằng chứng:** `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`, các dòng trong `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.
