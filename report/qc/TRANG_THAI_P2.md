# Trạng thái P2 tại lần chuẩn bị nộp báo cáo Quang

Sau đồng bộ origin/main `afa5847` và bản Quang đã sửa Cyclist:

- Quang: 17 Track, gid duy nhất 1–17 đúng lớp, 68 box hiện frame 0–3. Gid 6 đã đổi thành 2,351 × 0,573 × 1,926 m; bản xuất khớp working, bản gốc giữ nguyên. Frame 3 khớp 17/17 gid/lớp với Khôi; cảnh báo kích thước giảm 11 → 10.
- Khôi: có working/goc, 17 Track; tệp xuất còn 222 Shape ngoài khúc 3–7. Các Shape ngoài khúc không được coi là bài tracking của người khác.
- Giang: có working/goc, 16 Track + 2 Shape một-frame; đã xử lý QC, kích thước trong giới hạn guideline; Car gid 3 có thêm keyframe 7 Occluded, gid 16 đã sửa. Frame 7 khớp 17 gid/lớp với Khôi, còn gid 15 lệch kích thước khoảng 33,5%.
- Manh: có `p2/4.json` nhưng 66 Shape chưa gid, 0 Track; thiếu `p2/goc/4.json`. Chưa phải P2 tracking hoàn chỉnh.
- Thường: có working/goc, 17 Track đủ gid, 0 Shape. Còn các nhận xét danh tính 7 Track bổ sung, kích thước và nguồn Track theo biên bản của người phụ trách.
- Chưa có `p2/nhom.json`; không ghép giả hoặc tạo bản gốc hộ thành viên để lấp chỗ trống.

`python3 tools/kiem_tra.py --phase 2 --so-nguoi 5` còn **2 lỗi thiếu tệp**: gốc Manh và bản ghép nhóm. Ngoài hai lỗi tệp còn phải hoàn thiện nội dung tracking Manh và QC hình học/ID nhóm.

Báo cáo Quang và báo cáo nhóm đã cập nhật kết quả thật; chưa ghi nhóm hoàn tất hoặc nộp LMS thành công. Bản P1 khóa và các tệp gốc có trước được giữ nguyên.
