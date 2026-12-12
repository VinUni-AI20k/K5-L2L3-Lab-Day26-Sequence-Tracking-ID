# Phiếu công việc — Nguyễn Viết Quang

- **Tài khoản:** `quangts2531`
- **MSSV:** `2A202603056`
- **STT:** 1
- **Khúc:** frame 0–3; phối hợp với STT 2 tại frame 3.
- **Vai trò:** trưởng nhóm, ghép dữ liệu và tự kiểm.
- **Báo cáo cá nhân:** `report/team/2A202603056_NguyenVietQuang.md`

## Checklist

### Chuẩn bị và hiệu chỉnh

- [ ] Cùng nhóm xác nhận task P1 có đủ 25 frame (0–24), point cloud, ảnh camera và 5 lớp theo guideline.
- [ ] Tự gán thử frame 0 và 12; tham gia đối chiếu, chốt cách làm và bảo đảm quyết định đã được ghi trong `QUYET_DINH.md`.
- [x] Xác nhận tên repo nhóm `K5-L2-DAY26-T12-SequenceTrackingID` và thông tin nhóm trong `TEAM.md`.

### Phase 1 — cuboid

- [ ] Gán các vật đủ điều kiện trong frame 0–3 theo `GUIDELINE.md`: thấy trong ảnh camera, trong phạm vi 40 m, có ít nhất 10 điểm LiDAR; đúng lớp, đáy chạm mặt đường, kích thước và hướng hợp lý.
- [ ] Đặt thuộc tính `occlusion`, `truncated`, `uncertain` phù hợp; để trống `gid` ở Phase 1.
- [ ] So frame 3 với STT 2, thống nhất vật/lớp/kích thước/hướng; ghi vấn đề cần sửa cho QC.
- [x] Lưu task, xuất `annotations.json` thành `nop_bai/p1/1.json`, chép nguyên trạng sang `nop_bai/p1/goc/1.json` trước khi sửa theo kiểm chéo.
- [x] Kiểm tra các tệp Phase 1 của đủ 5 thành viên; chạy `tools/ghep.py` với 5 tệp theo đúng thứ tự và `--goc cvat/d26_nhom_backup.zip`.
- [ ] Đọc toàn bộ `khac_biet_p1.csv`, phối hợp xử lý đến khi nhóm thống nhất; ghép lại và lưu kết quả thành `nop_bai/p1/nhom.json`.
- [x] Chạy `python tools/kiem_tra.py --phase 1 --so-nguoi 5`; xử lý mọi lỗi trước commit `Phase 1`.
- [x] Đã push mốc `Phase 1`/tag `phase-1` theo yêu cầu Quang; từ mốc này không sửa `nop_bai/p1/`.
- [ ] Xác nhận mốc push trước phút 130; hiện chưa có bằng chứng giờ bắt đầu buổi. Các mục QC chưa xong vẫn giữ mở.

### Phase 2 — tracking

- [ ] Tạo task P2 từ backup ghép Phase 1 mới nhất; xác nhận đủ 25 frame trước khi gán.
- [x] Với khúc 0–3, nối cuboid cùng vật thành Track khi vật có từ 2 frame trở lên; vật chỉ có một frame thì giữ Shape và vẫn điền `gid`.
- [ ] Dùng `gid` nguyên dương trong `SO_ID.csv`, thống nhất qua frame gối; giữ đúng lớp/kích thước và đánh dấu `Occluded`/`Outside` đúng trường hợp.
- [x] Đã xuất và push `nop_bai/p2/1.json`, giữ nguyên bản gốc `nop_bai/p2/goc/1.json` (commit `99cd6ab`); 17 Track có đủ `gid`.
- [x] Sửa Cyclist gid 6 thành 2,351 × 0,573 × 1,926 m trên toàn Track; giữ đáy, xuất lại bản làm việc và giữ gốc. Đối chiếu JSON frame 3 với Khôi khớp 17/17 gid/lớp; cảnh báo kích thước giảm 11 → 10.
- [ ] Bật `Color by → Instance`, rà danh tính/hình học và biên frame 3 với STT 2; nhận/xử lý QC từ STT 5.
- [ ] Ghép đủ 5 tệp Phase 2 bằng `tools/ghep.py ... --track`; rà toàn bộ `khac_biet_p2.csv`, sửa cùng nhóm và lưu `nop_bai/p2/nhom.json`.
- [ ] Mở kết quả ghép trong CVAT, rà đủ frame 0–24 và các chỗ nối; chạy `python tools/kiem_tra.py --phase 2 --so-nguoi 5`.

### Hoàn tất cá nhân

- [x] Viết báo cáo cá nhân: có P1/P2, sửa Cyclist theo QC, số liệu trước/sau, bằng chứng và tự đánh giá theo phần đã làm.
- [ ] Kiểm tra các file do mình phụ trách đã được push và checklist này chỉ được tick khi có bằng chứng tương ứng.

**Hoàn thành khi:** toàn bộ ô trong phiếu đã tick, tệp cá nhân và bản gốc đúng đường dẫn, phần ghép/tự kiểm nhóm đạt yêu cầu.
