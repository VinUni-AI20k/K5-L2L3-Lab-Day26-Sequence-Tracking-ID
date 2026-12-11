# Day 26 — Gán cuboid và tracking 3D theo nhóm

Nhóm 4–6 người gán một chuỗi 25 frame LiDAR kèm ảnh camera trên CVAT 2.81.0, từ task chưa có khối nào.
Mỗi người một khúc, cả nhóm phải thống nhất lớp, kích thước, hướng và ID để ghép được thành một chuỗi.

| Phút | Việc | Sản phẩm |
|---|---|---|
| 0–20 | Fork, nhận vai, đọc guideline | Bảng phân công |
| 20–40 | Cả nhóm gán độc lập frame 0 và 12, so và chốt | `QUYET_DINH.md` |
| 40–110 | **Phase 1 — cuboid:** gán khúc của mình | Tệp cá nhân |
| 110–130 | Kiểm chéo, ghép, **push Phase 1 lên repo nhóm** | Commit `Phase 1` |
| 130–140 | Nghỉ | |
| 140–200 | **Phase 2 — tracking:** nối cuboid thành Track, gán `gid` | Tệp cá nhân |
| 200–225 | Ghép, kiểm chỗ nối | Một chuỗi duy nhất |
| 225–240 | Báo cáo, push, **nộp link repo lên LMS** | Repo nhóm |

Đọc theo thứ tự: [Guideline](GUIDELINE.md) → [Phối hợp](PHOI_HOP.md) → [Hướng dẫn thao tác và nộp bài](HUONG_DAN.md).

## Hai phase

**Phase 1, cuboid.** Mỗi người vẽ khối cho mọi vật trong khúc của mình. Khối phải đủ, đúng lớp, khít và đúng hướng.

![Khối đúng so với sai kích thước, sai hướng, sai vị trí và sai cao độ](docs/img/loi-thuong-gap.png)

**Phase 2, tracking.** Gộp các khối của cùng một vật thành một Track và đặt `gid` thống nhất cả nhóm.

![Ba tình huống: giữ đúng ID, một xe bị tách ID, hai xe bị đổi ID](docs/img/gan-id-qua-frame.png)

Hai ảnh trên chỉ để minh họa, chụp từ dữ liệu khác với tên lớp khác. Lớp dùng trong bài xem ở [Guideline](GUIDELINE.md).

## Điểm

| Phần | Điểm | Của ai |
|---|---|---|
| Phase 1: cuboid ghép (đủ vật, đúng lớp, khít, đúng hướng) | 30 | Nhóm |
| Phase 1: cuboid trong khúc của mình | 20 | Cá nhân |
| Phase 2: giữ đúng ID, kể cả qua chỗ nối | 30 | Nhóm |
| Phase 2: ID trong khúc của mình | 10 | Cá nhân |
| Quy trình: sổ quyết định, sổ ID, biên bản kiểm chéo | 10 | Nhóm |

Mỗi nhóm tự làm, không xem repo của nhóm khác. Gán đúng như thấy trong point cloud và ảnh. Không dùng nhãn hay mô hình dự đoán có sẵn.
Nguồn và giấy phép dữ liệu: [NOTICE](data/NOTICE.md).
