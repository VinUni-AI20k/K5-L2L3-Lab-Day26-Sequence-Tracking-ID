# Báo cáo nhóm — Day 26

## 1. Thông tin nhóm

- Tên nhóm: N36 (K5 · L2)
- Số thành viên: 5 (khúc 0–3, 3–7, 7–11, 11–16, 16–24; gối tại frame 3, 7, 11, 16)
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

## 2. Quy trình phối hợp và hiệu chỉnh

`QUYET_DINH.md` ghi chín quy ước đã được nhóm chốt: cách phân lớp `Truck`/`Van`/`Cyclist`, xử lý vật bị cắt hoặc che khuất, ngưỡng 40 m và tối thiểu 10 điểm LiDAR, cách giữ `gid` khi vật bị che, ổn định kích thước theo Track và cách xử lý người nhìn thấy trên ảnh nhưng không đủ điểm LiDAR. Nhóm không lưu số đếm bất đồng riêng của bước hiệu chỉnh frame 0 và 12; các quyết định đồng thuận và ca khó được lưu trực tiếp trong `QUYET_DINH.md` và `KIEM_CHEO.md`.

Cả năm file cá nhân Phase 1 đã có trong repo. Bản ghép `nop_bai/p1/nhom.json` chứa 281 cuboid trên đủ 25 frame; công cụ tự kiểm Phase 1 báo 0 lỗi và 0 cảnh báo.

## 3. Số liệu bất đồng trước và sau xử lý

Ghi số dòng trong `khac_biet_p1.csv` và `khac_biet_p2.csv` ở lần ghép đầu tiên và sau khi cả nhóm sửa xong:

| Phase | Số dòng bất đồng ban đầu | Số dòng sau khi xử lý | Loại lỗi gặp nhiều nhất |
|---|---:|---:|---|
| Phase 1 (`khac_biet_p1.csv`) | 66 (tính lại bằng `ghep.py` trên `nop_bai/p1/goc/`) | 0 (tính lại bằng `ghep.py`) | Có/không vật (43), kích thước lệch quá 15% (17), khác lớp (5), hướng (1) |
| Phase 2 (`khac_biet_p2.csv`) | Không có: năm khúc được tạo cùng lúc từ một bộ Track, không phải năm bản độc lập | 0 | Không áp dụng |

Kiểm riêng frame 11: cặp người 3–4 có 10 dòng khác biệt trước khi Phú sửa (một chỗ lệch kích thước Truck, bảy chỗ lệch kích thước Pedestrian và hai chỗ lệch hướng), hiện còn 0 dòng. Tại frame 16, Hân đã thêm hai Pedestrian x≈50 và đồng bộ tâm Truck x=39,31 với Phong. Kiểm lại toàn bộ bốn frame gối 3, 7, 11, 16 bằng `ghep.py` cho kết quả 0 khác biệt. Con số 66 được tính lại từ bản gốc trong `goc/`, theo cặp: 1–2 có 22 dòng, 2–3 có 13, 3–4 có 15, 4–5 có 16.

**Phase 2.** Nguyễn Việt Anh gộp Track và cấp `gid` 1–18 cho khúc 0–3; các thành viên tiếp tục nhận ID tại frame gối và rà đúng khúc được phân công. Nhóm đối chiếu Track với cuboid Phase 1, ảnh camera và LiDAR, sau đó sửa các trường hợp sót vật, sai hướng, kích thước chưa ổn định và occlusion như ghi trong `KIEM_CHEO.md`. Bản ghép cuối có 20 Track, 331 khối, trong đó 19 khối Occluded; bốn frame gối và báo cáo ghép đều còn 0 bất đồng. Từng thành viên đã rà lại khúc của mình trước khi chốt bộ tệp trong `nop_bai/p2/` và `nop_bai/p2/goc/`.

## 4. Ba ca khó nhất

Nêu 3 trường hợp khó nhất nhóm gặp phải (ghi rõ frame, vật / `gid`, các ý kiến khác nhau, cách nhóm chốt và lý do):

1. **Frame 16, hai Pedestrian xa x≈50:** Hân ban đầu bỏ, Phong giữ. Mỗi cuboid trong file Phong có 21–25 điểm LiDAR; ảnh có hai người ở xa, khoảng cách từ xe ghi hình ước 36–37 m nhưng chưa có calibration để đo chính xác. Việt Anh chốt giữ theo ngưỡng của nhóm; Hân đã bổ sung hai box vào file frame gối.
2. **Frame 11–16, Truck giữa đường và kích thước người đi bộ:** `QUYET_DINH.md` chốt xe trắng/đỏ là Truck xuyên suốt. Hân đã bổ sung Truck frame 11–15; Phú đã sửa kích thước/đáy Truck và đồng bộ bảy Pedestrian ở frame 11 với Hân. Phong căn lại tâm Truck f16–24 theo vị trí mặt sau đo trên LiDAR; Hân đã chỉnh frame 16 cùng tâm x=39,31. Kiểm tra bằng `ghep.py` cho frame gối 11 và 16 đều còn 0 khác biệt.
3. **Frame 0–3, vật ngoài ảnh và Van ngược chiều:** Phong kiểm chéo file Việt Anh; biên bản ghi 32 box có x<0 đã được bỏ sau khi đối chiếu ảnh, hai xe frame 2–3 được đổi từ Car sang Van, đáy và thuộc tính `truncated` của Pedestrian sát mép phải frame 3 đã được sửa. Bản ghép Phase 1 hiện không còn khác biệt tại frame gối 3.

## 5. Tổng hợp đóng góp

Chi tiết đóng góp của từng thành viên nằm trong [TEAM.md](../../TEAM.md) và các tệp `report/team/<MSSV>_<HoTen>.md`.

## 6. Nếu làm lại (đề xuất bổ sung guideline)

Những quy ước nào nhóm thấy nên bổ sung vào `GUIDELINE.md` hoặc quy trình kiểm chéo để giảm sai lệch giữa các thành viên:

Nên ghi rõ hệ tọa độ của PCD và cách ước lượng vị trí xe ghi hình trước khi áp dụng ngưỡng 40 m; trị tuyệt đối của tọa độ x không phải khoảng cách tới xe. Với frame gối, nên thống nhất danh sách vật và lớp trước, sau đó rà kích thước, hướng, cao độ trên cùng hình chiếu Top/Side/Front. Các ca chưa có calibration hoặc còn bất đồng cần để trạng thái chưa chốt trong `KIEM_CHEO.md` cho đến khi người giữ guideline quyết định.
