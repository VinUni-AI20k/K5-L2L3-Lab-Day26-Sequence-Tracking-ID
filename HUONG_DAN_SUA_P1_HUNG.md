# Hướng dẫn sửa Phase 1 cho Hùng

## Phạm vi

- Người sửa: Hùng, STT 5.
- Khúc phụ trách: frame `16–24`.
- Người kiểm chéo: Hương, STT 4.
- Đây là các lỗi Hương quan sát trên task kiểm tra Phase 1. Hùng cần xác nhận lại từng lỗi bằng ảnh camera và point cloud trước khi sửa.

## Quy tắc bảo toàn bản gốc

- Chỉ sửa bản làm Phase 1 trên CVAT rồi xuất lại `nop_bai/p1/5.json`.
- Không sửa hoặc ghi đè:

```text
nop_bai/p1/goc/5.json
```

- Phase 1 dùng cuboid Shape, không dùng Track.
- Không điền `gid` trong Phase 1.
- Sau khi sửa, xuất lại `annotations.json`, kiểm tra JSON và gửi bản mới cho Hương kiểm tra lại.

## Các lỗi cần xử lý

### 1. Frame 16 — Car id 199

- Lỗi: Chưa bật thuộc tính `occluded`.
- Việc cần làm: Kiểm tra vật trên ảnh 2D và point cloud. Nếu vật bị che hoàn toàn nhưng vẫn tiếp tục xuất hiện trong chuỗi, bật trạng thái **Occluded** ở đúng frame; không nhầm với thuộc tính số `occlusion`.
- Trạng thái: Chưa sửa.

### 2. Frame 17 — Car id 213

- Lỗi: Có cuboid nhưng không quan sát được vật tương ứng trong ảnh 2D.
- Việc cần làm: Đối chiếu point cloud. Nếu không có vật hợp lệ theo guideline, xóa cuboid.
- Không xóa nếu point cloud chứng minh có vật hợp lệ dù camera bị che; khi đó ghi chú lại để Hương đối chiếu.
- Trạng thái: Chưa sửa.

### 3. Frame 17 — Cyclist

- Lỗi: Có cuboid Cyclist nhưng không thấy vật tương ứng trong ảnh 2D.
- Việc cần làm: Xác minh bằng point cloud và điều kiện gán. Nếu không phải Cyclist hợp lệ, xóa cuboid.
- Trạng thái: Chưa sửa.

### 4. Frame 17 — Cụm Pedestrian góc dưới phải, gồm id 206

- Lỗi: Cụm Pedestrian thừa; không quan sát được người hợp lệ trong ảnh 2D.
- Việc cần làm: Kiểm tra từng cuboid trong cụm bằng ảnh camera và point cloud. Xóa id 206 và các cuboid thừa tương ứng nếu không có vật hợp lệ.
- Trạng thái: Chưa sửa.

### 5. Frame 18 — Car id 229

- Lỗi: Chưa bật thuộc tính `occluded`.
- Việc cần làm: Xác minh vật bị che hoàn toàn nhưng vẫn còn trong chuỗi; bật **Occluded** nếu đúng. Không nhầm với `occlusion = 1/2`.
- Trạng thái: Chưa sửa.

### 6. Frame 18 — Car id 230

- Lỗi: Cuboid thừa, không quan sát được vật tương ứng.
- Việc cần làm: Đối chiếu camera và point cloud; xóa nếu không có vật hợp lệ.
- Trạng thái: Chưa sửa.

### 7. Frame 18 — Cyclist

- Lỗi: Cuboid Cyclist thừa, không quan sát được vật tương ứng.
- Việc cần làm: Xác minh điều kiện có ít nhất 10 điểm LiDAR và có người đang ngồi trên xe đạp. Nếu không đạt, xóa cuboid.
- Trạng thái: Chưa sửa.

### 8. Frame 18–19 — Car phía sau xe Van

- Lỗi: Thiếu một Car nằm phía sau xe Van. Vật này xuất hiện ở cả F18 và F19 nhưng chưa được gán.
- Việc cần làm: Tạo cuboid Shape cho Car ở cả F18 và F19, nếu vật đáp ứng điều kiện gán. Kiểm tra vị trí, lớp, kích thước, hướng và đáy chạm mặt đường.
- Trạng thái: Chưa sửa.

### 9. Frame 19 — Car và Cyclist

- Lỗi: Có cuboid Car/Cyclist thừa.
- Việc cần làm: Kiểm tra từng box trên ảnh camera và point cloud; xóa các box không tương ứng vật hợp lệ. Không xóa chỉ vì camera bị che nếu point cloud vẫn xác nhận vật đủ điều kiện.
- Trạng thái: Chưa sửa.

### 10. Frame 19–22 — Thuộc tính Occluded của các Car

- Lỗi: Thiếu thuộc tính/trạng thái `occluded`, lặp lại từ F19 đến F22.
- Việc cần làm: Rà từng frame F19, F20, F21, F22. Với vật bị che hoàn toàn nhưng vẫn tiếp tục tồn tại, bật **Occluded** ở đúng frame. Nếu chỉ bị che một phần, dùng thuộc tính số `occlusion` theo guideline; không bật nhầm trạng thái Occluded.
- Trạng thái: Chưa sửa.

### 11. Frame 18–24 — Cụm Pedestrian góc dưới phải

- Lỗi: Cụm cuboid Pedestrian thừa lặp lại từ F18 đến F24; không quan sát được vật hợp lệ trong ảnh 2D.
- Việc cần làm: Rà từng frame F18, F19, F20, F21, F22, F23, F24. Xác minh camera và point cloud, sau đó xóa từng box thừa. Không xóa nhầm người thật bị che khuất.
- Trạng thái: Chưa sửa.

## Checklist trước khi gửi lại

- [ ] Đã kiểm tra lại từng lỗi bằng camera và point cloud.
- [ ] Đã xóa cuboid thừa đã xác nhận.
- [ ] Đã thêm Car phía sau xe Van ở F18 và F19 nếu đủ điều kiện gán.
- [ ] Đã xử lý Car id 199 ở F16.
- [ ] Đã xử lý Car id 229 ở F18.
- [ ] Đã rà thuộc tính Occluded từ F19 đến F22.
- [ ] Đã rà và xử lý cụm Pedestrian góc dưới phải từ F17 đến F24.
- [ ] Vẫn dùng Shape, không tạo Track.
- [ ] Không điền `gid`.
- [ ] Đã lưu bản gốc tại `nop_bai/p1/goc/5.json` và không sửa file đó.
- [ ] Đã xuất bản làm mới thành `nop_bai/p1/5.json`.
- [ ] Đã gửi file mới cho Hương kiểm tra lại.

## Kết quả cần gửi lại

Hùng cần gửi:

1. File `nop_bai/p1/5.json` mới.
2. Danh sách lỗi đã sửa, lỗi không sửa và lý do.
3. Nếu có lỗi không chắc, ghi rõ frame, tọa độ/mô tả vật và câu hỏi cần nhóm chốt.

Hương chỉ đổi trạng thái trong `KIEM_CHEO.md` sang `Đã sửa` sau khi kiểm tra lại bản mới trên CVAT hoặc JSON xuất lại.
