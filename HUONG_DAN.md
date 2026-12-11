# Thao tác trên CVAT và nộp bài

## 1. Chuẩn bị (phút 0–20)
1. Trưởng nhóm fork repo, để **public**, thêm các thành viên; mọi người clone.
2. Mỗi người: **Tasks → + → Create from backup** → `cvat/d26_nhom_backup.zip`. Đổi tên task thành `P1`.
3. Mở job: thấy point cloud, ảnh camera, 5 lớp, chưa có khối nào. Số frame chạy 0–24.

## 2. Phase 1 — cuboid
1. Chọn công cụ cuboid, chọn lớp, chế độ **Shape** (chưa dùng Track), vẽ trong point cloud.
2. Chỉnh trên ba hình chiếu, đối chiếu ảnh camera, đặt `occlusion`, `truncated`, `uncertain`. Để trống `gid`.
3. Chỉ gán khúc của mình (bảng trong [Phối hợp](PHOI_HOP.md)), kể cả frame gối ở hai đầu.
4. **Lấy tệp:** ở trang Tasks, mở menu của task → **Backup Task**, giải nén, lấy `annotations.json`.
5. Đặt vào `nop_bai/p1/` với tên là số thứ tự của bạn: `1.json`, `2.json`, … Chép thêm một bản y hệt vào `nop_bai/p1/goc/` và **không sửa bản này nữa**
   (điểm cá nhân chấm trên bản gốc). Commit và push.

Trưởng nhóm ghép (cần Python 3.9 trở lên, không cần cài gói):

```bash
python3 tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
```

Nhóm 5–6 người thêm `5.json`, `6.json` theo đúng thứ tự. Lệnh tạo `nhom_p1.zip` (mở bằng Create from backup)
và `nhom_p1.json`.

- Sửa theo kiểm chéo thì ghi đè tệp ở `nop_bai/p1/`, giữ nguyên tệp trong `goc/`.
- Xử lý các dòng trong `khac_biet_p1.csv`: hai người liên quan sửa trong CVAT, xuất lại, ghép lại.
- Chép `nhom_p1.json` thành `nop_bai/p1/nhom.json`.
- **Nộp Phase 1 trước phút 130:** commit `nop_bai/p1/` (gồm `1.json`…, `nhom.json`, thư mục `goc/`) với lời nhắn
  `Phase 1` rồi push lên repo nhóm. Sau đó không sửa thư mục `p1` nữa.

## 3. Phase 2 — tracking
1. Mỗi người `git pull`, chạy lại đúng lệnh ghép Phase 1 ở trên để có `nhom_p1.zip` (tệp `.zip` không nằm trong repo),
   rồi **Create from backup** từ tệp đó, đổi tên `P2`.
2. Trong khúc của mình, với từng vật: bấm `M` (nút **Merge** ở thanh trái sáng lên), bấm vào khối của vật đó ở lần lượt
   từng frame (`F` để sang frame sau), bấm `M` lần nữa để gộp thành một Track.
   - Gộp xong, mục của vật trong bảng **Objects** bên phải đổi từ `CUBOID SHAPE` thành `CUBOID TRACK`. Khung 3D không
     ghi số lên khối, nên kéo cửa sổ đủ rộng để thấy bảng này.
   - Số ở góc mục là ID do CVAT tự đánh, mỗi máy một khác. `gid` mới là ID chung của nhóm.
3. Điền `gid` cho Track theo `SO_ID.csv`. Người 1 cấp trước; người sau nhận gid của vật ở frame gối.
4. Vật khuất hẳn rồi hiện lại: gộp chung một Track. Tách nhầm thì dùng `Alt+M`.
5. Bật **Color by → Instance** và tua cả khúc để tìm chỗ đổi màu bất thường.
6. Lấy `annotations.json` như trên, đặt vào `nop_bai/p2/<số>.json`, chép thêm một bản vào
   `nop_bai/p2/goc/` và không sửa bản đó nữa.

### Các nút dùng khi làm Track

**Thanh công cụ bên trái** (ba nút dưới công cụ cuboid)

| Nút | Phím | Dùng để |
|---|---|---|
| Merge (hai ô chữ nhật so le) | `M` | Gộp khối ở nhiều frame thành một Track. Bấm `M`, chọn khối, bấm `M` để chốt |
| Group (ô có khung bao) | `G` | Nhóm các vật. **Bài này không dùng**, Group không gán cùng ID |
| Split (ô bị chia đôi) | `Alt+M` | Cắt một Track thành hai tại frame đang xem, dùng khi gộp nhầm |

**Thẻ của một Track** trong bảng Objects bên phải

![Mười nút trên thẻ Track, đánh số từ 1 đến 10](docs/img/nut-track.jpg)

| Số | Nút | Phím | Dùng để |
|---|---|---|---|
| 1 | Keyframe đầu | | Nhảy đến frame đầu tiên đã đặt khối của vật |
| 2 | Keyframe trước | `E` | Lùi đến keyframe liền trước |
| 3 | Keyframe sau | `R` | Tiến đến keyframe liền sau |
| 4 | Keyframe cuối | | Nhảy đến frame cuối cùng đã đặt khối |
| 5 | Outside | `O` | Vật đã ra khỏi vùng gán: Track không còn hiện từ frame này |
| 6 | Lock | `L` | Khóa vật để không sửa nhầm |
| 7 | Occluded | `Q` hoặc `/` | Đánh dấu vật bị che ở frame này, Track vẫn giữ |
| 8 | Hidden | `H` | Tạm ẩn trên màn hình cho đỡ rối, không đổi dữ liệu |
| 9 | Keyframe | `K` | Sao đặc nghĩa là frame này có khối do bạn đặt. Sửa khối sẽ tự thành keyframe |
| 10 | Pinned | `P` | Ghim khối để không kéo lệch bằng chuột |

Mở `DETAILS` ở cuối thẻ để điền `gid`.

**Di chuyển và sửa sai**

| Phím | Dùng để |
|---|---|
| `F` / `D` | Sang frame sau / lùi frame trước |
| `Ctrl+Z` (Mac: `Cmd+Z`) | Hoàn tác, kể cả một lần gộp |
| `Ctrl+S` (Mac: `Cmd+S`) | Lưu. Lưu thường xuyên, và lưu trước khi Backup task |

Khi gộp, chọn khối ở **mọi frame** vật xuất hiện trong khúc của bạn, đừng bỏ cách frame.

Ghép có thêm `--track`:

```bash
python3 tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json nop_bai/p2/4.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
```

Mở `nhom_p2.zip` trong CVAT, tua cả 25 frame, chú ý các chỗ nối. Chép `nhom_p2.json` thành `nop_bai/p2/nhom.json`.

## 4. Nộp cuối (phút 225–240)
Repo public của nhóm có: `nop_bai/p1/`, `nop_bai/p2/`, `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`,
`BAO_CAO.md` (chép từ `mau/` ra thư mục gốc rồi điền). Không commit tệp `.zip`. Nộp link repo lên LMS.
