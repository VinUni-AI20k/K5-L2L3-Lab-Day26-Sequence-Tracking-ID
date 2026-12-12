# Kiểm tra và sửa P2 sau đối chiếu của Khôi

## Kết quả đã xác minh

- Đã sửa Cyclist gid 6 trên CVAT và xuất `Quang_P2_sua_khoi_20261212_231032_751283.zip`; backup khớp từng byte với `nop_bai/p2/1.json`, bản gốc giữ nguyên. Chạy lại công cụ với gid 6 hiện báo **0 keyframe thay đổi**.
- Cột kích thước Quang **trước sửa** trong 11 dòng Khôi gửi khớp `goc/1.json` khi làm tròn 0,001 m. Sau đồng bộ main `77f4008`, đã đối chiếu trực tiếp JSON Khôi: 17/17 gid/lớp tại frame 3 khớp; số cặp vượt 15% giảm **11 → 10**. Gid 6 còn lệch khoảng 0,078% do số làm tròn.
- Đáy Car `gid=4` của Quang frame 3 là **−1,569841 m**; JSON Khôi xác nhận khoảng −1,751 m. Chênh lệch này chưa tự xác định được mặt đường đúng.
- Quang giữ kích thước cố định trong các Track 0–3. Giang đã sửa theo QC ở commit `cd81d0d`: kích thước các Track hiện trong giới hạn guideline khi kiểm JSON; bảng rà soát đã được tạo lại từ bản mới.
- Giang `gid=12` tại frame 9 đã có `occluded=true`. Car `gid=3` của Giang đã có keyframe 7 với `occluded=true` sau khi Giang rà camera/point cloud. Lịch sử phép đếm 8–9 điểm và phản hồi Giang được giữ trong biên bản; không tự thêm/xóa hoặc đổi cờ thay chủ khúc.
- Đã xem ảnh RGB frame 3/7 và point cloud. Trong footprint hiện tại của Car gid=4 ở frame 3 có 3 điểm thô thấp hơn đáy trong khoảng 0,30 m; điểm thấp nhất khoảng −1,73 m. Điểm thô có thể thuộc mặt đường/vật khác, không đủ để tự chốt đáy hay lấy box lớn hơn làm chuẩn.
- Ảnh người dùng gửi là trang danh sách task; không phải Side view của box. Hình bên dưới được dựng từ dữ liệu PCD của bài để hỗ trợ rà soát.

[Bảng số liệu và biến thiên đầy đủ](khoi_preview/RA_SOAT_P2_KHOI.md) · [Hình Top/Side/Front frame 3](khoi_preview/so_sanh_frame3.png).

Hình minh họa giữ XY/hướng của Quang khi vẽ kích thước đề xuất; không coi đó là pose gốc của Khôi. Màu đỏ là Quang; màu xanh là bộ kích thước Khôi gửi. Đáy xe màu xanh dùng số Khôi báo, đáy Cyclist màu xanh giữ nguyên đáy Quang.

## Xem trước mà chưa sửa dữ liệu

```bash
python3 tools/cvat_sua_kich_thuoc.py --plots
```

Mặc định chỉ đề xuất **Cyclist gid=6: 2,351 × 0,573 × 1,926 m**, bộ Khôi đã chọn để nhóm rà. Đề xuất áp dụng một kích thước cho toàn Track, kể cả keyframe Outside cuối; `gid`, lớp, hướng, XY và các cờ hiện/che giữ nguyên.

Khi chiều cao đổi, mặc định giữ đáy hiện tại ở từng keyframe:

```text
z_mới = (z_cũ − cao_cũ/2) + cao_mới/2
```

Giữ đáy không có nghĩa đã xác định đúng mặt đường. Có thể chọn `anchor=center` trong profile để giữ tâm thay vì giữ đáy; chỉ điền `bottom_z_by_frame` khi đã chốt cao độ cụ thể từ Side view. Trường `reported_khoi_bottom_frame3` là ghi chú đối chiếu, không tự được áp dụng.

## Áp dụng bộ đã chọn lên task P2 của Quang

Sau khi rà đề xuất, lưu job P2 bằng Ctrl+S rồi chạy:

```bash
python3 tools/cvat_sua_kich_thuoc.py --gids 6 --user tool_admin --apply
```

Mặc định là **task 15/job 15**. Mật khẩu nhập kín tại terminal. Công cụ kiểm đúng P2, đúng 17 Track và gid, dừng nếu kích thước đã đổi ngoài bản đối chiếu; lưu audit trước sửa; chỉ PATCH Track đã chọn rồi đọc lại để xác minh.

Khi thành công:

- Xuất `Quang_P2_sua_khoi_<thời_gian>.zip`.
- Cập nhật **chỉ** `nop_bai/p2/1.json`.
- Giữ nguyên `nop_bai/p2/goc/1.json`, mọi bản gốc khác và toàn bộ P1 đã khóa.
- Tải lại CVAT để thấy dữ liệu mới. Sau kiểm lại, commit/push bản làm việc mới để Khôi nhận được.

**Chưa áp dụng tự động 10 bộ còn lại.** Các chiều cao người đi bộ khoảng 1,30 m và đáy Car cần nhóm xác nhận; không co box chỉ để hết cảnh báo. Khi đã chốt thêm gid nào, sửa bộ kích thước/anchor trong [profile](khoi_review_p2.json) và chọn đúng gid bằng `--gids`. Không dùng lựa chọn đó để khẳng định các nhận xét hình học đã được kiểm xong.

## Phạm vi kiểm thử

9 kiểm thử đã qua: chỉ sửa Track đã chọn; giữ đáy/tâm theo tùy chọn; ghi đáy riêng theo frame; chạy lại không sửa thêm; từ chối kích thước cũ đã thay đổi/ID trùng; từ chối profile trỏ vào P1, bản gốc hoặc thành viên khác; không sửa tệp nộp khi xem trước và không ghi đè bản gốc khi xuất. Người dùng đã chạy áp dụng tại máy; lần kiểm sau đối chiếu bản xuất và JSON làm việc, không yêu cầu lại mật khẩu.
