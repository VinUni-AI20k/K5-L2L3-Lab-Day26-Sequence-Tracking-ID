# Bản tracking nháp hỗ trợ rà soát STT5

Theo yêu cầu của Khôi, trợ lý đã tạo bản nháp trên CVAT local task `67`, lấy 67 cuboid từ bản QC của Manh `QC_Thuong_P1_da_sua.zip` (SHA-256 `e5142f421484b7c018b7c167024435bfb3b8b755bb395998eb8b30fbd604e5d5`). Bản xuất nháp là `report/qc/p2_5_nhap_tu_dong.json`, SHA-256 `be46445910f1fc0a759f750e0567c7b2008426735f0c22f33323bfe5505dfb1d`; không phải `nop_bai/p2/5.json` hoặc bản gốc cá nhân. Các Track mang `source=auto` để ghi rõ nguồn tạo. Bài lab có quy định thành viên phải tự quyết định và gán nhãn, không dùng auto-annotation; bản nháp này không đủ điều kiện coi là bài nộp cá nhân.

Tệp `QC_Thuong_P1.export.json` do Khôi cung cấp là metadata xuất, không chứa annotation; nó khai báo 67 Shape, 0 Track và SHA-256 `26f4ec2f7279ea6adda0b04536a8e075f94f763ff8d4f9b5088bcab7a8420eb0` cho tệp dữ liệu. Sau đó Khôi cung cấp `Thuong_da_sua.json` với đúng SHA-256 đó. Đối chiếu từng Shape theo frame và vị trí cho thấy cả 67 Shape trùng toàn bộ trường annotation với `annotations.json` trong ZIP QC đang dùng, không có Shape nào thiếu hoặc thêm. Vì vậy task `67` đã được tạo từ cùng nội dung QC; tệp này là P1 của Thường, không phải P2 của Manh.

## Cách tạo và giới hạn

- Ghép cuboid theo vị trí, lớp và mô tả trong `SO_ID.csv`, tham khảo khúc trước; giữ nguyên toàn bộ tọa độ, kích thước và thuộc tính của 67 box trong bản QC. Đối chiếu tập hình học trước/sau trùng nhau.
- Tạo 10 Track: `gid` 2 (16–20), 3 (21–24), 4 (16–22), 5 (16–24), 13 và 14 (16–19), 15, 16 và 17 (16–24), 18 (18–24). Tại frame liền sau box cuối ở các Track kết thúc trước frame 24, đặt `Outside` tạm để không tự sinh box; trạng thái này cần kiểm chứng trực quan, không phải kết luận vật đã rời vùng.
- Hai người `gid=13/14` gán theo mô tả bên tòa nhà và thứ tự hai cụm điểm. Box của Manh ở frame 16 bị lệch khỏi hai cụm; phép ghép tâm tại frame này có thể đảo hai người. Cần đối chiếu ảnh và chuyển động, nhất là ranh giới frame 16, để xác nhận danh tính.
- `gid=3` không có box frame 16–20 trong bản QC; sổ ID ghi xe bị khuất. Bản nháp chỉ bắt đầu Track tại frame 21, không khẳng định xe `Outside` hay đã che hoàn toàn trong 16–20. Cần đối chiếu với Manh và quy tắc Occluded/Outside trước khi ghép các khúc.
- Chưa có P2 của Manh trong repo nên chưa kiểm chứng được `gid`, hình học hoặc trạng thái tại frame gối 16. Chênh lệch P1 ở frame này vẫn tồn tại.

Rà thêm ảnh RGB gốc frame 16, 19, 20 và 21: ở frame 16 có hai người gần mép trái ảnh, một người mặc tối màu và một người mặc sáng màu, phù hợp sơ bộ với mô tả `gid=13/14` trong sổ. Ở frame 19–20, xe xanh chiếm phần lớn bên trái ảnh; ảnh đơn không đủ xác định hai người đã ra khỏi vùng hay đang bị che. Chưa có phép chiếu để khẳng định hai người trong ảnh tương ứng chính xác hai cuboid này. Vì vậy `Outside` tại frame 20 của hai Track chỉ là trạng thái tạm trong bản nháp và cần rà trực tiếp trên CVAT; không coi đó là kết luận đã ra khỏi vùng.

## Rà tự động sơ bộ

Mỗi box trong frame 16–24 chứa ít nhất 10 điểm LiDAR thô trong cuboid. Điểm có thể thuộc mặt đường hoặc vật khác; phép đếm không xác nhận điểm thực sự thuộc vật, độ ôm hoặc sự hiện diện trong ảnh.

Các khoảng thay đổi kích thước lớn nhất giữa các keyframe (dài × rộng × cao, mét): `gid=2` 0,634 × 0,112 × 0,075; `gid=3` 0,816 × 0,217 × 0,032; `gid=4` 0,205 × 0,368 × 0,081; `gid=5` 0 × 0,015 × 0,106; `gid=13` 0,085 × 0,098 × 0; `gid=14` 0 × 0,014 × 0,085; `gid=15` 0 × 0,031 × 0,119; `gid=16` 0 × 0,016 × 0,069; `gid=17` 0 × 0 × 0; `gid=18` 1,439 × 0,056 × 0,090. Guideline yêu cầu kích thước ổn định; cần người gán chọn kích thước đúng và rà lại mặt đất, không chỉ dùng các con số này để sửa.

**Chưa hoàn thành:** gán tay và xác nhận theo quy định bài, kiểm tra ID/màu và các trạng thái, thống nhất với Manh tại frame 16, xuất bản cá nhân đúng quy trình, và xác nhận kết quả kiểm chéo với Quang/QC.
