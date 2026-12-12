# Rà dữ liệu P2 của Quang cho lượt kiểm chéo STT5

Lượt rà bằng công cụ do trợ lý thực hiện theo yêu cầu Khôi; đây là kết quả sàng lọc dữ liệu, chưa phải xác nhận trực quan của Thường, Quang hay QC. Nguồn `nop_bai/p2/1.json`, SHA-256 `02d417934d78623ea7527e1cbc840654181db376bf0f30fb008fd4f4024a9056`; đối chiếu với `nop_bai/p1/1.json`, `SO_ID.csv` và point cloud trong `cvat/d26_nhom_backup.zip`.

- P2 có 17 Track, không có Shape. Mỗi frame 0–3 có 17 box hiện, không có `gid` trống hoặc trùng trong frame; lớp của các `gid` phù hợp sổ ID. Kích thước keyframe của mỗi Track trong đoạn không thay đổi quá 0,01 m.
- Ghép một-một theo tâm giữa P1 và P2 trong từng frame 0–3 được 17/17 cặp. Không cặp nào lệch tâm quá 0,3 m, kích thước quá 15% hoặc hướng quá 15°. Ghép gần nhau không chứng minh hai box cùng một vật ngoài đời.
- `gid=4` có lớp **Car** ở P2 trong frame 0–2, trong khi box ghép theo tâm trong P1 mang lớp **Truck**. Tại frame 3, cả hai là Car; lớp Car tại frame 3 đã được ghi nhận sửa theo review trong `KIEM_CHEO.md`. Quang cần xem trực tiếp và xác nhận lớp các frame 0–2; không tự coi sai khác là lỗi của P2.
- Đếm điểm LiDAR thô nằm trong từng cuboid P2: mọi box frame 0–3 đều có ít nhất 10 điểm trong hộp. Đây không phải số điểm đã xác định thuộc vật; không thay thế kiểm tra độ ôm, mặt đất hoặc che khuất.
- Ở frame gối 3, 17 cặp Quang–Khôi khớp lớp và `gid`; 11 cặp vẫn lệch kích thước quá 15%. Chi tiết và các giới hạn của phép so sánh ở `report/qc/kiem_cheo_p2_khoi_giang.md`. Riêng cyclist `gid=6`, Khôi chọn chiều dài 2,351 m; Quang đang dùng 1,269 m và cần xác nhận, xử lý trong phần của mình.

**Còn mở:** kiểm trực quan ID, màu instance, hình học, che khuất/Outside; chuyển phát hiện cho Quang và QC, sau đó chờ chủ khúc xác nhận đã xử lý. Chưa có bằng chứng các bước này đã thực hiện.
