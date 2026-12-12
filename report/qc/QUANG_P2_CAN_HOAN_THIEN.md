# P2 Quang — bản xuất đầu đang thiếu ID

> Lịch sử chuẩn bị ID trước commit `99cd6ab`. Quang hiện đã đủ gid, có bản gốc và đã sửa Cyclist; xem [trạng thái mới](TRANG_THAI_P2.md). Không chạy lại công cụ ID cũ sau khi đổi hình học.

Nguồn: `Quang_P2.zip`, task `p2`. Đã lấy nguyên `annotations.json` vào `nop_bai/p2/1.json` làm **bản nháp**.

- Có **17 Track**, không còn Shape rời.
- Các Track có keyframe 0, 1, 2, 3 và Outside tại frame 4; phần gán cá nhân là 0–3.
- **17/17 Track chưa có `gid`.** `SO_ID.csv` lúc nhận bản này chỉ có tiêu đề; hiện đã đồng bộ sổ chung 18 ID từ Giang/main.
- Chưa chốt `nop_bai/p2/goc/1.json`; hoàn thiện ID, lưu/xuất lại từ CVAT rồi giữ bản gốc trước kiểm chéo.
- Chưa xác nhận đúng danh tính từng Track, lớp/kích thước, biên với Khôi hoặc các QC P1 còn mở.

## Việc làm ngay trên CVAT

1. Mở task `p2` đang có 17 Track.
2. Trong Objects, mở **DETAILS → gid** của từng Track và nhập ID số nguyên dương. Dùng ID đã có theo đúng vật/mô tả trong `SO_ID.csv`, không nhập 1–17 theo thứ tự Track; số mới phải thống nhất với Giang.
3. Ghi cùng số đó vào `SO_ID.csv` với lớp, mô tả phân biệt, frame đầu/cuối đã xác nhận và người cấp là `1`.
4. Tại frame 3, chỉ từng vật/ID cho Khôi để nối tiếp bằng cùng ID.
5. Rà lại `Color by → Instance`, lưu `Ctrl+S`, Backup Task và tải bản ZIP đã có ID. Lúc đó xuất bản làm việc và bản gốc P2.

Không đổi dữ liệu P1 đã khóa. Vật/Track đã có không cần vẽ hoặc Merge lại chỉ để thêm `gid`.
