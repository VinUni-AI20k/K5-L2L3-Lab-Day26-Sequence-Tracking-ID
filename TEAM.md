# Team

## Thông tin nhóm

- Tên nhóm: N36
- Lớp / Level: K5 · L2
- Repo nhóm: `K5-L2-DAY26-N36-SequenceTrackingID` — https://github.com/vietanhngx/K5-L2-DAY26-N36-SequenceTrackingID
- Số thành viên: **5 người** (theo bảng chia khúc nhóm 5 trong `PHOI_HOP.md`).

## Thành viên

Số thứ tự (`STT`) trong bảng này phải khớp với tên tệp cá nhân `1.json` … `5.json` và khúc frame theo [PHOI_HOP.md](PHOI_HOP.md).

| STT | Họ tên | MSSV | Email | Khúc (frame) | Vai trò |
| --: | ------ | ---- | ----- | ------------ | ------- |
|   1 | Nguyễn Việt Anh | 2A202603095 | — | 0–3 | Trưởng nhóm |
|   2 | Trần Anh Tùng | 2A202603280 | — | 3–7 | Giữ guideline |
|   3 | Chu Thiên Phú | 2A202603114 | — | 7–11 | Giữ sổ ID |
|   4 | Huỳnh Ngọc Gia Hân | 2A202603128 | — | 11–16 | QC |
|   5 | Nguyễn Thanh Phong | 2A202603119 | — | 16–24 | Kiểm hướng & kích thước + Viết báo cáo |

### Quy ước chung

- **Frame gối:** 3 (1↔2), 7 (2↔3), 11 (3↔4), 16 (4↔5). Cả hai người kề nhau đều gán frame gối.
- **Hiệu chỉnh (phút 20–40):** cả 5 người gán độc lập frame 0 và 12; người 2 ghi kết quả chốt vào `QUYET_DINH.md`.
- **Kiểm chéo vòng tròn:** 1 → 2, 2 → 3, 3 → 4, 4 → 5, 5 → 1. Người 4 (QC) tổng hợp vào `KIEM_CHEO.md`, chủ khúc tự sửa.
- **Cấp `gid`:** người 1 cấp trước → người 2 nhận ở frame 3 → người 3 nhận ở frame 7 → người 4 nhận ở frame 11 → người 5 nhận ở frame 16, sau đó mới cấp số mới; người 3 ghi mọi số vào `SO_ID.csv`.
- **Lệnh:** `python tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json nop_bai/p1/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv` (Phase 2 đổi `p1`→`p2` và thêm `--track`); tự kiểm `python tools/kiem_tra.py --phase <1|2> --so-nguoi 5`.
- **Form Phase 1 (trưởng nhóm nộp 1 lần):** họ tên + MSHV trưởng nhóm, MSHV đủ 5 thành viên, link repo, 7 ký tự đầu commit `Phase 1`, tải `nop_bai/p1/nhom.json`.

## Cá nhân

Mỗi thành viên có báo cáo riêng theo mẫu `report/team/MSSV_HoTen.md` (không dấu, không khoảng trắng).

### NguyenVietAnh-2A202603095

- **STT & khúc phụ trách:** 1 — frame 0–3
- **Vai trò & phần việc cụ thể:** Trưởng nhóm: quản lý repo, `TEAM.md`, chạy `ghep.py` Phase 1/2, nộp form Phase 1; gán khúc 0–3, cấp `gid` đầu tiên; kiểm chéo khúc người 2.
- **Bằng chứng:** `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`, `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.

### TranAnhTung-2A202603280

- **STT & khúc phụ trách:** 2 — frame 3–7
- **Vai trò & phần việc cụ thể:** Giữ guideline: ghi ca khó, cách chốt, frame ví dụ vào `QUYET_DINH.md`; gán khúc 3–7, nhận `gid` ở frame 3; kiểm chéo khúc người 3.
- **Bằng chứng:** `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`, `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.

### ChuThienPhu-2A202603114

- **STT & khúc phụ trách:** 3 — frame 7–11
- **Vai trò & phần việc cụ thể:** Giữ sổ ID: quản lý `SO_ID.csv`; gán khúc 7–11, nhận `gid` ở frame 7; kiểm chéo khúc người 4.
- **Bằng chứng:** `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`, `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.

### HuynhNgocGiaHan-2A202603128

- **STT & khúc phụ trách:** 4 — frame 11–16
- **Vai trò & phần việc cụ thể:** QC: tổng hợp biên bản `KIEM_CHEO.md`; gán khúc 11–16, nhận `gid` ở frame 11; kiểm chéo khúc người 5.
- **Bằng chứng:** `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`, `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.

### NguyenThanhPhong-2A202603119

- **STT & khúc phụ trách:** 5 — frame 16–24
- **Vai trò & phần việc cụ thể:** Kiểm hướng & kích thước + viết báo cáo: rà lệch kích thước/hướng ở frame gối và trong `khac_biet*.csv`, tổng hợp `report/team/group_report.md`; gán khúc 16–24, nhận `gid` ở frame 16; kiểm chéo khúc người 1.
- **Bằng chứng:** `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`, `QUYET_DINH.md` / `KIEM_CHEO.md` / `SO_ID.csv`.
