# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 | 4 → 5 | 16 | Xe đỗ lề phải (23,5; 6,5) | Đã thống nhất là `Car` theo frame gối; sửa nhãn và cuboid trong `5.json`. | Đã sửa |
| P1 | 4 → 5 | 16 | Nhiều vật | Đã bổ sung Van xanh (26; 4), 3 người bên phải x≈30 và 2 người bên trái (24,6; 8,8) theo frame gối. Bỏ các box x≈13–17 nằm phía sau camera; giữ Truck giữa đường, có điểm LiDAR và hiện rõ trên ảnh. | Đã sửa |
| P1 | 4 → 5 | 16 | Van xanh (26,2; 3,9) | Đã hạ tâm z từ 0,615 xuống 0,455 m trong `5.json`; đáy −0,520 m, khớp `4.json` và mặt đường LiDAR lân cận. | Đã sửa |
| P1 | 4 → 5 | 16 | Hai người xa x≈50 | `4.json` vừa bỏ, `5.json` đang giữ. Mỗi cuboid có 21–25 điểm LiDAR; ảnh cho thấy hai người ở xa, khoảng cách đến xe ghi hình ước 36–37 m. Cần Việt Anh chốt theo ngưỡng 40 m rồi Hân và Phong đồng bộ. | Chưa |
| P1 | 4 → 5 | 18–24 | Truck giữa đường | Đã kiểm lại mốc 40 m: x=40,6–46,9 là tọa độ trong PCD, không phải khoảng cách tới xe ghi hình. Truck hiện trên ảnh và cách xe ghi hình ước khoảng 22–24 m; giữ cuboid. | Đã sửa |
| P1 | 4 → 5 | 19–22 | Van lề phải | Đã sửa phân lớp: xe đỗ tại (23,5; 6,5) là `Car`, xe xanh đang tiến lại là `Van`. Hạ đáy các cuboid theo mặt đường LiDAR; bỏ Car đỗ khi ra khỏi ảnh. | Đã sửa |
| P1 | 5 → 1 | 0–3 | 32 box `x < 0` (24 Pedestrian, 8 Cyclist) | Các box nằm phía sau xe ghi hình, không hiện trong ảnh camera `rgb`; đã xóa toàn bộ box ngoài vùng camera. | Đã sửa |
| P1 | 5 → 1 | 2–3 | Van ngược chiều `(39,15; 3,30)` & `(38,31; 3,43)` | Đang gán `Car`, đã đổi sang `Van` theo `QUYET_DINH.md` (frame 0–1 ngoài 40 m nên không gán). | Đã sửa |
| P1 | 5 → 1 | 3 | Pedestrian `(12,08; -8,04)` | Đáy box cao hơn mặt đất ~0,77 m; đã hạ đáy sát mặt đường (`z_bot = -1,67`). Thuộc tính `truncated` giữ `không` (hoặc kiểm tra thêm nếu cắt mép ảnh). | Đã sửa |
| P1 | 5 → 1 | 3 | Pedestrian sát mép phải `(12,31; -8,21)` sau khi Việt Anh sửa | Ảnh `rgb` cho thấy người ngoài cùng bên phải bị cắt một phần ở mép ảnh, nhưng `1.json` vẫn để `truncated = không`. Theo `GUIDELINE.md`, cần Việt Anh kiểm lại và đặt `truncated = có` nếu đúng cùng vật. | Chưa |
| P1 | 3 → 4 | 11–15 | Truck giữa đường `(35,3; 0,3)` (f=11) | `4.json` đang bỏ sót `Truck` ở các frame 11–15 (chỉ mới gán ở frame 16); cần bổ sung cho đủ theo Quyết định #1 trong `QUYET_DINH.md` và khớp frame gối 11. | Chưa |
| P1 | 3 → 4 | 11 | 7 Pedestrian tại frame gối | `ghep.py` báo 7 chỗ lệch kích thước >15%, trong đó 2 chỗ còn lệch hướng 23–25°. Ba người ở x≈32 có chiều dài box trong `3.json` 0,92–0,99 m, trong `4.json` 0,55–0,62 m; box rộng hơn chỉ chứa thêm 1–3 điểm LiDAR. Người ở (22; −9) chỉ có 4 điểm trong box `3.json`, so với 95 điểm trong box `4.json`. Phú và Hân cần mở frame 11, kiểm Side/Top và thống nhất kích thước, hướng. | Chưa |
