# Phiếu công việc — Lê Tuấn Khôi

- **Tài khoản:** `rifujin123`
- **MSSV:** `2A202603024`
- **STT:** 2
- **Khúc:** frame 3–7; frame 3 gối với STT 1, frame 7 gối với STT 3.
- **Vai trò:** giữ guideline và ghi sổ quyết định.
- **Kiểm chéo:** kiểm khúc STT 3 theo lịch vòng.
- **Báo cáo cá nhân:** `report/team/2A202603024_LeTuanKhoi.md`

## Checklist

### Chuẩn bị và hiệu chỉnh

- [x] Đọc `GUIDELINE.md`, thống nhất tiêu chí lớp, điều kiện gán, cách đặt khối và thuộc tính với cả nhóm.
Nhóm đã thống nhất cách gán và quyết định không gán thử frame 0 và 12; đây là một bước có trong hướng dẫn lab. Khi gặp ca guideline chưa nêu, đưa ra ảnh/frame để nhóm thống nhất và ghi lại; theo xác nhận của Khôi, chưa có ca khó khác phát sinh trong phần đã làm.

### Phase 1 — cuboid

- [x] Gán các vật đủ điều kiện trong frame 3–7 theo guideline; đúng lớp, khối ôm thân, đáy chạm đường, hướng mũi đúng và không co khối theo phần bị che.
- [x] Ghi thuộc tính `occlusion`, `truncated`, `uncertain` đúng nghĩa; không gán `gid` trong Phase 1.
- [x] Tự rà frame 3–7; không phát hiện vấn đề hoặc ca khó theo xác nhận của thành viên.
- [x] Đối chiếu frame 3 với Quang và báo các điểm lệch; Quang xác nhận đã sửa (xem `KIEM_CHEO.md`).
- [x] Đối chiếu frame 7 với Giang: Khôi xác nhận đủ box, đúng kích thước và đã kiểm tra đáy chạm đất (xem `KIEM_CHEO.md`).
- [x] Lưu và xuất thành `nop_bai/p1/2.json`; chép bản nguyên trạng sang `nop_bai/p1/goc/2.json` trước khi nhận sửa kiểm chéo.
- [x] Kiểm khúc STT 3: đã hoàn thành theo xác nhận của Khôi; kết quả frame 7 được ghi trong `KIEM_CHEO.md`.
- [x] Ghi quyết định phát sinh trong Phase 1 vào `QUYET_DINH.md` kèm ví dụ frame/vật: nhóm thống nhất gán xe buýt vào `Van`, ví dụ frame 03.

### Phase 2 — tracking

- [x] Dùng task P2 được tạo từ kết quả Phase 1 đã chốt; xử lý riêng frame 3–7.
- [x] Đã tạo 17 Track cho đoạn 3–7 và điền `gid`; tính đúng đắn và trạng thái của từng Track còn được kiểm tra ở các mục dưới.
- [x] Dùng `gid` nguyên dương theo sổ chung; đối chiếu dữ liệu cho thấy frame 3 khớp 17/17 `gid` với Quang và frame 7 khớp 16 `gid` chung với Giang. Xe `gid=3` tại frame 7 còn cần xác nhận trạng thái.
- [ ] Cùng Quang chốt 11 cặp lệch kích thước ở frame 3; cùng Giang chốt kích thước `gid=16` tại frame 7. Sửa P2 nếu cần.
- [ ] Rà `gid=3` tại frame 7 và `gid=12` tại frame 4 trên ảnh/point cloud; xác định đúng box, số điểm và trạng thái che khuất theo guideline.
- [ ] Tua `Color by → Instance` đoạn 3–7, kiểm từng vật giữ đúng ID và kiểm tra `Occluded`/`Outside` khi cần.
- [x] Đã xuất `nop_bai/p2/2.json` và bản gốc trước kiểm chéo `nop_bai/p2/goc/2.json`; sau khi sửa thêm, xuất lại bản làm việc và giữ nguyên bản gốc.

  Đã lưu bản P2 trước kiểm chéo tại `goc/2.json`. Đã bổ sung keyframe hai xe `gid=1`, `gid=2` từ P1; frame 7 có 16 vật chung với P2 của Giang, cùng lớp và `gid`, còn `gid=16` lệch kích thước quá 15%. Đã trả `gid=5` và `gid=16` về hình học P2 ban đầu sau khi đồng bộ kích thước làm giảm mạnh số điểm trong hộp. Xe `gid=3` còn hiện ở frame 4–7; Khôi xác nhận xe còn nhìn thấy một phần và có ít nhất 10 điểm ở frame 7, cần làm rõ khác biệt với phép đếm thô. Frame 3 hiện còn 11 cặp lệch kích thước trên 15% so với Quang. `gid=12` frame 4 chỉ chứa 3 điểm thô trong box; cần kiểm tra thực tế.
- [x] Kiểm chéo dữ liệu Phase 2 của Giang và ghi kết quả vào `report/qc/kiem_cheo_p2_khoi_giang.md` và `KIEM_CHEO.md`.
- [ ] Gửi các phát hiện kiểm chéo cho Giang và QC; đối chiếu thực tế, theo dõi chủ khúc xác nhận hoặc sửa.

### Hoàn tất cá nhân

- [x] Đã có tệp báo cáo cá nhân theo đường dẫn ở đầu phiếu.
- [ ] Tự hoàn thiện báo cáo cá nhân: xác nhận đóng góp, bổ sung Phase 2, bằng chứng và tự đánh giá thực tế.
- [ ] Sau khi xử lý kiểm chéo, xuất lại bản làm việc nếu có thay đổi, commit và push các tệp phụ trách; giữ nguyên bản gốc trong `goc/`.
- [ ] Khi nhóm hoàn tất và push bài cuối, tự nộp link repo lên LMS.

**Hoàn thành khi:** toàn bộ ô trong phiếu đã tick và có bằng chứng trong repo/CVAT cho từng mục.
