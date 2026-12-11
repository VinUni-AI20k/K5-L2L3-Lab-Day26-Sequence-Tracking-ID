# Rules

## Làm bài và liêm chính

- Bài lab làm theo **nhóm 4–6 người** trên một repo fork công khai.
- Mỗi nhóm tự làm, **không xem hoặc sao chép** repo của nhóm khác (dù repo khác để công khai để nộp bài).
- Gán nhãn đúng như quan sát thấy trong point cloud và ảnh camera của `cvat/d26_nhom_backup.zip`.
- Ghi rõ phân công và đóng góp của từng thành viên trong `TEAM.md` và `report/team/<MSSV>_<HoTen>.md`.
- Giữ nguyên bản gốc cá nhân trong `nop_bai/p1/goc/` và `nop_bai/p2/goc/` trước khi sửa theo kiểm chéo. Không chỉnh sửa thư mục `nop_bai/p1/` sau khi đã push commit `Phase 1`.

## AI và công cụ

- **Không được phép** dùng nhãn có sẵn từ nguồn bên ngoài (ví dụ nhãn gốc KITTI) hoặc dùng mô hình dự đoán / auto-annotation để tạo hoặc sửa cuboid và Track thay cho việc gán tay trên CVAT.
- Chỉ được dùng công cụ AI hỗ trợ tra cứu thao tác CVAT, kiểm tra cú pháp Git/Python hoặc rà soát lỗi trình bày tài liệu; mọi quyết định gán nhãn và nội dung báo cáo đều phải do thành viên tự thực hiện và giải thích được khi hỏi đáp.

## Dữ liệu, bản quyền và bảo mật

- Dữ liệu trong `cvat/d26_nhom_backup.zip` có nguồn từ **KITTI Tracking Benchmark** theo giấy phép **CC BY-NC-SA 3.0 Unported** (xem [data/NOTICE.md](data/NOTICE.md)). Chỉ sử dụng cho mục đích học tập phi thương mại; giữ nguyên `data/NOTICE.md` khi fork và không tách dữ liệu, point cloud hay ảnh camera đăng lên nơi khác.
- Không commit mật khẩu, API key, token, tệp `.env`, tệp `.zip` sinh ra từ backup/ghép hoặc tệp giải nén từ CVAT (`data/pointcloud/`, `data/related_images/`, `task.json`, `annotations.json`).
- Repo nộp bài ở chế độ công khai nên khuyến nghị dùng địa chỉ email `noreply` của GitHub trong `git config` để không lộ email cá nhân.

## Nộp muộn và lỗi kỹ thuật

- Hạn nộp và mốc push tại lớp tuân thủ [SUBMISSION.md](SUBMISSION.md). Bài nộp sau deadline mà không có xác nhận gia hạn của Coach sẽ bị trừ điểm theo quy định khóa học.
- Nếu gặp sự cố kỹ thuật (Docker/CVAT không chạy, lỗi backup/ghép file, mất kết nối GitHub/LMS), dừng thao tác ghi đè dữ liệu, chụp ảnh màn hình lỗi kèm lệnh và thông báo nguyên văn rồi báo ngay cho Coach trong buổi để được ghi nhận và hỗ trợ.
