# Phiếu công việc — Phạm Đức Manh

- **Tài khoản:** `PDManh23` (tên hiển thị: `Payjack123`)
- **MSSV:** `2A202603079`
- **STT:** 4
- **Khúc:** frame 11–16; frame 11 gối với STT 3, frame 16 gối với STT 5.
- **Vai trò:** QC, giữ `KIEM_CHEO.md`, tổng hợp báo cáo nhóm.
- **Kiểm chéo:** kiểm khúc STT 5 theo lịch vòng.
- **Báo cáo cá nhân:** `report/team/2A202603079_PhamDucManh.md`
- **Báo cáo nhóm:** `report/team/group_report.md`

## Checklist

### Chuẩn bị và hiệu chỉnh

- [ ] Đọc `GUIDELINE.md`, `PHOI_HOP.md`, `RUBRIC.md`; chuẩn bị mẫu biên bản từ `mau/KIEM_CHEO.md`.
- [ ] Tự gán thử frame 0 và 12; tham gia đối chiếu, bảo đảm bất đồng được nêu rõ trước khi nhóm chốt.
- [ ] Thống nhất cách cả nhóm báo lỗi QC: frame, vật/`gid`, vấn đề, người kiểm/chủ khúc và trạng thái sửa.

### Phase 1 — cuboid và kiểm chéo

- [ ] Gán các vật đủ điều kiện trong frame 11–16 theo guideline; ghi thuộc tính đầy đủ và để trống `gid`.
- [ ] So frame 11 với STT 3 và frame 16 với STT 5; chuyển các khác biệt về số vật, lớp, kích thước/hướng cho người liên quan xử lý.
- [ ] Xuất `nop_bai/p1/4.json`, chép nguyên trạng vào `nop_bai/p1/goc/4.json` rồi mới sửa bản làm việc.
- [ ] Kiểm khúc STT 5; ghi các lỗi cụ thể vào `KIEM_CHEO.md` và theo dõi tới khi trạng thái sửa được xác nhận.
- [ ] Nhận phát hiện của các cặp kiểm chéo khác, ghi đủ vào biên bản; không tự sửa JSON thay chủ khúc.

### Phase 2 — tracking, QC và báo cáo nhóm

- [ ] Merge và gán `gid` cho vật trong frame 11–16 theo `SO_ID.csv`; giữ ID thống nhất tại frame 11 và 16 với các thành viên kề.
- [ ] Rà vật một-frame, trường hợp bị che/ra khỏi vùng, màu instance, lớp và tính ổn định của khối; chuyển lỗi cho chủ khúc sửa.
- [ ] Xuất `nop_bai/p2/4.json` và bản gốc `nop_bai/p2/goc/4.json`; giữ nguyên bản gốc sau kiểm chéo.
- [ ] Kiểm chéo Phase 2 cho STT 5 và cập nhật kết quả xử lý trong `KIEM_CHEO.md`.
- [ ] Hoàn thiện `report/team/group_report.md` bằng số liệu thật: kết quả hiệu chỉnh frame 0/12, số dòng CSV lần ghép đầu/cuối, loại lỗi phổ biến, ba ca khó và đề xuất cải thiện.
- [ ] Nhờ các thành viên xác nhận số liệu/bất đồng trong báo cáo; không tự điền số hoặc kết luận chưa được nhóm kiểm chứng.

### Hoàn tất cá nhân

- [ ] Tạo báo cáo cá nhân theo đường dẫn ở đầu phiếu, mô tả đóng góp QC/báo cáo và dẫn chứng.
- [ ] Xác nhận `KIEM_CHEO.md` có vấn đề cụ thể cùng trạng thái xử lý; `group_report.md` không còn chỗ trống mẫu.

**Hoàn thành khi:** mọi ô đã tick, biên bản và báo cáo nhóm đã được thành viên liên quan xác nhận, JSON cá nhân có đủ bản làm việc và bản gốc.
