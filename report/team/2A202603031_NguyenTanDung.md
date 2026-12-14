# BÁO CÁO CÁ NHÂN – LAB DAY 26

## 1. Thông tin thành viên

- Họ và tên: Nguyễn Tấn Dũng
- MSSV: 2A202603031
- Nhóm: 01
- STT: 1
- Vai trò: Trưởng nhóm (Leader)
- Phạm vi phụ trách: Frame 0–3
- Chủ đề: Sequence Tracking ID

## 2. Nhiệm vụ được phân công

- Phân chia phạm vi annotation và kiểm chéo cho 5 thành viên.
- Quản lý repository, Pull Request và tiến độ thực hiện của nhóm.
- Thực hiện gán nhãn 3D Cuboid và Tracking trên frame 0–3.
- Khởi tạo Global ID và bàn giao tại frame gối F3.
- Kiểm chéo kết quả của thành viên Ngô Thị Minh Quang.
- Tổng hợp dữ liệu, kiểm tra sai lệch và điều phối xử lý lỗi giữa các thành viên.
- Kiểm tra điều kiện nộp bài của toàn nhóm.

## 3. Kết quả Phase 1

Thực hiện gán nhãn 3D Cuboid trên phạm vi được phân công, kiểm tra vị trí, kích thước, hướng xoay và thuộc tính của đối tượng.

Tiến hành kiểm chéo kết quả của thành viên 2, phối hợp thống nhất các sai lệch tại frame gối và ghi nhận phương án xử lý trong tài liệu của nhóm.

Với vai trò trưởng nhóm, tôi thực hiện tổng hợp dữ liệu của 5 thành viên, kiểm tra cấu trúc bài nộp và khóa kết quả Phase 1 trước khi chuyển sang Phase 2.

### Kết quả tổng hợp Phase 1 của nhóm

| Chỉ tiêu | Kết quả |
|---|---:|
| Số thành viên | 5 |
| Số frame | 25 |
| Tổng số Cuboid sau ghép | 256 |
| Số Track | 0 |
| Sai lệch ban đầu tại frame gối | 70 |
| Sai lệch sau kiểm chéo | 37 |
| Lỗi checkpoint | 0 |
| Trạng thái | PASS |

Các sai lệch còn lại tại frame gối được nhóm thống nhất và ghi nhận trước khi khóa Phase 1.

## 4. Kết quả Phase 2

Chuyển các Cuboid riêng lẻ thành Track trên phạm vi frame 0–3, xác định danh tính của từng đối tượng xuyên suốt chuỗi và cấp Global ID không trùng lặp.

### Kết quả cá nhân

| Chỉ tiêu | Kết quả |
|---|---:|
| Số frame phụ trách | 4 |
| Tổng số Track | 15 |
| Car | 2 |
| Van | 1 |
| Cyclist | 1 |
| Pedestrian | 11 |
| Global ID được cấp | 1–15 |
| Global ID trùng lặp | 0 |
| Shape rời trong phạm vi phụ trách | 0 |
| Track có biến động LWH trên 0,2 m trước sửa | 10 |
| Track có biến động LWH trên 0,2 m sau sửa | 0 |
| Track có kích thước nhất quán sau sửa | 15/15 |

Sau khi nhận phản hồi kiểm chéo từ thành viên Nguyễn Trọng Hùng, tôi thực hiện chuẩn hóa kích thước Length, Width và Height xuyên suốt các Track.

Trong quá trình điều chỉnh, giữ nguyên Global ID, class, hướng xoay và bảo toàn cao độ đáy Cuboid khi thay đổi chiều cao.

Kết quả sau kiểm chéo được cập nhật tại nop_bai/p2/1.json, đồng thời giữ nguyên dữ liệu gốc tại nop_bai/p2/goc/1.json.

## 5. Kiểm chéo và bàn giao

Thực hiện kiểm chéo dữ liệu của thành viên Ngô Thị Minh Quang trên phạm vi frame 3–7.

Các vấn đề được tập trung rà soát gồm:

- Tính nhất quán của Global ID và class.
- Biến động kích thước Cuboid xuyên suốt Track.
- Trạng thái Outside và tính liên tục của đối tượng.
- Sai lệch kích thước tại frame gối F3.

Sau khi đối chiếu, phát hiện 8 GID có sai lệch kích thước vượt 15% tại F3, gồm GID 2, 3, 4, 5, 6, 7, 8 và 12.

Hai thành viên phối hợp thống nhất kích thước tham chiếu và cập nhật dữ liệu. Kết quả ghép thử mới nhất không còn cảnh báo tại F3.

Kết quả cá nhân sau sửa đã được thành viên Nguyễn Trọng Hùng xác nhận PASS trong KIEM_CHEO.md.

## 6. Tổng hợp và quản lý chất lượng toàn nhóm

Với vai trò trưởng nhóm, tôi thực hiện ghép thử dữ liệu Phase 2 của cả 5 thành viên bằng công cụ tools/ghep.py với chế độ --track.

### Kết quả ghép thử

| Chỉ tiêu | Kết quả |
|---|---:|
| Số thành viên đã nộp JSON gốc | 5/5 |
| Số thành viên đã nộp JSON cuối | 5/5 |
| Tổng số frame | 25 |
| Tổng số Global Track | 17 |
| Shape rời sau ghép | 0 |
| Cảnh báo Global ID tại frame gối | 0 |
| Cảnh báo class tại frame gối | 0 |
| Cảnh báo hướng xoay tại frame gối | 0 |
| Cảnh báo kích thước tại frame gối | 17 |

### Phân bố cảnh báo tại thời điểm ghép thử

| Frame gối | Thành viên | Số cảnh báo |
|---|---|---:|
| F3 | Dũng – Quang | 0 |
| F7 | Quang – Trại | 10 |
| F11 | Trại – Hương | 2 |
| F16 | Hương – Hùng | 5 |
| Tổng | | 17 |

Các cảnh báo còn lại thuộc nhóm sai lệch kích thước vượt 15%. Tôi đã phân công các thành viên tiếp tục đối chiếu, thống nhất kích thước và cập nhật kết quả kiểm chéo trước khi chốt bài nộp.

## 7. Kiến thức và kinh nghiệm đạt được

- Hiểu quy trình chuyển từ Shape sang Track trong annotation 3D Cuboid.
- Phân biệt Track ID nội bộ và Global ID của toàn chuỗi.
- Hiểu các lỗi ID Switch, Fragmentation, Merge và Ghost Cuboid.
- Biết kiểm soát tính nhất quán của kích thước, hướng và danh tính đối tượng qua nhiều frame.
- Hiểu vai trò của frame gối trong việc bàn giao và ghép nối dữ liệu giữa các annotator.
- Nâng cao kỹ năng kiểm chéo, quản lý phiên bản, điều phối nhóm và kiểm soát chất lượng dữ liệu.

## 8. Tự đánh giá

Tôi đã hoàn thành phần annotation, Tracking và cấp Global ID trong phạm vi được giao, đồng thời thực hiện công việc quản lý và điều phối nhóm.

Kết quả cá nhân đạt tính nhất quán về Global ID và kích thước Track, không còn cảnh báo tại frame gối F3 trong lần ghép thử gần nhất.

Công việc tiếp theo là tổng hợp kết quả sau khi các thành viên xử lý những cảnh báo còn lại, kiểm tra checkpoint và hoàn thiện bài nộp chính thức của nhóm.
