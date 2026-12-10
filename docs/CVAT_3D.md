# Làm Day 26 trên CVAT 3D (máy của bạn)

Bài này dùng **CVAT 2.81.0 chạy bằng Docker trên laptop của bạn**, giống GĐ1 Day 08. Dữ liệu nằm trong hai tệp ở `cvat/`:
point cloud, ảnh camera kèm theo và các Track có sẵn. Bạn sửa và vẽ Track trong CVAT, rồi nộp bản backup của task.

## 0. Trước buổi học: CVAT chạy được

1. Đã cài từ Day 08: mở Docker Desktop, rồi trong thư mục `cvat`:

   ```bash
   git checkout v2.81.0
   docker compose up -d
   ```

   Chưa cài: làm mục 0 của GĐ1 Day 08 `docs/CVAT_AI.md` (Docker, clone CVAT v2.81.0, `createsuperuser`).
2. Mở http://localhost:8080 bằng Chrome hoặc Edge và đăng nhập.
3. Kiểm tra phiên bản: bấm tên tài khoản (góc phải) → **About**, phải là **2.81.0**. Bản khác có thể không mở được file backup.
4. RAM 8 GB: đóng ứng dụng thừa và giới hạn Docker Desktop khoảng 5 GB. Mac chip Apple: bật *Use Rosetta for x86/amd64 emulation*.

## 1. Mở hai task từ tệp backup

1. **Tasks → nút + → Create from backup**, chọn `cvat/d26_w_backup.zip`, bấm **Submit**.
2. Làm lại với `cvat/d26_task_backup.zip`.
3. Mở từng task → **Job #…**. Phải thấy point cloud, ảnh camera ở góc và các khối cuboid.

| Task | Frame trong CVAT | Clip và frame (dùng trong `review.csv`) | Tốc độ |
|---|---|---|---|
| Day26-W | 0–21 | W 0–21 | 10 frame/s |
| Day26-A-B | 0–11 | A 0–11 | 2 frame/s |
| Day26-A-B | 12–23 | B 0–11 (frame CVAT trừ 12) | 2 frame/s |

## 2. ID gốc là thuộc tính `ref`

CVAT tự đánh số lại object khi tạo task, nên số `#` trong danh sách Objects **không phải** ID gốc. Chọn một khối, xem
thuộc tính **ref** ở bảng Objects bên phải: đó là ID gốc. Trong `review.csv`, cột `track` ghi giá trị `ref`.
Track bạn vẽ mới để `ref` trống.

## 3. Thao tác 3D cần dùng

| Phím | Việc |
|---|---|
| `F` / `D` | frame sau / frame trước |
| `K` | bật / tắt keyframe ở frame đang xem |
| `R` / `E` | keyframe sau / keyframe trước của object đang chọn |
| `Q` | Occluded |
| `O` | Outside |
| `M` / `Alt` + `M` | gộp / tách Track |
| `Shift` + mũi tên | xoay góc nhìn |
| `Ctrl` + `S` | lưu |

- **Vẽ Track mới:** thanh bên trái → **Draw new cuboid** → nhãn `Vehicle` → bấm **Track**, không bấm **Shape**.
  Căn trong **Top** trước (vị trí, dài, rộng, hướng), sau đó **Side**/**Front** (cao, đáy chạm mặt đường).
- **Xóa Track:** chọn khối, bấm menu ba chấm ở bảng Objects → **Remove**.
- **Gộp hai đoạn của cùng một xe:** ghi lại `ref` của cả hai đoạn trước. Bấm `M`, bấm vào khối của đoạn trước ở frame cuối của nó, bấm `F` **hai lần** trở lên, bấm vào khối của đoạn sau, rồi bấm `M` lần nữa. CVAT không cho chọn khối thứ hai ở frame mà khối đã chọn vẫn còn (kể cả frame nó vừa Outside). Track sau khi gộp có `ref` để trống.
- **Track mới:** khối vừa đặt có cỡ 1 × 1 × 1 m và kéo dài đến frame cuối của task. Chỉnh L/W/H và bật `O` ở frame xe ra khỏi vùng. Xóa Track vẽ thừa, vì khối dư làm mất điểm của cả frame.
- **Giữ L/W/H:** chỉnh kích thước ở frame chuẩn (gần, dày điểm). Ở frame thưa, chỉ dời tâm và xoay hướng.
- **Nội suy:** CVAT nội suy tâm, kích thước và hướng giữa hai keyframe. Sau mỗi lần sửa, tua lại mọi frame ở giữa, nhất là khúc rẽ.
- **Hết clip A:** Track ở clip A phải bật **Outside** tại frame 12. Track không được kéo dài từ A sang B.

## 4. Lưu và nộp

1. Bấm **Save** (`Ctrl` + `S`) thường xuyên.
2. Khi xong: **Tasks** → từng task → **Actions → Backup Task**. Tải file ở trang **Requests**.
3. Mở ZIP, chép **chỉ** `annotations.json`, đổi tên thành `tracks_w.json` (task W) hoặc `tracks.json` (task A-B) và đặt vào `submission/`, cùng với `review.csv`. Không đưa ZIP lên repo vì ZIP chứa dữ liệu. Nộp theo [SUBMISSION.md](../SUBMISSION.md).

Bài chấm đọc Track từ hai tệp này và nội suy giữa các keyframe giống CVAT. Track hiện ra trong CVAT thế nào thì được chấm như thế.

## Gỡ rối

- **Create from backup báo lỗi:** kiểm tra CVAT có đúng 2.81.0 không. Tải lại file ZIP nếu file bị hỏng.
- **Point cloud trống hoặc giật:** đóng tab thừa, giảm độ phân giải cửa sổ, chờ frame tải xong rồi mới chuyển frame.
- **Lỡ làm hỏng:** `Ctrl` + `Z` để hoàn tác. Nếu hỏng nặng, tạo lại task từ backup (mất các chỉnh sửa chưa backup), nên backup giữa buổi.
