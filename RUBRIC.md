# Rubric

## Thang điểm chính (100 điểm)

| Tiêu chí | Điểm | Áp dụng | Bằng chứng chấm | Nội dung đánh giá |
|---|---:|---|---|---|
| C1 — Phase 1: cuboid ghép cả chuỗi | 30 | Nhóm | `nop_bai/p1/nhom.json` (commit `Phase 1`) | Đủ vật trong vùng 40 m (≥ 10 điểm LiDAR), không thừa khối ma, đúng lớp (`Car`/`Van`/`Truck`/`Pedestrian`/`Cyclist`), khối khít thân vật, đáy chạm mặt đường, kích thước lệch ≤ 15%, hướng lệch ≤ 15°. |
| C2 — Phase 1: cuboid trong khúc cá nhân | 20 | Cá nhân | `nop_bai/p1/goc/<số>.json` + `TEAM.md` | Chất lượng gán độc lập của từng thành viên trước khi sửa theo kiểm chéo (đủ vật, đúng lớp, độ khít, cao độ và hướng trong khúc được phân công). |
| C3 — Phase 2: tracking ghép cả chuỗi | 30 | Nhóm | `nop_bai/p2/nhom.json` | Giữ đúng một Track và một `gid` xuyên suốt 25 frame cho mỗi vật, không vỡ Track, không tráo ID (đặc biệt qua các frame gối nhau), xử lý đúng `Occluded` và `Outside`, kích thước ổn định theo Track. |
| C4 — Phase 2: ID trong khúc cá nhân | 10 | Cá nhân | `nop_bai/p2/goc/<số>.json` + `TEAM.md` | Độ chính xác khi gộp Track và gán `gid` trên bản gốc của từng thành viên trong khúc được phân công. |
| C5 — Quy trình đồng thuận và kiểm chéo | 10 | Nhóm | `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`, `report/team/group_report.md` | Có sổ quyết định từ bước hiệu chỉnh frame 0 & 12, sổ `SO_ID.csv` khớp các `gid` thực tế, biên bản kiểm chéo có lỗi cụ thể và trạng thái sửa, kèm số liệu bất đồng trước/sau trong báo cáo nhóm. |
| **Tổng điểm chính** | **100** | | | **70 điểm nhóm + 30 điểm cá nhân** |

## Bonus

- Không áp dụng điểm bonus mặc định cho bài lab này (nếu giảng viên công bố mục bonus riêng trên lớp, tối đa không quá **10 điểm** và được tính tách biệt với 100 điểm chính).

## Điều kiện bắt buộc và quy tắc trừ điểm

- **Hồ sơ nhóm & cá nhân bắt buộc:** Phải có `TEAM.md` (ghi rõ STT `1..n` gắn với MSSV và khúc frame), `report/team/group_report.md` và đủ một tệp `report/team/<MSSV>_<HoTen>.md` cho mỗi thành viên. Thiếu `TEAM.md` hoặc không ánh xạ được `<số>.json` với MSSV sẽ không tính được phần điểm cá nhân (C2, C4).
- **Bản gốc cá nhân (`goc/`):** Điểm cá nhân C2 và C4 chấm trên `nop_bai/p1/goc/<số>.json` và `nop_bai/p2/goc/<số>.json`. Thiếu tệp trong `goc/` hoặc tự ý sửa bản trong `goc/` sau kiểm chéo sẽ bị trừ hoặc mất điểm phần cá nhân tương ứng.
- **Mốc `Phase 1`:** Commit `Phase 1` phải được push lên repo nhóm trước phút 130 và không chỉnh sửa `nop_bai/p1/` sau mốc này. Sửa `nop_bai/p1/` sau mốc sẽ bị chấm theo lịch sử commit tại mốc hoặc trừ điểm theo quy định lớp.
- **Nộp link trên LMS:** Dù làm nhóm, thành viên **không tự nộp link repo trên LMS** trước hạn trong [SUBMISSION.md](SUBMISSION.md) sẽ bị tính là chưa nộp hoặc nộp muộn.
- **Vi phạm liêm chính:** Chép bài từ repo nhóm khác hoặc dùng nhãn/mô hình dự đoán có sẵn thay cho gán tay sẽ bị **0 điểm** theo [RULES.md](RULES.md).
