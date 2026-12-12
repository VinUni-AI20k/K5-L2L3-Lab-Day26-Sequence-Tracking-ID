# Báo cáo cá nhân — Nguyễn Việt Anh · 2A202603095

## 1. Thông tin thành viên

- Họ tên: Nguyễn Việt Anh
- MSSV: 2A202603095
- Email: —
- STT trong nhóm (khớp `1.json`): 1
- Khúc phụ trách (frame): 0–3
- Vai trò trong nhóm: Trưởng nhóm

## 2. Phần việc phụ trách

Tôi phụ trách gán nhãn và theo dõi các vật ở frame 0–3. Tại frame 3, tôi đối chiếu nhãn với Trần Anh Tùng, người phụ trách frame 3–7, và bàn giao các `gid` để Tùng nối tiếp từng vật. Với vai trò trưởng nhóm, tôi quản lý repo, cập nhật [phân công](../../TEAM.md) và kiểm tra kết quả ghép của hai phase.

## 3. Đóng góp cụ thể

### Hiệu chỉnh và kiểm chéo Phase 1

Tôi cùng Tùng ghi sáu quy ước đầu trong [sổ quyết định](../../QUYET_DINH.md) khi hiệu chỉnh frame 0 và 12. Trong khúc của mình, tôi áp dụng quy ước về xe đi ngược chiều để đổi nhãn chiếc Volkswagen Transporter từ Car sang Van ở frame 2 và 3.

Bản gốc có 86 cuboid. Sau khi đối chiếu với ảnh camera, tôi bỏ 32 box phía sau xe ghi hình. Ở frame 3, tôi bổ sung hai Pedestrian và hai Car từ bản của Tùng, đồng thời hạ đáy box của người đi bộ bị cắt ở mép phải và đánh dấu `truncated = có`. Hai khúc thống nhất dùng box của tôi cho Pedestrian tại (12,9 m, −5,0 m).

Sau kiểm chéo, khúc 0–3 còn 58 cuboid, gồm 38 Pedestrian, 10 Car, 4 Cyclist, 4 Truck và 2 Van. Tôi cũng chốt giữ Pedestrian ở frame 7 và hai người ở xa tại frame 16 theo [biên bản kiểm chéo](../../KIEM_CHEO.md).

### Theo dõi vật và bàn giao ID ở Phase 2

Trong bản cá nhân, tôi gộp 14 Track và giữ 4 Shape chỉ xuất hiện ở frame 3 trong khúc của mình. Tôi cấp `gid` từ 1 đến 18 cho cả hai loại đối tượng. Khi chỉnh kích thước Pedestrian có `gid` 5, tôi làm mất keyframe 1–3. Box đứng yên ở vị trí ban đầu và chứa 0 điểm LiDAR tại frame 2 và 3. Sau khi tôi khôi phục các keyframe, hai box lần lượt chứa 160 và 157 điểm.

Khi rà lại frame 0–2, nhóm bổ sung hai người sau xe đỗ (`gid` 15, 16) và chiếc Mercedes đen (`gid` 17) ở cả ba frame. Nhóm cũng sửa hướng Van ở frame 2. Ba vật được bổ sung sớm hơn làm tổng số lượt cuboid tăng từ 58 lên 67. Tại frame 3 và 4, bản ghép đều có đủ 18 ID đã bàn giao.

## 4. Bằng chứng

| Bản đối chiếu | Frame 0 | Frame 1 | Frame 2 | Frame 3 | Tổng lượt cuboid |
|---|---:|---:|---:|---:|---:|
| [Phase 1 gốc](../../nop_bai/p1/goc/1.json) | 22 | 22 | 21 | 21 | 86 |
| [Phase 1 sau kiểm chéo](../../nop_bai/p1/1.json) | 13 | 13 | 14 | 18 | 58 |
| [Phase 2 cá nhân](../../nop_bai/p2/goc/1.json) | 13 | 13 | 14 | 18 | 58 |
| [Phase 2 cắt từ bản nhóm](../../nop_bai/p2/1.json) | 16 | 16 | 17 | 18 | 67 |

Mỗi vật được tính một lượt ở từng frame mà box xuất hiện. Có thể đối chiếu lớp và khoảng frame của từng `gid` giữa [sổ ID](../../SO_ID.csv) và [bản ghép Phase 2](../../nop_bai/p2/nhom.json).

## 5. Tự đánh giá và bài học rút ra

Tôi đã bàn giao đủ 18 `gid` ở frame 3 và giữ được từng ID sang frame 4. Phần tôi cần cải thiện là xác định vật nào nằm trong ảnh camera. Ở lượt đầu, tôi giữ thừa 32 box phía sau xe nhưng lại bỏ sót hai người sau xe đỗ và chiếc Mercedes đen ở frame 0–2.

LiDAR quét 360°, còn camera chỉ nhìn về phía trước. Lần sau, tôi sẽ đối chiếu từng cụm điểm với ảnh camera trước khi giữ box, rồi xem lại các frame liền kề để tìm những vật bị che một phần. Từ lỗi ở `gid` 5, tôi cũng rút ra rằng sau mỗi lần chỉnh kích thước, cần tua lại cả Track để kiểm tra vị trí box và các keyframe trước khi xuất bản sao lưu.
