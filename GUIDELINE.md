# Label guideline

Guideline là chuẩn chung. Gặp ca chưa có trong đây thì nhóm chốt một cách làm và ghi vào `QUYET_DINH.md`.

## 1. Gán cái gì

| Lớp | Gồm | Không gồm |
|---|---|---|
| Car | sedan, hatchback, SUV, MPV chở người | |
| Van | xe thùng kín chở hàng, minibus cỡ nhỏ | |
| Truck | xe tải, đầu kéo | rơ-moóc rời đỗ không đầu kéo |
| Pedestrian | người đứng, đi, chạy; người **dắt** xe đạp | người ngồi trong xe, hình trên biển quảng cáo |
| Cyclist | người **đang ngồi** trên xe đạp, một khối cho cả người và xe | xe đạp dựng không người |

Gán vật **nhìn thấy trong ảnh camera**, cách xe ghi hình tối đa **40 m**, có từ **10 điểm LiDAR** trở lên.
Không gán bóng phản chiếu.

Kích thước tham khảo (dài × rộng × cao, mét), chỉ để phát hiện khối vẽ sai rõ ràng:
Car 4 × 1,8 × 1,5 · Van 4,8 × 1,9 × 2 · Truck từ 6 × 2,3 × 2,8 · Pedestrian 0,6 × 0,6 × 1,75 · Cyclist 1,8 × 0,7 × 1,7.

## 2. Vẽ khối thế nào

- **Ôm sát** phần thân: không tính gương, ăng-ten. Người đi bộ tính cả balô, túi đang mang.
- **Đáy** chạm mặt đường, không lơ lửng và không ăn xuống đất.
- **Hướng:** mũi khối chỉ về đầu xe hoặc phía mặt người. Không rõ thì theo hướng di chuyển ở frame trước/sau.
- **Chỉ thấy một phần:** vẽ khối theo kích thước thật của vật, không co lại theo đám điểm.
  Ước lượng kích thước từ frame thấy rõ nhất.
- Soi đủ ba hình chiếu (trên, hông, trước) rồi mới sang khối khác.

## 3. Thuộc tính

| Thuộc tính | Giá trị | Nghĩa |
|---|---|---|
| `occlusion` | `0` / `1` / `2` | thấy gần đủ / bị che dưới một nửa / bị che quá nửa (dùng khi vật còn hiện ≥ 10 điểm) |
| `truncated` | `có` / `không` | bị cắt ở mép ảnh |
| `uncertain` | `có` / `không` | không chắc lớp hoặc kích thước |
| `gid` | số nguyên dương (`1`, `2`, `3`...) | ID chung của nhóm (chỉ điền ở Phase 2; không thêm số 0 ở đầu, không khoảng trắng hay chữ cái) |

## 4. Tracking (Phase 2)

- Một vật ngoài đời = **một Track, một `gid`**, từ lúc xuất hiện đến khi biến mất.
- **Bị che hẳn rồi hiện lại:** **giữ nguyên một Track và một `gid`**. Khi gộp qua frame vật bị che hoàn toàn (0 điểm), CVAT tự nội suy khối ở frame giữa: bật nút **Occluded (`Q` hoặc `/`)** cho frame nội suy đó (không xóa khối và không nhầm với thuộc tính `occlusion = 0/1/2`). Khi vật ra khỏi vùng gán hẳn, bấm nút **Outside (`O`)** tại frame đầu tiên vật không còn trong vùng.
- **Ra khỏi vùng rồi quay lại:** nếu nhận ra chắc chắn là vật cũ thì giữ nguyên `gid`; không chắc thì cấp `gid` mới và ghi vào `QUYET_DINH.md`.
- **Kích thước một Track không đổi** giữa các frame (người đi bộ cho phép lệch dài/rộng theo bước chân tối đa 0,2 m).
- **Không đổi lớp** giữa chừng.
