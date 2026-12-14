# Báo cáo nhóm — Day 26

## 1. Thông tin nhóm

- Tên nhóm: Nhóm 01 (Lớp K5-L23)
- Số thành viên: 5
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

## 2. Quy trình phối hợp và hiệu chỉnh

Cả 5 thành viên cài đặt và mở chuỗi 25 frame LiDAR + ảnh camera trên CVAT local từ `cvat/d26_nhom_backup.zip`, sau đó gán độc lập hai frame mẫu **frame 0** và **frame 12** để đối chiếu trước khi tách khúc:

- Ban đầu các thành viên còn chênh lệch về việc gán vật nằm ngoài ảnh camera 2D (`x < 0` phía sau xe hoặc vật đã trôi khỏi mép trái/phải ảnh), gán xe buýt (`Bus`) thành `Truck`, ngưỡng khoảng cách 40 m và cách xác định hướng/kích thước cụm người đi bộ ở xa (`30–35 m`).
- Cả nhóm đã thống nhất bám sát `GUIDELINE.md` (chỉ gán vật thấy trên ảnh camera 2D, ≤ 40 m, ≥ 10 điểm LiDAR, bỏ qua xe buýt ngoài 5 lớp) và ghi nhận 10 quyết định đồng thuận trong `QUYET_DINH.md` (#1–#10) cùng biên bản kiểm chéo vòng tròn (`Dũng → Quang → Trại → Hương → Hùng → Dũng`) trong `KIEM_CHEO.md`.
- Ở Phase 2, nhóm thực hiện nối Track song song trong từng khúc trên bản ghép chốt Phase 1, sau đó bàn giao `gid` tuần tự theo đúng dây chuyền `Dũng (1–15) → Quang (1–15) → Trại (+16) → Hương (1–16) → Hùng (+17)` qua `SO_ID.csv`.

## 3. Số liệu bất đồng trước và sau xử lý

Số dòng báo cáo trong `khac_biet_p1.csv` và `khac_biet_p2.csv` khi ghép bằng `tools/ghep.py` ở lần ghép đầu tiên và sau khi xử lý:

| Phase | Số dòng bất đồng ban đầu | Số dòng sau khi xử lý | Loại lỗi gặp nhiều nhất |
|---|---:|---:|---|
| Phase 1 (`khac_biet_p1.csv`) | 70 | 37 | Thiếu/thừa vật (34 dòng ban đầu do gán nhầm vật `x < 0` và vật ngoài mép ảnh 2D), lệch kích thước > 15% (20 dòng) và lệch hướng > 15° (15 dòng); sau xử lý giảm còn 37 dòng chủ yếu là chênh lệch kích thước nhỏ đã chốt đồng thuận trong `QUYET_DINH.md` (#5, #7, #8, #9) |
| Phase 2 (`khac_biet_p2.csv`) | 23 | 19 | Lần ghép đầu có 4 lỗi `gid` tại khúc cuối (`thiếu gid` ở `Car 2`, tráo `gid 7/9` ở cụm Pedestrian lề phải) và 19 chênh lệch kích thước > 15%; sau khi sửa đã đạt **0 lỗi `gid`**, 0 lỗi hướng, 0 thiếu/thừa vật, ghép trọn vẹn **17 Track (`gid 1–17`)** xuyên suốt 25 frame |

## 4. Ba ca khó nhất

1. **Vật nằm trong point cloud nhưng đã ra ngoài ảnh camera 2D hoặc phía sau xe (`x < 0`) tại F0–3 và F16–24 (`Car @(15.4, 6.4)`, `Cyclist @(12.9, 4.1)`, cụm 6 `Pedestrian` góc dưới phải và 4 `Pedestrian` `x < 0`):** Ban đầu người gán nhìn chủ yếu vào point cloud 3D nên gán thừa nhiều vật không có trên ảnh 2D. Nhóm đã đối chiếu trực tiếp ảnh camera từng frame theo `GUIDELINE.md`, xóa toàn bộ khối ngoài vùng camera 2D (ghi nhận ở PR #8, #13, #21 và `KIEM_CHEO.md`), giúp tổng số khối hợp lệ gọn từ 368 xuống 256 Cuboid.
2. **Xe bị che khuất tạm thời và xe buýt ngoài 5 lớp tại F11–24 (`Truck/Bus` và `Car gid = 16 @(31.4, 6.4)`):** Ban đầu có ý kiến gán xe buýt thành `Truck` và bỏ sót `Car @(31.4, 6.4)` do bị `Van gid = 4` che quá nửa ở F16 rồi che kín ở F17–21. Nhóm đối chiếu ảnh camera và guideline: xóa bỏ xe buýt ngoài 5 lớp, đồng thuận giữ `Car (31.4, 6.4)` tại frame gối 16 (Quyết định #9) để nối liền một Track duy nhất `gid = 16` từ F8 đến F24.
3. **Phân biệt `Outside` với `Occluded` và đồng nhất kích thước/hướng tại frame gối (`Pedestrian gid = 10` tại F4–F6 và cụm 3 `Pedestrian gid = 7, 8, 9` tại F3, F11, F16):** Với `gid = 10`, nhóm xác minh vật thực sự ra khỏi vùng ở F4 rồi quay lại F5–F6 nên thống nhất giữ `Outside` F4 và dùng chung một `gid = 10` (Quyết định #10). Với cụm 3 `Pedestrian`, nhóm đối chiếu hướng di chuyển thực tế để sửa lỗi quay ngược 180° và chuẩn hóa kích thước Track sau QC ở Phase 2.

## 5. Tổng hợp đóng góp

Chi tiết đóng góp của từng thành viên nằm trong [TEAM.md](../../TEAM.md) và các tệp `report/team/<MSSV>_<HoTen>.md`.

## 6. Nếu làm lại (đề xuất bổ sung guideline)

1. **Bổ sung bước kiểm tra vùng nhìn camera 2D (FOV) ngay trong buổi hiệu chỉnh F0/F12:** Quy ước rõ không gán bất kỳ vật nào có `x < 0` hoặc đã vượt ra ngoài mép ảnh 2D để tránh lệch số lượng vật ở các frame gối.
2. **Chốt sớm bảng kích thước chuẩn theo từng vật cố định trước khi tách khúc:** Ví dụ thống nhất kích thước mẫu cho cụm `Pedestrian` (`0,7–0,8 m`), `Car`, `Van` và kiểm tra mặt Side ngay sau khi vẽ xong frame đầu mỗi khúc để giảm mạnh số dòng lệch kích thước > 15% khi ghép.
3. **Liệt kê rõ danh sách vật ngoài 5 lớp thường gặp (như xe buýt `Bus`, xe đạp dựng không người) và quy trình kiểm `tools/ghep.py --track` sớm tại từng điểm nối** ngay khi hoàn thành xong mỗi khúc để tránh tráo hoặc thiếu `gid`.
