# Báo cáo cá nhân — Ngô Thị Minh Quang — 2A202603146

## 1. Thông tin thành viên

- Họ tên: Ngô Thị Minh Quang
- MSSV: 2A202603146
- Liên hệ: GitHub `NgoThiMinhQuang`; không công khai email cá nhân.
- STT: 2, tệp cá nhân `2.json`.
- Khúc phụ trách: F3–F7.
- Vai trò: Giữ guideline và ghi `QUYET_DINH.md`.

## 2. Phần việc phụ trách

Gán Cuboid Phase 1 và nối Track Phase 2 cho F3–F7. Đối chiếu F3 với Dũng, F7 với Trại; nhận GID từ Dũng và bàn giao cho Trại. Kiểm chéo khúc F7–F11 của Trại và ghi nhận các vấn đề cần chủ khúc sửa.

## 3. Đóng góp và kết quả

- Phase 1: đã sửa bài trên CVAT, xuất backup và cập nhật `nop_bai/p1/2.json`. Đối chiếu frame gối với Dũng và Trại; hai bên thống nhất giữ hình học còn chênh lệch theo quyết định #5 và #7. Phase 1 đã khóa; không chỉnh sửa dữ liệu sau mốc khóa.
- Phase 2: nối 15 Track, kế thừa GID 1–15; không tạo GID mới và không còn Shape lẻ F3–F7. Bàn giao F7 gồm 12 GID: 1–9, 11, 12, 15.
- Sau kiểm chéo của Dũng: sửa kích thước Track trên CVAT, chỉnh cao độ GID 8 F6 và xuất lại backup. Giải trình GID 10 ra khỏi vùng tại F4 rồi quay lại F5–F6, giữ cùng Track/GID theo quyết định #10.
- Dũng đã ghi xác nhận PASS khúc F3–F7 trong `KIEM_CHEO.md` (commit `aa7aa05`): cao độ GID 8 F6 hợp lệ, box GID 2 F3–F7 phù hợp, chấp nhận giải trình Outside GID 10. Bản sửa được ghép qua PR #30.
- Kiểm chéo Trại Phase 1: đã đối chiếu F7 và thống nhất giữ nguyên 4 chênh lệch kích thước theo quyết định #7.
- Kiểm chéo Trại Phase 2: đã rà JSON F7–F11, đủ 14 Track, khớp tập GID/class ở hai đầu nối. Phát hiện biến động kích thước cần rà soát, nổi bật GID 3 dài lệch 66,4 cm và GID 4 dài lệch 48,1 cm; chi tiết tại `docs/P2_QUANG_KIEM_TRA_TRAI.md`. Chưa kiểm trực quan trên CVAT, chưa chốt PASS bài Trại; chủ khúc tự sửa sau đối chiếu.
- Hiệu chỉnh F0/F12: tài liệu hiện tại chưa có bằng chứng riêng để xác nhận đóng góp cá nhân ở bước này.

## 4. Bằng chứng

- Bản gốc: `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`.
- Bản sau kiểm chéo: `nop_bai/p1/2.json`, `nop_bai/p2/2.json`.
- Bàn giao F7: `docs/P2_QUANG_BAN_GIAO_F7.md`, `docs/P2_QUANG_F7.csv`.
- Bản sửa Phase 2: PR #30, commit `13eb980`; xác nhận của Dũng: commit `aa7aa05`.
- Quyết định và kiểm chéo: `QUYET_DINH.md` #7, #10; `KIEM_CHEO.md`; `docs/P2_QUANG_KIEM_TRA_TRAI.md`.

## 5. Tự đánh giá và điểm cần hoàn thiện

Khúc cá nhân F3–F7 đã được Dũng xác nhận hợp lệ. Phần kiểm chéo Trại mới hoàn thành rà soát JSON, còn cần đối chiếu camera/point cloud và xác nhận bản sửa trước khi chốt biên bản.

Các nguyên tắc từ những ca đã xử lý: giữ một GID cho cùng vật thể; phân biệt ra khỏi vùng với bị che; kiểm kích thước và cao độ ở từng frame, không chỉ kiểm đủ ID. Bản gốc phải giữ nguyên để đối chiếu trước và sau sửa.

## 6. Cập nhật sau PR #35 của Dũng

Theo lựa chọn của Quang, đã đồng bộ LWH của 8 GID (2, 3, 4, 5, 6, 7, 8, 12) với kích thước F3 của Dũng, áp dụng xuyên suốt Track và giữ nguyên cao độ đáy mỗi keyframe. Cập nhật bảng bàn giao F7 cho Trại. Bản này cần kiểm lại hình học sau đổi kích thước; xác nhận PASS trước đó không được tự coi là kiểm duyệt cho bản mới. Không sửa dữ liệu Phase 1 hoặc JSON gốc.
