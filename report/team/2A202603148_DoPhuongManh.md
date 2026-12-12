# Báo cáo cá nhân — Đỗ Phương Mạnh (2A202603148)

## 1. Thông tin thành viên

- Họ tên: Đỗ Phương Mạnh
- MSSV: `2A202603148`
- Email: …
- STT trong nhóm: 3
- Khúc phụ trách: frame 6–9 (gồm cả hai đầu)
- Vai trò: Giữ sổ ID

## 2. Phần việc phụ trách

Quản lý `SO_ID.csv`. Đối chiếu các `gid` mới do từng người cấp, kiểm tra lớp, mô tả, frame đầu, frame cuối và người cấp. Phối hợp xử lý các lỗi thiếu, trùng hoặc đổi `gid` trong `khac_biet_p2.csv`.

## 3. Công việc được giao theo từng phase

- **Hiệu chỉnh:** Gán độc lập frame 0 và 12, sau đó so số lượng vật, lớp, hướng và kích thước với cả nhóm.
- **Phase 1:** Gán cuboid ở chế độ Shape cho frame 6–9. Xuất `nop_bai/p1/3.json` và lưu bản gốc trước kiểm chéo.
- **Kiểm chéo:** Kiểm khúc 9–12 của Lương Đức Mạnh (STT 4) ở cả hai phase. Đối chiếu tại frame gối 6 và 9 với người phụ trách khúc liền kề, ghi lỗi vào `KIEM_CHEO.md` và sửa các lỗi trong khúc của mình.
- **Phase 2:** Gộp cuboid của cùng vật thành Track, gán `gid` nhất quán và tua kiểm tra bằng **Color by → Instance**. Nhận `gid` từ Trang tại frame 6, ghi `gid` mới vào sổ và bàn giao `gid` tại frame 9 cho Lương Đức Mạnh. Xuất `nop_bai/p2/3.json` và lưu bản gốc trước kiểm chéo.

## 4. Bằng chứng cần nộp

- Bản gốc cá nhân: `nop_bai/p1/goc/3.json`, `nop_bai/p2/goc/3.json`
- Bản sau kiểm chéo: `nop_bai/p1/3.json`, `nop_bai/p2/3.json`
- Sản phẩm theo vai trò: `SO_ID.csv`.

## 5. Kết quả thực tế và tự đánh giá

- Công việc đã hoàn thành: …
- Bài học rút ra: …

[Xem quy trình phân công nhóm 6 người](../../PHOI_HOP.md).
