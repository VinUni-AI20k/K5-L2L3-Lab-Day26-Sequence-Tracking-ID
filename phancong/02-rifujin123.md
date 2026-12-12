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
- [ ] Tự gán thử frame 0 và 12; tổng hợp khác biệt và ghi từng quyết định đã chốt vào `QUYET_DINH.md` (frame, vật, câu hỏi, cách chốt, người ghi).
- [ ] Khi gặp ca guideline chưa nêu, đưa ra ảnh/frame và phương án để nhóm thống nhất; không tự ý áp quy ước mới.

### Phase 1 — cuboid

- [x] Gán các vật đủ điều kiện trong frame 3–7 theo guideline; đúng lớp, khối ôm thân, đáy chạm đường, hướng mũi đúng và không co khối theo phần bị che.
- [x] Ghi thuộc tính `occlusion`, `truncated`, `uncertain` đúng nghĩa; không gán `gid` trong Phase 1.
- [x] Tự rà frame 3–7; không phát hiện vấn đề hoặc ca khó theo xác nhận của thành viên.
- [ ] Đối chiếu frame 3 với STT 1 và frame 7 với STT 3; báo rõ các điểm lệch vật/lớp/kích thước/hướng.
- [x] Lưu và xuất thành `nop_bai/p1/2.json`; chép bản nguyên trạng sang `nop_bai/p1/goc/2.json` trước khi nhận sửa kiểm chéo.
- [ ] Kiểm khúc STT 3, ghi lỗi cụ thể (frame, vật, vấn đề) để STT 3 sửa; báo QC để cập nhật `KIEM_CHEO.md`.
- [ ] Xác nhận quyết định phát sinh trong Phase 1 được ghi vào `QUYET_DINH.md` và có ví dụ frame/vật để nhóm áp dụng nhất quán.

### Phase 2 — tracking

- [ ] Dùng task P2 được tạo từ kết quả Phase 1 đã chốt; xử lý riêng frame 3–7.
- [ ] Nối các cuboid cùng vật thành Track; với vật chỉ có một cuboid trong khúc, giữ Shape nhưng vẫn nhập `gid` đúng.
- [ ] Dùng `gid` nguyên dương theo sổ chung; nhận lại ID của vật tại frame gối trước khi cấp số mới; không dùng ID tự sinh của CVAT làm `gid`.
- [ ] Giữ nguyên lớp và kích thước Track; đặt `Occluded` cho frame bị che hẳn, `Outside` khi vật ra khỏi vùng; không nhầm với thuộc tính `occlusion` 0/1/2.
- [ ] Kiểm `Color by → Instance` và hai frame gối 3, 7; xuất `nop_bai/p2/2.json` và bản gốc `nop_bai/p2/goc/2.json` trước chỉnh sửa.
- [ ] Kiểm chéo Phase 2 cho STT 3; chuyển phát hiện cho chủ khúc sửa và QC ghi biên bản.

### Hoàn tất cá nhân

- [ ] Tạo báo cáo cá nhân theo đường dẫn ở đầu phiếu; nêu đóng góp thực tế và quyết định mình ghi.
- [ ] Đẩy các tệp mình phụ trách lên repo; giữ nguyên hai tệp trong `goc/`.

**Hoàn thành khi:** toàn bộ ô trong phiếu đã tick và có bằng chứng trong repo/CVAT cho từng mục.
