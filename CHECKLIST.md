# Checklist

- [ ] Fork repo lớp, giữ công khai, clone fork về máy.
- [ ] CVAT 2.81 chạy trên máy. Tạo task `Nhap`, `Day26-P1` và `Day26-A-B` từ ba tệp trong `cvat/`.
- [ ] Làm đủ sáu việc làm quen trên task `Nhap`.
- [ ] Lập danh sách xe từ ảnh camera của P1: màu, dáng, frame vào, frame ra.
- [ ] Mỗi xe một Track, không còn Track thừa, một kích thước cho cả Track.
- [ ] **Trước phút 120:** Backup task P1, đặt tên `annotations.json` theo mã học viên, gửi Google Form. Chưa push lên fork.
- [ ] Vẽ Track còn thiếu trong A theo gợi ý. Kiểm tra kích thước, hướng, một Track xuyên suốt và các cờ qua chuỗi. Track bật Outside tại frame 12.
- [ ] Sửa Track đã có trong A và B. So từng frame. Kiểm tra ID và cờ Occluded qua cả clip. Giữ các khối đúng.
- [ ] Duyệt từng frame trước khi ghi QC, vì không có công cụ báo lỗi cho A và B. Ghi 2 dòng `qc` tại 2 vị trí khác nhau, có ID gốc (`ref`), quyết định và bằng chứng.
- [ ] Bấm **Save** ở task A-B, rồi **Backup Task**. Chép `annotations.json` từ ZIP, đặt tên `tracks.json`. Không đưa ZIP lên repo.
- [ ] Điền `submission/REPORT.md`. Mở lại ba tệp trong `submission/` để kiểm tra.
- [ ] Chỉ commit và push các tệp trong `submission/`. Mở fork trong cửa sổ ẩn danh để kiểm tra, rồi nộp link LMS trước hoặc tại phút 240.

[Thang điểm](RUBRIC.md) · [Nộp bài](SUBMISSION.md)
