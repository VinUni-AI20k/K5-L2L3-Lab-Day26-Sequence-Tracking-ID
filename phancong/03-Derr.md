# Phiếu công việc — Nguyễn Trường Giang

- **Tài khoản:** `Derr`
- **MSSV:** `2A202603073`
- **STT:** 3
- **Khúc:** frame 7–11; frame 7 gối với STT 2, frame 11 gối với STT 4.
- **Vai trò:** giữ sổ ID `SO_ID.csv`, rà tính nhất quán của `gid`.
- **Kiểm chéo:** kiểm khúc STT 4 theo lịch vòng.
- **Báo cáo cá nhân:** `report/team/2A202603073_NguyenTruongGiang.md`

## Checklist

### Chuẩn bị và hiệu chỉnh

- [x] Đọc `GUIDELINE.md` và `PHOI_HOP.md`; hiểu quy tắc khúc gối, frame, lớp và thuộc tính trước khi làm.
- [x] Tự gán thử frame 0 và 12; tham gia so kết quả, ghi nhận phần việc/ý kiến của mình trong `QUYET_DINH.md` nếu có quyết định cần lưu.
- [x] Chuẩn bị `SO_ID.csv` từ mẫu với đúng tiêu đề cột: `gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap`.

### Phase 1 — cuboid

- [x] Gán các vật đủ điều kiện trong frame 7–11; theo đúng 5 lớp, phạm vi 40 m và điều kiện tối thiểu 10 điểm LiDAR.
- [x] Rà trên các hình chiếu và ảnh camera; kiểm tra đáy, độ ôm sát, hướng, occlusion/truncation/uncertainty.
- [x] Đối chiếu frame 7 với STT 2 và frame 11 với STT 4; thống nhất vật/lớp/kích thước/hướng tại hai frame gối.
- [x] Xuất `nop_bai/p1/3.json` và sao chép nguyên trạng sang `nop_bai/p1/goc/3.json` trước khi sửa theo kiểm chéo.
- [x] Kiểm khúc STT 4, gửi phát hiện cụ thể để chủ khúc sửa và QC ghi vào `KIEM_CHEO.md`.

### Phase 2 — sổ ID và tracking

- [x] Nhận kết quả Phase 1 đã chốt làm đầu vào; rà danh tính vật trong frame 7–11 và tại frame gối với hai thành viên kề.
- [x] Điều phối cập nhật `SO_ID.csv`: mỗi vật một `gid` số nguyên dương, lớp, mô tả phân biệt, frame đầu/cuối và người cấp; không tự suy đoán ID khi chưa xác định được vật.
- [x] Đảm bảo STT 1 cấp ID theo thứ tự đoạn đầu; các đoạn sau giữ lại ID tại frame gối rồi mới dùng số mới. Mọi thành viên dùng cùng một sổ.
- [x] Trong khúc mình, Merge cuboid cùng vật thành Track; khối chỉ có một frame vẫn giữ Shape nhưng phải có `gid` chung.
- [x] Kiểm tra không trùng `gid` cho hai vật, không để một vật đổi `gid`, không dùng một `gid` cho nhiều lớp; rà khớp giữa CVAT và `SO_ID.csv`.
- [x] Kiểm `Color by → Instance`, xử lý đúng Occluded/Outside; xuất `nop_bai/p2/3.json` và bản gốc `nop_bai/p2/goc/3.json` trước chỉnh sửa.

  Đã xử lý phản hồi kiểm chéo P2 từ Khôi (`report/qc/kiem_cheo_p2_khoi_giang.md`) trên `nop_bai/p2/3.json` (ổn định kích thước toàn bộ 16 Track, bổ sung `gid=3` F7 `occluded=true`, sửa chiều cao chạm vỉa hè `gid=15`/`gid=16`, kiểm `gid=6`/`gid=12`), giữ nguyên bản gốc `nop_bai/p2/goc/3.json`, và hoàn tất rà `gid` trên `p2/1.json`, `p2/2.json`, `p2/3.json` (ghi vào `KIEM_CHEO.md`).
- [ ] Kiểm chéo khúc STT 4 trong Phase 2; chuyển lỗi để chủ khúc sửa và QC ghi nhận. (Chờ STT 4 đẩy `nop_bai/p2/4.json` lên repo.)

### Hoàn tất cá nhân

- [x] Tạo báo cáo cá nhân theo đường dẫn ở đầu phiếu, ghi rõ vai trò giữ sổ ID và bằng chứng.
- [x] Xác nhận `SO_ID.csv` đã được push, header đúng, không còn dòng `gid` chưa rõ chủ thể.

**Hoàn thành khi:** toàn bộ ô đã tick, JSON cá nhân có bản gốc bất biến và sổ ID khớp các `gid` trong dữ liệu đã chốt.
