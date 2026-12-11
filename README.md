# Day 26 · Chuỗi frame 3D: giữ ID, kích thước và hướng

Bài cá nhân L2–L3. Thời lượng 240 phút, tổng 100 điểm, chia hai phase.

| Phase | Phút | Làm gì | Điểm | Nộp ở đâu |
|---|---|---|---|---|
| Làm quen | 0–20 | Fork, tạo task, tập thao tác trên task nháp | 0 | Không nộp |
| **1**, tại lớp | 20–120 | Dọn nhãn của một tracker kém trên 40 frame đường phố | 40 | Google Form: một tệp `.json`. Có phần thưởng nhỏ giữa lab |
| Nghỉ | 120–130 | | | |
| **2** | 130–240 | Vẽ Track còn thiếu ở A, sửa A và B, QC, báo cáo | 60 | Push lên fork công khai, nộp link trên LMS |

**Chưa push bài lên fork trước phút 120**, vì fork công khai và người khác sẽ xem được.

## Bạn sẽ làm gì

Trọng tâm của bài là **gán ID cho xe qua chuỗi frame** (tracking): cùng một xe phải mang cùng một ID từ frame đầu đến frame cuối. Mỗi xe là một khối hộp 3D, và một Track giữ khối của xe đó qua các frame. Bạn sửa chỗ ID bị sai, vẽ Track cho xe chưa có nhãn, rồi giữ khối khớp với xe.

### 1. Gán ID qua các frame

![Ba tình huống: giữ đúng ID, một xe bị tách ID, hai xe bị đổi ID](docs/img/gan-id-qua-frame.png)

Mẹo tìm lỗi ID: trong CVAT, ở mục **Appearance**, chọn **Color by → Instance**. Mỗi Track có một màu riêng, nên khi tua bằng `D`/`F`, xe nào đổi màu là xe đó đổi ID. Hai đoạn của một xe bị tách ID có thể có màu gần giống nhau, vì vậy hãy đọc cả số ID trong bảng **Objects**. Số trong bảng Objects do CVAT tự đánh. ID gốc dùng trong phiếu QC là thuộc tính `ref`, xem ở mục **Details**.

### 2. Giữ khối khớp với xe

Một Track đúng ID vẫn cần khối đúng ở từng frame.

![Khối đúng so với sai kích thước, sai hướng, sai vị trí và sai cao độ](docs/img/loi-thuong-gap.png)

Khối quay ngược 180° trông vẫn khít trong **Top**. Bật **Cuboid orientation** ở mục **Appearance** và đối chiếu mũi tên đỏ với đầu xe trong ảnh camera.

### 3. Màn hình CVAT 3D

![Sáu vùng của màn hình CVAT 3D được đánh số](docs/img/man-hinh-chu-thich.png)

## Các bước

1. **Fork** repo này vào tài khoản GitHub của bạn (giữ công khai), rồi `git clone` fork đó về máy.
2. Bật CVAT 2.81 trên máy bạn (cài từ Day 08) và tạo **ba task** từ các tệp trong `cvat/`. Xem [CVAT 3D](docs/CVAT_3D.md).
3. **Làm quen** trên task `Nhap`.
4. **Phase 1.** Gán lại Track cho mọi ô tô trong task `Day26-P1`. Backup task và nộp Google Form trước phút 120.
5. **Phase 2.** Vẽ Track còn thiếu ở A. Sửa Track ở A và B. Ghi 2 quyết định QC vào `submission/review.csv`.
6. Backup task A-B, chép `annotations.json` thành `submission/tracks.json`, điền `submission/REPORT.md`.
7. Commit, push lên fork và nộp **link fork** trên LMS trước hoặc tại phút 240. Xem [Nộp bài](SUBMISSION.md).

Không có giảng và demo: làm theo [Hướng dẫn](GUIDE.md). Không có công cụ tự kiểm. Hãy duyệt từng frame trong CVAT.

[CVAT 3D](docs/CVAT_3D.md) · [Hướng dẫn](GUIDE.md) · [Mốc thời gian](CHECKPOINTS.md) · [Checklist](CHECKLIST.md) · [Thang điểm](RUBRIC.md) · [Quy định](RULES.md) · [Nộp bài](SUBMISSION.md)
