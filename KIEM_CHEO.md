# Biên bản kiểm chéo

| Phase | Người kiểm → chủ khúc | Frame | Vật | Vấn đề | Đã sửa |
|---|---|---|---|---|---|
| P1 | 4 → 5 | 16 | Xe đỗ lề phải (23,5; 6,5) | Đã thống nhất là `Car` theo frame gối; sửa nhãn và cuboid trong `5.json`. | Đã sửa |
| P1 | 4 → 5 | 16 | Nhiều vật | Đã bổ sung Van xanh (26; 4), 3 người bên phải x≈30 và 2 người bên trái (24,6; 8,8) theo frame gối. Bỏ các box x≈13–17 nằm phía sau camera; giữ Truck giữa đường, có điểm LiDAR và hiện rõ trên ảnh. | Đã sửa |
| P1 | 4 → 5 | 18–24 | Truck giữa đường | Đã kiểm lại mốc 40 m: x=40,6–46,9 là tọa độ trong PCD, không phải khoảng cách tới xe ghi hình. Truck hiện trên ảnh và cách xe ghi hình ước khoảng 22–24 m; giữ cuboid. | Đã sửa |
| P1 | 4 → 5 | 19–22 | Van lề phải | Đã sửa phân lớp: xe đỗ tại (23,5; 6,5) là `Car`, xe xanh đang tiến lại là `Van`. Hạ đáy các cuboid theo mặt đường LiDAR; bỏ Car đỗ khi ra khỏi ảnh. | Đã sửa |
