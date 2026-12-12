# Báo cáo cá nhân — Nguyễn Viết Quang — 2A202603056

**Trạng thái:** P1 đã khóa theo yêu cầu Quang bằng commit `Phase 1`/tag `phase-1`, còn 24 dòng QC mở; chưa làm P2. Nội dung dưới tổng hợp các hiện vật trong repo và xác nhận của Quang; Quang cần kiểm tra, bổ sung tự đánh giá sau khi hoàn tất bài.

## 1. Thông tin thành viên

- Họ tên: Nguyễn Viết Quang
- MSSV: 2A202603056
- Email: Không cung cấp theo thống nhất trong `TEAM.md`
- STT: 1, tương ứng `1.json`
- Khúc phụ trách: frame 0–3, gối frame 3 với Khôi
- Vai trò: trưởng nhóm, ghép dữ liệu và tự kiểm

## 2. Phần việc phụ trách

Gán cuboid P1 và tracking P2 cho frame 0–3; kiểm chéo khúc Khôi 3–7, nhận kiểm chéo từ STT5; thu bài, ghép và tự kiểm dữ liệu của cả 5 người. Đây là phạm vi phân công; các việc đã thực hiện được ghi riêng bên dưới.

## 3. Đóng góp có bằng chứng

- **Hiệu chỉnh frame 0/12:** chưa có biên bản đồng thuận đầy đủ trong repo; cần bổ sung xác nhận thực tế vào `QUYET_DINH.md`.
- **P1 cá nhân:** đã lưu 68 cuboid Shape, mỗi frame 0, 1, 2, 3 có 17 khối; `gid` trống, chưa có Track. Bản gốc ở commit `d623c86` giữ nguyên SHA-256 `38b3723cf6ca76554b8e006d7ba3e91bc34951c2947948ef3912c12cca5b6abf`.
- **Kiểm chéo:** Quang xác nhận đã kiểm với Khôi. Đối chiếu hai bản tệp ban đầu cho 9 cảnh báo ở frame 3. Đã nhận thêm review STT5 cho frame 0/3 trong `KIEM_CHEO.md`.
- **Sửa theo review:** đã áp dụng đúng nhận xét STT5: khối frame 3 tại x≈38.4/y≈3.7 m đổi lớp Truck → Car ở bản làm việc. Tọa độ, kích thước, hướng và bản gốc không đổi. Các chỉnh sửa hình học khác còn chờ chủ khúc thao tác trên CVAT.
- **Ghép nhóm P1:** đã có đủ 10 JSON cá nhân; ghép đúng thứ tự STT 1–5 thành 303 Shape trên đủ 25 frame. Lần ghép đầu có 25 dòng bất đồng, lần hiện tại còn 24 dòng; đây chưa phải kết quả QC cuối.
- **P2:** chưa tạo Track, chưa cấp `gid`; P1 đã khóa theo yêu cầu, P2 chưa thực hiện.

## 4. Bằng chứng

- [Bản gốc P1](../../nop_bai/p1/goc/1.json), [bản làm việc P1](../../nop_bai/p1/1.json)
- [Bản ghép P1 đang QC](../../nop_bai/p1/nhom.json)
- [Biên bản kiểm chéo](../../KIEM_CHEO.md), [sổ quyết định](../../QUYET_DINH.md)
- [CSV bất đồng ban đầu](../qc/khac_biet_p1_lan_dau.csv), [CSV hiện tại](../qc/khac_biet_p1_hien_tai.csv)
- Bản P2 cá nhân `nop_bai/p2/1.json` và `nop_bai/p2/goc/1.json`: chưa có.

## 5. Phần cần hoàn tất và tự đánh giá

- Xử lý các nhận xét còn mở của STT5, các chênh lệch với Khôi và xác nhận lại trên CVAT.
- Giữ nguyên snapshot P1 đã khóa; đối chiếu các nhận xét còn mở khi hoàn thiện dữ liệu P2 và ghi đúng trạng thái từng phase.
- Hoàn tất tracking P2, bổ sung kết quả và tự đánh giá cá nhân từ trải nghiệm thực tế. Hiện chưa ghi nhận phần tự đánh giá cuối của Quang.
