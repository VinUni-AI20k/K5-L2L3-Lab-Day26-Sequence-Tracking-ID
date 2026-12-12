# Báo cáo nhóm — Day 26

## 1. Thông tin nhóm

- Tên nhóm: N36 (K5 · L2)
- Số thành viên: 5 (khúc 0–3, 3–7, 7–11, 11–16, 16–24; gối tại frame 3, 7, 11, 16)
- Thành viên, MSSV, khúc frame và vai trò: xem [TEAM.md](../../TEAM.md)

## 2. Quy trình phối hợp và hiệu chỉnh

`QUYET_DINH.md` hiện ghi sáu quy ước: xe trắng/đỏ đi giữa đường là `Truck`, VW Transporter xanh là `Van`, chỉ gán `Cyclist` khi có người đang ngồi trên xe, vật bị cắt mép ảnh vẫn gán nếu đủ điều kiện, đánh dấu mức che khuất, và chỉ giữ vật trong 40 m từ xe ghi hình với ít nhất 10 điểm LiDAR. Repo chưa có số liệu đếm bất đồng ban đầu của buổi hiệu chỉnh frame 0 và 12; cần bổ sung từ ghi chép của các thành viên trước khi nộp.

Các khúc Phase 1 đã có trong repo: người 1 (frame 0–3), người 3 (7–11), người 4 (11–16) và người 5 (16–24). Đang chờ `p1/2.json` của người 2 để ghép đủ chuỗi.

## 3. Số liệu bất đồng trước và sau xử lý

Ghi số dòng trong `khac_biet_p1.csv` và `khac_biet_p2.csv` ở lần ghép đầu tiên và sau khi cả nhóm sửa xong:

| Phase | Số dòng bất đồng ban đầu | Số dòng sau khi xử lý | Loại lỗi gặp nhiều nhất |
|---|---:|---:|---|
| Phase 1 (`khac_biet_p1.csv`) | Chưa có: thiếu `p1/2.json` | Chưa có | Chưa thể kết luận |
| Phase 2 (`khac_biet_p2.csv`) | Chưa có dữ liệu Phase 2 | Chưa có | Chưa thể kết luận |

Kiểm riêng hai frame gối đang có dữ liệu: tại frame 11, cặp người 3–4 còn 10 dòng khác biệt (một Truck thiếu, bảy chỗ lệch kích thước Pedestrian và hai chỗ lệch hướng); tại frame 16, cặp người 4–5 còn hai Pedestrian ở x≈50 cần chốt. Đây chưa phải số liệu của `khac_biet_p1.csv` toàn nhóm.

## 4. Ba ca khó nhất

Nêu 3 trường hợp khó nhất nhóm gặp phải (ghi rõ frame, vật / `gid`, các ý kiến khác nhau, cách nhóm chốt và lý do):

1. **Frame 16, hai Pedestrian xa x≈50:** Hân bỏ, Phong giữ. Mỗi cuboid trong file Phong có 21–25 điểm LiDAR; ảnh có hai người ở xa, khoảng cách từ xe ghi hình ước 36–37 m nhưng chưa có calibration để đo chính xác. Chờ Việt Anh chốt rồi đồng bộ hai file ở frame gối và rà các frame tiếp theo.
2. **Frame 11–16, Truck giữa đường và kích thước người đi bộ:** `QUYET_DINH.md` chốt xe trắng/đỏ là Truck xuyên suốt; file Hân hiện mới có Truck ở frame 16, còn thiếu frame 11–15. Tại frame gối 11 còn bảy chỗ lệch kích thước Pedestrian >15% và hai chỗ lệch hướng 23–25° giữa Phú và Hân; hai người cần kiểm hình chiếu 3D và thống nhất.
3. **Frame 0–3, vật ngoài ảnh và Van ngược chiều:** Phong kiểm chéo file Việt Anh; biên bản ghi 32 box có x<0 đã được bỏ sau khi đối chiếu ảnh, hai xe frame 2–3 được đổi từ Car sang Van, và đáy một Pedestrian frame 3 được hạ. Thuộc tính `truncated` của người sát mép phải frame 3 vẫn cần kiểm lại. Cần đối chiếu kết quả khi ghép cả nhóm.

## 5. Tổng hợp đóng góp

Chi tiết đóng góp của từng thành viên nằm trong [TEAM.md](../../TEAM.md) và các tệp `report/team/<MSSV>_<HoTen>.md`.

## 6. Nếu làm lại (đề xuất bổ sung guideline)

Những quy ước nào nhóm thấy nên bổ sung vào `GUIDELINE.md` hoặc quy trình kiểm chéo để giảm sai lệch giữa các thành viên:

Nên ghi rõ hệ tọa độ của PCD và cách ước lượng vị trí xe ghi hình trước khi áp dụng ngưỡng 40 m; trị tuyệt đối của tọa độ x không phải khoảng cách tới xe. Với frame gối, nên thống nhất danh sách vật và lớp trước, sau đó rà kích thước, hướng, cao độ trên cùng hình chiếu Top/Side/Front. Các ca chưa có calibration hoặc còn bất đồng cần để trạng thái chưa chốt trong `KIEM_CHEO.md` cho đến khi người giữ guideline quyết định.
