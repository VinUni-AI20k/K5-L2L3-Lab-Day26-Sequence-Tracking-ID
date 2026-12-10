# Day 26 · Chuỗi frame 3D: giữ ID, kích thước và hướng

Bài cá nhân L2–L3. Thời lượng 240 phút, tổng 100 điểm.

## Bạn sẽ làm gì

Mỗi xe trên đường được bao bằng một khối hộp 3D (cuboid). Nhãn có sẵn đang có lỗi, và vài xe chưa có khối. Việc của bạn là xem qua **cả chuỗi frame**, sửa cho đúng và vẽ phần còn thiếu.

### 1. Làm quen màn hình CVAT 3D

![Sáu vùng của màn hình CVAT 3D được đánh số](docs/img/man-hinh-chu-thich.png)

### 2. Nhìn ra khối sai

![Khối đúng so với sai kích thước, sai hướng, sai vị trí và sai cao độ](docs/img/loi-thuong-gap.png)

Khối quay ngược 180° trông vẫn khít trong **Top**. Bật **Cuboid orientation** ở mục **Appearance** và đối chiếu mũi tên đỏ với đầu xe trong ảnh camera.

### 3. Giữ đúng ID qua các frame

![Một xe giữ một ID, so với một xe bị tách thành hai ID](docs/img/mot-xe-mot-id.png)

## Các bước

1. **Fork** repo này vào tài khoản GitHub của bạn (giữ công khai), rồi `git clone` fork đó về máy.
2. Bật CVAT 2.81 trên máy bạn (cài từ Day 08) và tạo **hai task** từ `cvat/d26_w_backup.zip` và `cvat/d26_task_backup.zip`. Xem [CVAT 3D](docs/CVAT_3D.md).
3. Tự làm quen. Sửa 8 lỗi và vẽ 2 Track ở clip W. Vẽ Track còn thiếu ở A. Sửa Track ở A và B.
4. Ghi 2 quyết định QC vào `submission/review.csv`.
5. Backup hai task, chép `annotations.json` thành `submission/tracks_w.json` và `submission/tracks.json`, điền `submission/REPORT.md`.
6. Commit, push lên fork và nộp **link fork** trên LMS trước hoặc tại phút 240. Xem [Nộp bài](SUBMISSION.md).

Không có giảng và demo: làm theo [Hướng dẫn](GUIDE.md). Không có công cụ tự kiểm. Hãy duyệt từng frame trong CVAT.

[CVAT 3D](docs/CVAT_3D.md) · [Hướng dẫn](GUIDE.md) · [Mốc thời gian](CHECKPOINTS.md) · [Checklist](CHECKLIST.md) · [Thang điểm](RUBRIC.md) · [Quy định](RULES.md) · [Nộp bài](SUBMISSION.md)
