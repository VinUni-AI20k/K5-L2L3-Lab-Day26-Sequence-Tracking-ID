# Sổ quyết định

| # | Frame, vật | Câu hỏi | Đã chốt | Người ghi |
|---|---|---|---|---|
| 1 | Quy trình Git | Dùng nhánh nào cho phần Quang? | Dùng `2A2-26` theo yêu cầu của Quang; đồng bộ bài nhóm từ `main`. | Quang — xác nhận trong trao đổi |
| 2 | Phối hợp P1 | Có chờ Giang mới làm các phần khác không? | Theo Quang: Giang có thể cập nhật sau; tiếp tục các việc độc lập và kiểm dữ liệu đã có. Hiện đã nhận đủ bài Giang/Thường. | Quang — xác nhận trong trao đổi |
| 3 | Frame 3, khối x≈38.4/y≈3.7 m | Truck hay Car? | Theo review STT5 trong `KIEM_CHEO.md`, đổi Truck → Car ở bản làm việc `p1/1.json`; bản gốc giữ nguyên. | STT5 review; áp dụng đúng nội dung review |
| 4 | Mốc P1 | Có khóa snapshot hiện tại không? | Quang yêu cầu khóa bản hiện tại bằng commit `Phase 1`/tag `phase-1`: 303 Shape, kiểm cấu trúc 0 lỗi, còn 24 chênh lệch QC. Giữ P1 nguyên trạng, tiếp tục sửa/làm Track ở P2; không ghi rằng QC đã xử lý hết. | Quang — yêu cầu trực tiếp trong trao đổi |
| 5 | Frame 03, xe buýt (bus) | Guideline chưa nêu cụ thể cách phân loại xe buýt. | Nhóm thống nhất gán xe buýt vào lớp `Van`. | Lê Tuấn Khôi |
| 6 | Cyclist `gid=6`, frame 3–11 | Chiều dài Track là 1,269 m hay 2,351 m? | Khôi chọn dùng 2,351 m. P2 của Khôi và Giang đã dùng chiều dài này; phần Giang giữ kích thước theo box frame 7 Khôi đã xác nhận. Quang đã áp dụng bộ 2,351 × 0,573 × 1,926 m cho toàn Track ở bản làm việc P2, giữ đáy từng keyframe và giữ nguyên bản gốc. | Lê Tuấn Khôi |
| 7 | P2 STT5, `gid=1, 7–12`, frame 16–24 | Có giữ các Track bổ sung của Khôi khi phạm vi cũ trong sổ ID kết thúc trước frame 16 không? | Khôi chọn giữ nguyên 7 Track. Sổ ID ghi phạm vi đến frame 24 theo dữ liệu STT5 và đánh dấu cần nhóm đối chiếu ảnh camera, danh tính và khoảng trống giữa các khúc; chưa coi đây là xác nhận của nhóm. | Lê Tuấn Khôi — xác nhận trong trao đổi |

## Còn chờ nhóm xác nhận

- Chưa có ghi nhận đồng thuận hiệu chỉnh frame **0 và 12**; Khôi cần bổ sung kết quả thực tế.
- Chiều dài Van ở frame gối 16 còn chênh giữa các thành viên; chờ nhóm xem camera/point cloud và chốt, chưa chọn thay nhóm.
