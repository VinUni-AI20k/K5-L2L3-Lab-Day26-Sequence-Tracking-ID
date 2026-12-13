# Áp dụng gid Quang lên CVAT

> Lịch sử chuẩn bị ID trước commit `99cd6ab`. Quang hiện đã đủ gid, có bản gốc và đã sửa Cyclist; xem [trạng thái mới](TRANG_THAI_P2.md). Không chạy lại công cụ ID cũ sau khi đổi hình học.

## Đã chuẩn bị

- `Quang_P2_da_dien_gid.zip`: từ chính backup Quang, đã điền đủ 17 ID theo sổ chung và đổi Track Truck thành Car (`gid=4`) theo review.
- `nop_bai/p2/1.json`: bản làm việc đã điền ID, chưa có xác nhận bản này đã được áp dụng lên job đang mở.
- `Quang_P2.zip`: bản xuất trước sửa vẫn giữ nguyên.
- Chưa tạo `nop_bai/p2/goc/1.json`; công cụ sẽ lấy bản xuất thật từ CVAT sau khi kiểm tra kết quả.
- Không đổi hình học/keyframe, không sửa P1 hoặc bản gốc của thành viên khác.

## Sửa trực tiếp job đang mở

1. Lưu job P2 bằng **Ctrl+S** trên CVAT.
2. Tại thư mục repo chạy:

   ```bash
   python3 tools/cvat_dien_gid.py --apply
   ```

3. Nhập URL job P2 đang mở, ví dụ `http://localhost:8080/tasks/123/jobs/456`, rồi tên đăng nhập CVAT. Mật khẩu nhập kín tại terminal, không lưu ra tệp hoặc đưa lên Git.
4. Công cụ kiểm tên task có `P2`, đúng 17 Track và khớp hình học frame 0 của bản đã đối chiếu trước khi ghi. Nó chỉ cập nhật `gid`, lớp Car đã duyệt và các mã thuộc tính cần đổi theo lớp; không xóa/tạo lại Track.
5. Sau khi cập nhật, công cụ đọc lại ID/lớp và đối chiếu hình học, xuất backup `Quang_P2_co_gid.zip`, cập nhật JSON P2 và tạo bản gốc nếu chưa có. Bản gốc đã có được giữ nguyên.
6. Tải lại trang CVAT để thấy ID mới trước khi tiếp tục thao tác.

Nếu muốn chỉ xem trước, bỏ `--apply`. Nếu job không khớp hoặc đang trống, công cụ dừng trước khi sửa.

## Cách dùng bản ZIP đã chuẩn bị

Nếu chưa chạy công cụ: **Tasks → + → Create from backup** → chọn `Quang_P2_da_dien_gid.zip`, mở task tên `P2_Quang_GID_CHUAN`. Cần xác nhận thực tế có đủ 17 Track và ID trên giao diện; chưa đánh dấu khôi phục thành công chỉ từ việc kiểm JSON.

Sổ ID: [SO_ID.csv](../../SO_ID.csv). Bảng đối chiếu: [17 Track của Quang](bang_gid_quang_p2.md). Bản đồ cho công cụ: [quang_p2_gid_map.json](quang_p2_gid_map.json).
