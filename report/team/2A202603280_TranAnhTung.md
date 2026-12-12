# Báo cáo cá nhân — TranAnhTung-2A202603280

## 1. Thông tin thành viên

- Họ tên: Trần Anh Tùng
- MSSV: 2A202603280
- Email: —
- STT trong nhóm (khớp `2.json`): 2
- Khúc phụ trách (frame): 3–7
- Vai trò trong nhóm: Giữ guideline (QUYET_DINH.md)

## 2. Phần việc phụ trách

Giữ `QUYET_DINH.md`, gán khúc 3–7 (gối frame 3 và 7), kiểm chéo khúc 7–11 của Chu Thiên Phú.

## 3. Đóng góp cụ thể

- **Hiệu chỉnh (frame 0 và 12):** Cùng Việt Anh ghi sáu quy ước đầu trong `QUYET_DINH.md`.
- **Phase 1 (cuboid):** Bản gốc có 86 cuboid ở frame 3–7; bản sau kiểm chéo có 87 (54 Pedestrian, 18 Car, 5 Cyclist, 5 Van, 5 Truck).
- **Kiểm chéo & sửa lỗi:** `KIEM_CHEO.md` có 10 dòng kiểm khúc 7–11 (cặp 2 → 3), gồm vật gán sót, đáy box lơ lửng, kích thước không ổn định và thuộc tính. Trong `2.json` đã chỉnh một box ở frame 3 và thêm Pedestrian (21,3; −9,2) ở frame 7.
- **Phase 2 (tracking & `gid`):** rà và chốt `nop_bai/p2/2.json` cho frame 3–7 với 18 `gid`, nhận ID từ frame gối 3 và bàn giao tại frame gối 7; đối chiếu Track với cuboid Phase 1, ảnh camera và LiDAR trước khi lưu bản trong `goc/`.

## 4. Bằng chứng

- Bản gốc cá nhân: `nop_bai/p1/goc/2.json`, `nop_bai/p2/goc/2.json`
- Bản sau sửa: `nop_bai/p1/2.json`, `nop_bai/p2/2.json`
- Ghi nhận khác (nếu có): `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`

## 5. Tự đánh giá và bài học rút ra

- **Làm được:** khúc 3–7 gần như không phải sửa sau kiểm chéo (một box chỉnh, một box thêm); kiểm chéo khúc 7–11 tìm ra nhiều vật bị sót.
- **Cần cải thiện:** gid 5 đã ra khỏi ảnh từ frame 5 và gid 4 từ frame 7 nhưng vẫn còn box. Chiều cao Truck (2,63–2,75 m) khác các khúc khác (2,6 m).
- **Bài học:** hai người cùng sai ở frame gối thì `ghep.py` vẫn báo 0 bất đồng, nên phải nhìn lại ảnh. Kích thước mỗi xe nên chốt trước khi chia khúc.
