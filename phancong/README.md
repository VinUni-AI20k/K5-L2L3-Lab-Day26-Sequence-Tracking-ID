# Phân công công việc

Các phiếu cá nhân bên dưới là checklist hoàn thành. Chỉ đánh dấu khi đã có bằng chứng trong repo hoặc đã được người phụ trách xác nhận.

## Chia khúc 5 người

| STT | Khúc được gán | Frame gối |
| --: | ------------: | --------- |
| 1 | 0–3 | 3 với STT 2 |
| 2 | 3–7 | 3 với STT 1; 7 với STT 3 |
| 3 | 7–11 | 7 với STT 2; 11 với STT 4 |
| 4 | 11–16 | 11 với STT 3; 16 với STT 5 |
| 5 | 16–24 | 16 với STT 4 |

Hai thành viên cùng gán frame gối để so vật, lớp, kích thước và hướng. Khi ghép, `tools/ghep.py` giữ frame gối cho thành viên đứng trước; cả hai vẫn chịu trách nhiệm kiểm và thống nhất kết quả ở frame đó.

## Lịch kiểm chéo

Kiểm theo vòng: 1 → 2 → 3 → 4 → 5 → 1. Người kiểm ghi phát hiện vào `KIEM_CHEO.md`; chủ khúc xử lý và cập nhật bản làm việc, không sửa bản trong `nop_bai/p1/goc/` hoặc `nop_bai/p2/goc/`.

## Quy tắc hoàn thành

- Mỗi checklist cần đủ dấu chọn và hiện vật được lưu đúng đường dẫn.
- Bản `goc/` là bản gốc cá nhân, chép ngay sau khi xuất từ CVAT và giữ nguyên.
- Trước khi push Phase 1, trưởng nhóm chạy tự kiểm và chốt commit `Phase 1`; sau mốc đó không sửa `nop_bai/p1/`.
- Checklist không thay thế việc kiểm tra chất lượng cuboid/Track trên CVAT theo `GUIDELINE.md` và `RUBRIC.md`.
