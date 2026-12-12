# Day 26 — Gán cuboid và tracking 3D theo nhóm

**Loại bài:** Nhóm 4–6 người (K5 · L2L3 · Day 26). Cả nhóm dùng chung một repo fork công khai, nhưng **mỗi thành viên tự nộp link repo lên LMS**.

Nhóm 4–6 người gán một chuỗi 25 frame LiDAR kèm ảnh camera trên **CVAT 2.81.0** (chạy Docker local tại `http://localhost:8080`), từ task chưa có khối nào.
Mỗi người phụ trách một khúc frame, cả nhóm phải thống nhất lớp, kích thước, hướng và `gid` để ghép thành một chuỗi duy nhất.

| Phút | Việc | Sản phẩm |
|---|---|---|
| 0–20 | Mở CVAT, fork repo theo mẫu, nhận vai, đọc guideline | `TEAM.md`, bộ sổ ở gốc |
| 20–40 | Cả nhóm gán độc lập frame 0 và 12, so và chốt | `QUYET_DINH.md` |
| 40–110 | **Phase 1 — cuboid:** gán khúc của mình | `nop_bai/p1/<số>.json` và `goc/` |
| 110–130 | Kiểm chéo, ghép, tự kiểm, **push Phase 1 và nộp form** | Commit `Phase 1`, `nhom.json` |
| 130–140 | Nghỉ | |
| 140–200 | **Phase 2 — tracking:** nối cuboid thành Track, gán `gid` | `nop_bai/p2/<số>.json` và `goc/` |
| 200–225 | Ghép (`--track`), kiểm chỗ nối | `nop_bai/p2/nhom.json`, `SO_ID.csv` |
| 225–240 | Hoàn thiện báo cáo nhóm & cá nhân, tự kiểm, push, **từng người nộp link trên LMS** | Repo nhóm public |

Làm bài theo thứ tự: [Guideline](GUIDELINE.md) → [Phối hợp](PHOI_HOP.md) → [Hướng dẫn thao tác](HUONG_DAN.md).

Tra cứu quy định và chấm điểm: [Nộp bài & mẫu tên repo](SUBMISSION.md) · [Mốc kiểm tra](CHECKPOINTS.md) · [Thang điểm](RUBRIC.md) · [Quy định](RULES.md) · [Phân công nhóm](TEAM.md).

## Hai phase

**Phase 1, cuboid.** Mỗi người vẽ khối cho mọi vật trong khúc của mình. Khối phải đủ, đúng lớp, khít và đúng hướng.

![Khối đúng so với sai kích thước, sai hướng, sai vị trí và sai cao độ](docs/img/loi-thuong-gap.png)

**Phase 2, tracking.** Gộp các khối của cùng một vật thành một Track và đặt `gid` thống nhất cả nhóm.

![Ba tình huống: giữ đúng ID, một xe bị tách ID, hai xe bị đổi ID](docs/img/gan-id-qua-frame.png)

Hai ảnh trên chỉ để minh họa, chụp từ dữ liệu khác với tên lớp khác. Lớp dùng trong bài xem ở [Guideline](GUIDELINE.md).

## Điểm

| Phần | Điểm | Của ai |
|---|---:|---|
| Phase 1: cuboid ghép (đủ vật, đúng lớp, khít, đúng hướng) | 30 | Nhóm |
| Phase 1: cuboid trong khúc của mình (`goc/`) | 20 | Cá nhân |
| Phase 2: giữ đúng ID, kể cả qua chỗ nối | 30 | Nhóm |
| Phase 2: ID trong khúc của mình (`goc/`) | 10 | Cá nhân |
| Quy trình: sổ quyết định, sổ ID, biên bản kiểm chéo | 10 | Nhóm |

Chi tiết tiêu chí chấm và điều kiện trừ điểm xem tại [RUBRIC.md](RUBRIC.md). Quy định liêm chính, AI và dữ liệu xem tại [RULES.md](RULES.md). Nguồn và giấy phép dữ liệu: [data/NOTICE.md](data/NOTICE.md).

## Góp ý bài lab

[Góp ý bài lab](https://docs.google.com/forms/d/e/1FAIpQLSd8Mh7YkGEn-hnaePgbli4KqJ8-rkzCrFOIjr3YyCcrDs1UHA/viewform)
