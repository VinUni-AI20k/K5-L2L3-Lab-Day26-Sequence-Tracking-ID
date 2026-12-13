# Báo cáo nhóm — Day 26

## 1. Thông tin nhóm

- Tên nhóm: VietThinhHungLong (lớp K5-L2)
- Số thành viên: 5
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

## 2. Quy trình phối hợp và hiệu chỉnh

Các quy ước chốt của nhóm về phân lớp xe buýt (`gid=8` → `Truck`), cụm người đi bộ (`gid=9`), vật vượt ngưỡng 40 m (`gid=8`, `gid=19`) và ngưỡng khớp frame gối đã được ghi nhận trong [QUYET_DINH.md](../../QUYET_DINH.md). Biên bản kiểm chéo vòng tròn (đủ 5 cặp 1 → 2 … 5 → 1; ba cặp 1 → 2, 2 → 3, 3 → 4 đối chiếu frame gối, khớp hoàn toàn) được lưu tại [KIEM_CHEO.md](../../KIEM_CHEO.md).

Kết quả kỹ thuật hiện có:

| Hạng mục | Số liệu đo từ file nộp |
|---|---|
| Phase 1, cuboid mỗi khúc (1→5) | 53 / 63 / 53 / 51 / 75 |
| Phase 1, ghép nhóm (`nop_bai/p1/nhom.json`) | 253 cuboid |
| Phase 2, đối tượng có `gid` mỗi khúc (1→5) | 14 / 15 / 13 / 11 / 12 |
| Phase 2, ghép nhóm (`nop_bai/p2/nhom.json`) | 22 Track (`gid` 1–18, 20–23; `gid=19` đã loại do xác minh là cột) |
| Kiểm tra 4 frame gối (`3`, `7`, `11`, `16`) | Khớp 14/14, 11/11, 10/10, 7/7; lệch tâm `0,000 m`, kích thước `0,0%`, hướng `0,0°` |

Khúc frame của 5 tệp cá nhân đúng bảng nhóm 5 người trong `PHOI_HOP.md` (0–3, 3–7, 7–11, 11–16, 16–24).

## 3. Số liệu bất đồng trước và sau xử lý

"Trước" là ghép các bản gốc `nop_bai/p<k>/goc/1..5.json` (trạng thái trước kiểm chéo); "sau" là ghép `nop_bai/p<k>/1..5.json`. Cả hai đều chạy bằng `tools/ghep.py` (lệnh ở cuối mục).

| Phase | Dòng `khac_biet` trước | Dòng `khac_biet` sau | Khối / Track trước → sau | Thay đổi sau kiểm chéo |
|---|---:|---:|---|---|
| Phase 1 | 0 | 0 | 234 → 253 cuboid | Chỉ khúc 5 (16–24): +27 khối thiếu (2 Pedestrian cạnh `gid=9`, 1 Car đỗ `(38.2, 6.4)`, `gid=16` f17, `gid=20` f17–20), −8 khối `gid=19` (cột), đặt lại 2 khối `gid=14` f22–23 |
| Phase 2 | 0 | 0 | 20 → 22 Track | Thêm `gid=21`, `22`, `23`; bỏ `gid=19`; `gid=20` kéo về f17 |

Loại lỗi gặp nhiều nhất: **thiếu vật** trong khúc 5 (27/37 khối thay đổi). `khac_biet_*.csv` chỉ so các frame gối, nên báo 0 dòng cả trước lẫn sau: 4 frame gối đã khớp ngay từ bản gốc. Các lỗi trên do kiểm chéo 4 → 5 phát hiện, không do công cụ ghép (chi tiết trong `KIEM_CHEO.md`). Khúc 1–4: bản gốc trùng bản sau, không có sửa.

```bash
python3 tools/ghep.py nop_bai/p1/goc/{1,2,3,4,5}.json --goc cvat/d26_nhom_backup.zip --ra /tmp/goc_p1.zip --bao-cao /tmp/goc_kb_p1.csv
python3 tools/ghep.py nop_bai/p2/goc/{1,2,3,4,5}.json --goc cvat/d26_nhom_backup.zip --ra /tmp/goc_p2.zip --bao-cao /tmp/goc_kb_p2.csv --track
```

## 4. Ba ca khó nhất

1. **Cụm người đi bộ `gid=9` (frame 0–24):** ảnh camera thấy nhiều người đi cùng nhau, điểm LiDAR tách thành các cụm cách nhau khoảng 0,75 m. Nhóm chốt giữ 1 Track `gid=9` để 5 khúc đồng bộ (`QUYET_DINH.md` #2); hai người đi riêng cạnh cụm từ frame 17 được gán thêm `gid=21`, `gid=22` sau kiểm chéo.
2. **Vật xa và vật nghi ngờ:** `gid=8` (xe buýt, gán `Truck` vì không có lớp Bus) đi ra quá 40 m nhưng vẫn giữ Track; `gid=19` tại ~53 m được xác định là cột và đã xóa (`QUYET_DINH.md` #1, #3).
3. **Hai xe đỗ `gid=4` và `gid=5`:** hai hộp chồng mép khoảng 0,5 m; hướng `gid=4` (`rz` ≈ 0,06 rad) có thể ngược 180° so với ảnh camera. Lần kiểm chéo 5 → 1 giữ nguyên để 5 khúc thống nhất. **Rủi ro còn mở:** nếu hướng thực sự ngược thì C1 sẽ bị trừ ở tiêu chí hướng (≤ 15°); nhóm cần mở CVAT đối chiếu ảnh camera trước khi nộp.

## 5. Tổng hợp đóng góp

Chi tiết đóng góp của từng thành viên nằm trong [TEAM.md](../../TEAM.md) và các tệp `report/team/<MSSV>_<HoTen>.md`.

## 6. Nếu làm lại (đề xuất bổ sung guideline)

- Nêu rõ giới hạn 40 m tính từ xe ghi hình (dữ liệu dùng tọa độ cố định, xe chạy tới ~19 m) và theo tâm hay mép hộp.
- Nêu quy ước về cao độ đáy hộp khi mặt đường dốc, để tránh hộp lơ lửng hoặc ăn xuống đất.
- Chốt kích thước chuẩn cho Pedestrian (các hộp hiện dao động rộng–dài 0,55–0,85 m) trước khi chia khúc.
