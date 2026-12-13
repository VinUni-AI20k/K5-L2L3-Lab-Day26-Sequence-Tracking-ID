# Team

## Thông tin nhóm

- Tên nhóm: VietThinhHungLong
- Lớp / Level: L2
- Repo nhóm: `K5-L2-DAY26-VietThinhHungLong-SequenceTrackingID`
- Số thành viên: 5 (dùng `--so-nguoi 5` cho `tools/kiem_tra.py`)

## Thành viên

Số thứ tự (`STT`) trong bảng này phải khớp với tên tệp cá nhân `1.json`, `2.json`... và khúc frame theo [PHOI_HOP.md](PHOI_HOP.md).

| STT | Họ tên | MSSV | Email | Khúc (frame) | Vai trò |
| --: | ------ | ---- | ----- | ------------ | ------- |
|   1 | Trần Thành Hùng (GitHub: `Hung-1812`) | 2A202603247 | 93825023+Hung-1812@users.noreply.github.com | 0–3 | Trưởng nhóm |
|   2 | Bùi Văn Thịnh (GitHub: `buivanthinhtxt-del`) | 2A202604040 | 352787758+buivanthinhtxt-del@users.noreply.github.com | 3–7 | Giữ guideline |
|   3 | Nguyễn Xuân Việt (GitHub: `ngxuanviet`) | 2A202604045 | 5720230+ngxuanviet@users.noreply.github.com | 7–11 | Giữ sổ ID |
|   4 | Trần Nguyễn Phi Long (GitHub: `CybevisKeishaa`) | 2A202604058 | 167805376+CybevisKeishaa@users.noreply.github.com | 11–16 | QC |
|   5 | Phạm Phú Nguyễn Hưng (GitHub: `hungpixi`) | 2A202604062 | 87779412+hungpixi@users.noreply.github.com | 16–24 | Kiểm hướng và kích thước + Viết báo cáo |

Khúc theo cột "Nhóm 5" trong `PHOI_HOP.md` mục 3. Frame gối: 3 (STT 1–2), 7 (STT 2–3), 11 (STT 3–4), 16 (STT 4–5).

## Phân công kiểm chéo (người `k` kiểm khúc người `k+1`, người cuối kiểm người 1)

| Người kiểm | Kiểm khúc của |
| ---------- | ------------- |
| 1 (Hùng) | 2 (Thịnh) |
| 2 (Thịnh) | 3 (Việt) |
| 3 (Việt) | 4 (Long) |
| 4 (Long) | 5 (Hưng) |
| 5 (Hưng) | 1 (Hùng) |

## Tệp do ai giữ

| Tệp | Người giữ |
| --- | --------- |
| `TEAM.md`, repo, `tools/ghep.py`, commit `Phase 1`, nộp form Phase 1 | 1 (Hùng) |
| `QUYET_DINH.md` | 2 (Thịnh) |
| `SO_ID.csv` | 3 (Việt) |
| `KIEM_CHEO.md` | 4 (Long) |
| Rà `khac_biet_p1.csv` / `khac_biet_p2.csv` (hướng, kích thước), `report/team/group_report.md` | 5 (Hưng) |

## Cá nhân

Mỗi thành viên đồng thời tạo một báo cáo riêng trong `report/team/` theo dạng:

```text
report/team/MSSV_HoTen.md
```

Ví dụ: `report/team/20241234_NguyenVanAn.md`.

### Hùng-2A202603247

- **STT & khúc phụ trách:** STT 1, frame 0–3.
- **Vai trò & phần việc cụ thể:** Trưởng nhóm. Điền `TEAM.md`, chép `mau/` ra gốc, ghép Phase 1 và Phase 2 bằng `tools/ghep.py`, push commit `Phase 1`, nộp form Phase 1, kiểm khúc của STT 2. Cấp `gid` đầu tiên cho khúc 0–3.
- **Bằng chứng:** `nop_bai/p1/goc/1.json`, `nop_bai/p2/goc/1.json`, `nop_bai/p1/nhom.json`, `nop_bai/p2/nhom.json`.

### Thịnh-2A202604040

- **STT & khúc phụ trách:** STT 2, frame 3–7.
- **Vai trò & phần việc cụ thể:** Giữ guideline. Ghi mọi điểm chốt từ bước hiệu chỉnh frame 0 và 12 vào `QUYET_DINH.md`, chốt ca khó khi nhóm bất đồng, kiểm khúc của STT 3.
- **Bằng chứng:** `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`, các dòng đã ghi trong `QUYET_DINH.md` / `KIEM_CHEO.md`.

### Việt-2A202604045

- **STT & khúc phụ trách:** STT 3, frame 7–11.
- **Vai trò & phần việc cụ thể:** Giữ sổ ID. Duy trì `SO_ID.csv` (gid, lớp, mô tả, frame đầu, frame cuối, người cấp), đối chiếu `gid` thực tế trong `nop_bai/p2/nhom.json` với sổ, kiểm khúc của STT 4.
- **Bằng chứng:** `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`, `SO_ID.csv`, các dòng đã ghi trong `KIEM_CHEO.md`.

### Long-2A202604058

- **STT & khúc phụ trách:** STT 4, frame 11–16.
- **Vai trò & phần việc cụ thể:** QC. Giữ `KIEM_CHEO.md` (frame, vật, vấn đề, trạng thái sửa), theo dõi việc sửa lỗi sau kiểm chéo, kiểm khúc của STT 5.
- **Bằng chứng:** `nop_bai/p1/goc/4.json`, `nop_bai/p2/goc/4.json`, `KIEM_CHEO.md`.

### Hưng-2A202604062

- **STT & khúc phụ trách:** STT 5, frame 16–24.
- **Vai trò & phần việc cụ thể:** Kiểm hướng và kích thước: rà lệch kích thước > 15% và hướng > 15° ở các frame gối và trong `khac_biet_p1.csv`, `khac_biet_p2.csv`. Viết báo cáo: tổng hợp `report/team/group_report.md` kèm số liệu bất đồng trước/sau. Kiểm khúc của STT 1.
- **Bằng chứng:** `nop_bai/p1/goc/5.json`, `nop_bai/p2/goc/5.json`, `report/team/group_report.md`, các dòng đã ghi trong `KIEM_CHEO.md`.
