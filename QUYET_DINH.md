# Sổ quyết định

| # | Frame, vật | Câu hỏi | Đã chốt | Người ghi |
|---|---|---|---|---|
| 1 | Frame 0 & 12, xe thùng trắng/đỏ đi giữa đường phía trước | Dáng giống xe tải thùng / xe buýt nhỏ, nhưng bộ nhãn không có `Bus` thì gán lớp nào? | Gán `Truck`, thống nhất 1 lớp xuyên suốt 25 frame. | Việt Anh / Trần Anh Tùng |
| 2 | Frame 0 (xa) & 12 (gần), xe tối/xanh (VW Transporter) đi ngược chiều | Xe chở khách cỡ nhỏ đi ngược chiều gán `Car` hay `Van`? | Gán `Van` (minibus / xe thùng kín cỡ nhỏ). | Việt Anh / Trần Anh Tùng |
| 3 | Frame 0 & 12, giá để xe đạp & xe đạp dựng bên phải vs. người đạp xe bên trái (Frame 12) | Xe đạp dựng không người có gán `Cyclist` không? | Không gán xe đạp dựng hoặc giá để xe đạp; chỉ gán `Cyclist` cho người đang ngồi đạp xe ở làn trái (Frame 12). | Việt Anh / Trần Anh Tùng |
| 4 | Frame 12, `Car` đỗ cắt ở mép trái & `Pedestrian` cắt ở mép phải | Vật bị cắt một phần ở mép ảnh có gán không và lấy kích thước thế nào? | Còn trong 40 m và ≥ 10 điểm LiDAR thì vẫn gán, đặt `truncated = có`, giữ kích thước thật (không co khối theo đám điểm). | Việt Anh / Trần Anh Tùng |
| 5 | Frame 0 & 12, hàng `Car` đỗ nối đuôi lề trái & `Pedestrian` sau gốc cây bên trái | Vật bị che khuất một phần bởi xe trước, cây hoặc người khác xử lý thế nào? | Còn ≥ 10 điểm LiDAR thì vẫn gán, đặt `occlusion = 1` (che < 50%) hoặc `2` (che ≥ 50%); kích thước lấy theo frame nhìn rõ nhất. | Việt Anh / Trần Anh Tùng |
| 6 | Frame 0 & 12, nhóm `Pedestrian` xa cuối vỉa hè phải & xe xa sau `Truck` | Ranh giới ở xa dễ có người gán người bỏ thì cắt ở mức nào? | Chỉ gán khi ≤ 40 m và ≥ 10 điểm LiDAR; không chắc lớp hoặc kích thước thì đặt `uncertain = có`, dưới 10 điểm hoặc ngoài 40 m thì bỏ. | Việt Anh / Trần Anh Tùng |
| 7 | Frame 6–7 và 16–20 (gid 17), 11–17 (gid 18) | Xe đỗ bị Van che rồi hiện lại thì giữ ID hay cấp mới? | Giữ một Track và một `gid`; frame bị che đặt Occluded và giữ vị trí nội suy. | Chu Thiên Phú / Huỳnh Ngọc Gia Hân / Nguyễn Thanh Phong |
| 8 | gid 7, 8, 9, 14, 17, 18 | Các khúc dùng kích thước khác nhau cho cùng một xe, chọn số nào? | Dùng một kích thước ổn định cho cả Track, lấy theo frame có nhiều điểm LiDAR; khi chỉnh kích thước thì giữ mặt gần xe ghi hình và giữ đáy chạm mặt đường. | Chu Thiên Phú / Nguyễn Thanh Phong |
| 9 | Frame 20–24, hai người áo trắng sau hatchback gid 18 | Thấy trên ảnh nhưng LiDAR không rõ thì có gán không? | Không gán vì không xác định được tối thiểu 10 điểm LiDAR riêng cho từng người, thống nhất theo Quyết định #6. | Trần Anh Tùng / Nguyễn Thanh Phong |
