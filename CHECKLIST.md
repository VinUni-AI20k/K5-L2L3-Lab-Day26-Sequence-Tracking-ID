# Checklist

- [ ] Fork repo lớp, giữ công khai, clone fork về máy.
- [ ] CVAT 2.81 chạy trên máy. Tạo task Day26-W và Day26-A-B từ hai tệp trong `cvat/`. Tìm `ref` của một khối.
- [ ] Làm đủ sáu việc làm quen trên task `Nhap`.
- [ ] Sửa 8 lỗi ở W: 2 kích thước, 2 hướng, 2 vị trí, 1 cao độ, 1 tách ID. Giữ các khối đúng.
- [ ] Vẽ 2 Track còn thiếu ở W, mỗi Track đến frame 21.
- [ ] Vẽ Track còn thiếu trong A theo gợi ý. Kiểm tra kích thước, hướng, một Track xuyên suốt và các cờ qua chuỗi. Track bật Outside tại frame 12.
- [ ] Sửa Track đã có trong A và B. So từng frame. Kiểm tra ID và cờ Occluded qua cả clip. Giữ các khối đúng.
- [ ] Duyệt từng frame trước khi ghi QC, vì không có công cụ báo lỗi cho A và B. Ghi 2 dòng `qc` tại 2 vị trí khác nhau, có ID gốc (`ref`), quyết định và bằng chứng.
- [ ] Bấm **Save** ở hai task, rồi **Backup Task**. Chép `annotations.json` từ mỗi ZIP, đặt tên `tracks_w.json` và `tracks.json`. Không đưa ZIP lên repo.
- [ ] Điền `submission/REPORT.md`. Mở lại bốn tệp trong `submission/` để kiểm tra.
- [ ] Chỉ commit và push các tệp trong `submission/`. Mở fork trong cửa sổ ẩn danh để kiểm tra, rồi nộp link LMS trước hoặc tại phút 240.

[Thang điểm](RUBRIC.md) · [Nộp bài](SUBMISSION.md)
