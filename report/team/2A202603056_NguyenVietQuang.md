# Báo cáo cá nhân — Nguyễn Viết Quang — 2A202603056

## 1. Thông tin và phần việc

- Nhóm T12, lớp L2; GitHub `quangts2531`, STT 1, tệp `1.json`.
- Phụ trách frame **0–3**, đối chiếu frame gối 3 với Lê Tuấn Khôi; kiểm chéo khúc Khôi 3–7, nhận kiểm chéo từ Bùi Thị Thường.
- Vai trò trưởng nhóm: thu bài, ghép dữ liệu, chạy tự kiểm và theo dõi hồ sơ nhóm. Email không yêu cầu theo `TEAM.md`.

## 2. Phase 1 — cuboid

Đã gán **68 cuboid Shape**, mỗi frame 0–3 có 17 khối, chưa tạo Track và để trống `gid`. Đã xuất bản làm việc và giữ bản gốc trước sửa kiểm chéo.

Đã kiểm chéo với Khôi; các nhận xét về hai người đi bộ và lớp Cyclist được ghi trong `KIEM_CHEO.md`. Theo review Thường, đã đổi box tại frame 3, x≈38,4 m/y≈3,7 m từ `Truck` sang `Car` ở bản làm việc; bản gốc giữ nguyên. Các nhận xét hình học giữ trạng thái riêng, không đóng chỉ vì đã sửa lớp.

Đã thu đủ bài P1 của 5 người, ghép đúng thứ tự STT thành **303 Shape trên 25 frame (0–24)**. CSV đối chiếu giảm từ 25 xuống 24 dòng sau sửa lớp. Kiểm cấu trúc P1 đạt 0 lỗi; kết quả này không xác nhận toàn bộ box đã đạt hình học.

Snapshot P1 được khóa tại commit **`7266d3a` — `Phase 1`**, tag **`phase-1`**, với 24 cảnh báo QC còn mở. Thư mục `nop_bai/p1/` giữ nguyên sau mốc này. Chưa có bằng chứng giờ bắt đầu buổi để xác nhận mốc trước phút 130. Theo phiếu Khôi cập nhật, nhóm quyết định không gán thử frame 0/12; báo cáo không ghi nhận đã hoàn thành bước hiệu chỉnh này.

## 3. Phase 2 — tracking, ID và sửa kiểm chéo

Từ cuboid cá nhân, đã nối thành **17 Track**, không còn Shape rời trong tệp Quang. Frame 0–3 có 17 box/frame, tổng 68 box hiện; mỗi Track có thêm keyframe Outside ở frame 4, ngoài khúc phụ trách.

Đã điền `gid` theo `SO_ID.csv`: 1–4 là Car, 5 là Van, 6 là Cyclist, 7–17 là Pedestrian. Track ban đầu mang lớp Truck được đổi thành Car (`gid=4`) theo review. Bản P2 đầu đủ ID được push ở commit `99cd6ab`, merge vào main tại `10cc26e`; bản gốc trước kiểm chéo giữ nguyên từ lần xuất đó.

Sau phản hồi Khôi, đã áp dụng kích thước **Cyclist `gid=6`: 2,351 × 0,573 × 1,926 m** lên toàn Track ở task 15/job 15, gồm keyframe 0–4. Công cụ đổi kích thước và tâm z để giữ đáy từng keyframe; các Track còn lại, ID, lớp, XY, hướng và cờ trạng thái không đổi. Bản xuất mới khớp từng byte với `nop_bai/p2/1.json`; `goc/1.json` không bị ghi đè.

Đối chiếu lại với **JSON P2 Khôi trên main (`bcc5be6`)** tại frame 3:

| Nội dung | Kết quả |
|---|---|
| Số Track đối chiếu | 17/17, cùng bộ gid và lớp |
| Cặp lệch kích thước trên 15% trước sửa | 11 |
| Cặp lệch kích thước trên 15% sau sửa gid 6 | 10 |
| Sai khác lớn nhất của gid 6 sau sửa | Khoảng 0,078%, do làm tròn so với JSON Khôi |
| gid còn cần chốt kích thước | 4, 7, 8, 9, 10, 11, 13, 14, 15, 17 |

Car `gid=4` còn chênh đáy: Quang khoảng −1,570 m, Khôi khoảng −1,751 m. Chưa tự hạ box khi chưa chốt mặt đường. Việc giữ đáy khi sửa Cyclist chưa giải quyết thay cho các nhận xét cao độ/độ ôm khối trước đó.

## 4. Bằng chứng và kiểm tra

- [P1 làm việc](../../nop_bai/p1/1.json), [P1 gốc](../../nop_bai/p1/goc/1.json), [P1 ghép](../../nop_bai/p1/nhom.json).
- [P2 sau sửa](../../nop_bai/p2/1.json), SHA-256 `978eff35fcfb51c608d36c167c18c6efa6d947697da14ad003f55a6d9c046ef2`.
- [P2 gốc](../../nop_bai/p2/goc/1.json), SHA-256 `02d417934d78623ea7527e1cbc840654181db376bf0f30fb008fd4f4024a9056`.
- [Biên bản kiểm chéo](../../KIEM_CHEO.md), [sổ ID](../../SO_ID.csv), [sổ quyết định](../../QUYET_DINH.md).
- [CSV P1 lần đầu](../qc/khac_biet_p1_lan_dau.csv), [CSV P1 tại mốc khóa](../qc/khac_biet_p1_hien_tai.csv).
- [Đối chiếu P2 Quang–Khôi](../qc/khoi_preview/RA_SOAT_P2_KHOI.md), [hướng dẫn và công cụ sửa theo QC](../qc/HUONG_DAN_SUA_KHOI_P2.md).

Kiểm JSON Quang: 17 gid duy nhất, lớp khớp sổ, đủ frame 0–3, kích thước cố định trong từng Track. So với bản gốc P2, chỉ kích thước/tâm z của gid 6 thay đổi đúng đề xuất. Công cụ có 9 kiểm thử đạt, gồm giữ P1/bản gốc và không sửa Track ngoài lựa chọn.

## 5. Tự đánh giá, hạn chế và bài học

Đã thực hiện phần tạo cuboid, nối Track, điền ID và sửa Cyclist theo đối chiếu; thu/ghép P1 và kiểm tra tệp nhóm. QC hình học P2 chưa đóng toàn bộ: còn 10 chênh lệch kích thước với Khôi, cần xác nhận cuối từ người kiểm và rà trực quan trạng thái hiện/che khuất.

Sau đồng bộ main `afa5847`, hồ sơ nhóm đã có P2 Thường nhưng còn thiếu `p2/goc/4.json` và `p2/nhom.json`; tệp Manh `p2/4.json` có 66 Shape, chưa có Track hoặc gid. Chưa ghép/tự kiểm P2 nhóm đạt 0 lỗi và chưa xác nhận nộp LMS.

Bài học từ đối chiếu: dùng gid theo vật trong sổ, không theo thứ tự Merge; giữ bản gốc trước sửa; cập nhật cùng kích thước cho toàn Track; dùng cảnh báo số liệu để tìm chỗ cần xem ảnh/point cloud. Số điểm trong hộp hoặc hai box có cùng ID chưa đủ để kết luận box đã đúng.
