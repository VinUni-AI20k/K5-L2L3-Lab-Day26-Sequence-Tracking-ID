# Kết quả tự kiểm Phase 1

Snapshot bản ghép đã khóa theo yêu cầu Quang tại commit `Phase 1`/tag `phase-1`, còn 24 dòng QC mở; không sửa dữ liệu P1 sau mốc này.

- Đã đủ `1.json`–`5.json` và 5 bản gốc.
- Bản ghép: `nop_bai/p1/nhom.json`, **303 Shape, đủ frame 0–24**, chưa có Track và chưa gán `gid`.
- [CSV lần ghép đủ 5 người đầu tiên](khac_biet_p1_lan_dau.csv): **25 dòng**.
- [CSV hiện tại](khac_biet_p1_hien_tai.csv): **24 dòng**, sau khi đổi lớp đúng một khối frame 3 từ Truck sang Car theo review STT5 trong `KIEM_CHEO.md`.
- Còn theo frame: **3: 8**, **7: 5**, **11: 3**, **16: 8**.
- Còn theo loại: **19 lệch kích thước >15%**, **4 chỉ một bên gán**, **1 lệch hướng >15°**.
- Biên bản kiểm chéo thủ công và trạng thái xử lý: [KIEM_CHEO.md](../../KIEM_CHEO.md).

## Xem bản ghép trên CVAT

1. Mở `http://localhost:8080` → **Tasks → + → Create from backup**.
2. Chọn `nhom_p1.zip` ở gốc repo, đặt tên task **QC_Nhom_P1**.
3. Mở job, tua đủ 0–24; ưu tiên các frame 3, 7, 11, 16 và các nhận xét trong biên bản.
4. Sau mốc khóa, chủ khúc sửa trên task P2, xuất vào `nop_bai/p2/`; giữ nguyên toàn bộ P1.
5. Khi làm P2, ghép đủ 5 tệp P2 bằng `--track`, lưu báo cáo riêng; giữ số liệu P1 tại mốc khóa.

ZIP là tệp cục bộ được Git bỏ qua; máy khác tạo lại bằng `tools/ghep.py`. Chỉ số 0 lỗi của công cụ kiểm cấu trúc không thay thế việc xử lý các chênh lệch và kiểm trực quan trên CVAT.
