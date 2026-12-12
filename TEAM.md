# Team

## Thông tin nhóm

- Tên nhóm: T018
- Lớp / Level: L2A (BuildPhaseA)
- Repo nhóm: `K5-L2A-DAY26-T018-SequenceTrackingID`

## Thành viên

Số thứ tự (`STT`) trong bảng này khớp với tên tệp cá nhân `1.json`–`5.json` và khúc frame nhóm 5 người theo [PHOI_HOP.md](PHOI_HOP.md).

| STT | Họ tên | MSSV | GitHub | Khúc (frame) | Vai trò |
| --: | ------ | ---- | ------ | ------------ | ------- |
|   1 | Lê Văn Khởi | 2A202603290 | `@khoivancw` | 0–3 | Trưởng nhóm & Viết báo cáo (`TEAM.md`, ghép tệp, quản lý repo, `report/team/group_report.md`) |
|   2 | Hoàng Quốc Mạnh | 2A202603219 | `@quocmanh0502` | 3–7 | Giữ sổ ID (`SO_ID.csv`: `gid`, lớp, mô tả, frame đầu/cuối, người cấp) |
|   3 | Nguyễn Mạnh Dũng | 2A202603197 | `@ngmanhdunggg` | 7–11 | Giữ guideline (`QUYET_DINH.md`: ca khó, cách chốt, frame ví dụ) |
|   4 | Vũ Hoàng Nam | 2A202603268 | `@hoangnam312` | 11–16 | QC (`KIEM_CHEO.md`: điều phối kiểm chéo vòng tròn và ghi biên bản lỗi) |
|   5 | Vũ Tiến Vinh | 2A202603269 | `@TienVinh03` | 16–24 | Kiểm hướng và kích thước (rà lệch kích thước/hướng ở frame gối và `khac_biet*.csv`) |

### Quy ước đối chiếu & kiểm chéo nhóm 5 người

- **Frame gối nhau:** Frame `3` (Khởi ↔ Mạnh), Frame `7` (Mạnh ↔ Dũng), Frame `11` (Dũng ↔ Nam), Frame `16` (Nam ↔ Vinh).
- **Vòng kiểm chéo (`k` kiểm `k+1`):** Khởi (`1`) → Mạnh (`2`) → Dũng (`3`) → Nam (`4`) → Vinh (`5`) → Khởi (`1`).
- **Thứ tự cấp `gid` (Phase 2):** Khởi (`1`) → Mạnh (`2`) → Dũng (`3`) → Nam (`4`) → Vinh (`5`), báo về Mạnh để chốt `SO_ID.csv`.

## Cá nhân

Mỗi thành viên tạo báo cáo cá nhân trong `report/team/` theo dạng `2A202603xxx_HoTen.md` (không dấu, không khoảng trắng).

### Lê Văn Khởi — 2A202603290

- **STT & khúc phụ trách:** STT `1` · Frame `0–3` (`1.json`)
- **Vai trò & phần việc cụ thể:** Trưởng nhóm & Viết báo cáo nhóm (`TEAM.md`, dựng khung repo, chạy `tools/ghep.py` & `tools/kiem_tra.py`, quản lý push mốc Phase 1 & nộp cuối, tổng hợp `report/team/group_report.md`). Kiểm chéo khúc của STT `2` (frame `3–7`).
- **Bằng chứng:** `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`, `nop_bai/p1/nhom.json`, `nop_bai/p2/nhom.json`, `report/team/group_report.md`, `report/team/2A202603290_LeVanKhoi.md`.

### Hoàng Quốc Mạnh — 2A202603219

- **STT & khúc phụ trách:** STT `2` · Frame `3–7` (`2.json`)
- **Vai trò & phần việc cụ thể:** Giữ sổ ID (`SO_ID.csv`), theo dõi cấp phát `gid` liên tiếp qua 4 frame gối và xử lý trùng/lệch ID ở Phase 2. Kiểm chéo khúc của STT `3` (frame `7–11`).
- **Bằng chứng:** `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`, `SO_ID.csv`, `report/team/2A202603219_HoangQuocManh.md`.

### Nguyễn Mạnh Dũng — 2A202603197

- **STT & khúc phụ trách:** STT `3` · Frame `7–11` (`3.json`)
- **Vai trò & phần việc cụ thể:** Giữ guideline (`QUYET_DINH.md`), ghi nhận toàn bộ ca khó và quy ước chốt từ buổi hiệu chỉnh frame `0`, `12` đến hết Phase 2. Kiểm chéo khúc của STT `4` (frame `11–16`).
- **Bằng chứng:** `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`, `QUYET_DINH.md`, `report/team/2A202603197_NguyenManhDung.md`.

### Vũ Hoàng Nam — 2A202603268

- **STT & khúc phụ trách:** STT `4` · Frame `11–16` (`4.json`)
- **Vai trò & phần việc cụ thể:** Phụ trách QC (`KIEM_CHEO.md`), điều phối vòng kiểm chéo và cập nhật trạng thái sửa lỗi của cả 5 thành viên. Kiểm chéo khúc của STT `5` (frame `16–24`).
- **Bằng chứng:** `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`, `KIEM_CHEO.md`, `report/team/2A202603268_VuHoangNam.md`.

### Vũ Tiến Vinh — 2A202603269

- **STT & khúc phụ trách:** STT `5` · Frame `16–24` (`5.json`)
- **Vai trò & phần việc cụ thể:** Kiểm hướng và kích thước, rà lệch kích thước (`> 15%`) và hướng (`> 15°`) ở 4 frame gối (`3, 7, 11, 16`) cùng các dòng trong `khac_biet_p1.csv`, `khac_biet_p2.csv`. Kiểm chéo khúc của STT `1` (frame `0–3`).
- **Bằng chứng:** `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`, `KIEM_CHEO.md`, `report/team/2A202603269_VuTienVinh.md`.
