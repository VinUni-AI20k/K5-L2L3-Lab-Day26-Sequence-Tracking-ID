# Báo cáo cá nhân — Bùi Thị Thường — 2A202603136

## 1. Thông tin thành viên

- Họ tên: Bùi Thị Thường
- MSSV: 2A202603136
- Email: Chưa cung cấp
- STT trong nhóm (khớp `5.json`): 5
- Khúc phụ trách: frames 16–24
- Vai trò: rà hướng và kích thước; kiểm chéo khúc STT1 theo lịch nhóm

## 2. Phần việc phụ trách

Thực hiện Phase 1 cho các frame 16–24 trên CVAT và rà soát khúc của STT1 trong task review. Khúc frame 16 có phần giao với STT4, cần chú ý đối chiếu vật thể tại ranh giới.

## 3. Đóng góp cụ thể

- **Phase 1 (cuboid):** Bản `nop_bai/p1/5.json` hiện có 69 shape, chỉ thuộc frames 16–24; bản gốc được giữ tại `nop_bai/p1/goc/5.json`. Phase 1 dùng Shape, chưa tạo Track hay gán `gid`.
- **Kiểm chéo & sửa lỗi:** Rà task review P1 ghép tạm từ STT1, STT2, STT4 và STT5 (chưa có dữ liệu STT3). Ghi vào `KIEM_CHEO.md` các phát hiện với STT1:
  - Frame 0, Cyclist: box cao hơn mặt đường, còn điểm LiDAR phía dưới, phần trên dư so với đỉnh đầu và kích thước cần chỉnh.
  - Frame 0, Car gần Truck nhất: đáy box ước tính thấp hơn nhẹ so với các điểm LiDAR mặt đường gần đó; do điểm thưa, đề nghị chủ khúc xác nhận trên Side view.
  - Frame 3, Car: box ngắn, thiếu phần đuôi xe.
  - Frame 3, box tại x≈38.4 m, y≈3.7 m: đang gán Truck nhưng cần đổi class thành Car.
- **Phase 2 (tracking & `gid`):** Task CVAT 67 đã được xuất thành `nop_bai/p2/5.json` và bản gốc `nop_bai/p2/goc/5.json`; dữ liệu còn cần rà và chốt với nhóm trước khi coi là hoàn chỉnh.
- **Chuẩn bị tiếp Phase 2:** Theo yêu cầu Khôi, trợ lý nhập bản QC do Manh sửa vào task CVAT local `67`, tạo 10 Track nháp từ 67 Shape và rà dữ liệu P2 của Quang tại `report/qc/kiem_cheo_p2_thuong_quang.md`. Bản tracking được ghi nguồn tự động, chỉ để rà soát và không thay thế gán tay theo quy định bài; chi tiết tại `report/qc/p2_5_nhap_tu_dong.md`. Chưa có xác nhận kiểm chéo trực quan của Thường.
- **Cập nhật task 67:** Sau khi Khôi báo hoàn thành Phase 2, task có 17 Track; 7 Track mới ban đầu chưa điền `gid` (bản trước khi điền tại `report/qc/p2_5_task67_sau_khoi_hoan_thanh.json`). Khôi xác nhận bảy vật còn trong vùng gán; trợ lý điền `gid` 1 và 7–12 theo vị trí/thứ tự trong các khúc trước. Danh tính, phạm vi ghi trong sổ và các Track nháp cũ cần được xác nhận trước khi coi là hoàn chỉnh.

## 4. Bằng chứng

- Bản P1: `nop_bai/p1/5.json`
- Bản gốc P1: `nop_bai/p1/goc/5.json`
- Biên bản kiểm chéo: `KIEM_CHEO.md`
- Task review là bản ghép tạm, thiếu dữ liệu STT3; các phát hiện trên chỉ phản ánh phần đã có để kiểm tra.

## 5. Tự đánh giá và bài học rút ra

Rà cuboid cần đối chiếu đồng thời RGB, point cloud và các hình chiếu Side/Top/Front. Ước lượng đáy từ tọa độ hoặc vài điểm LiDAR lân cận chưa đủ để kết luận mặt đường; khi điểm thưa cần ghi rõ mức độ chắc chắn và nhờ chủ khúc xác nhận. Khi kiểm chéo, cần nêu cụ thể frame, vật thể và hướng sửa, đồng thời giữ nguyên bản gốc trước khi chủ khúc cập nhật.
