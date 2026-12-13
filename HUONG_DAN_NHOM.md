# Hướng dẫn làm bài cho nhóm (5 người)

Tài liệu nội bộ của nhóm, bám theo `README.md`, `HUONG_DAN.md`, `PHOI_HOP.md`, `SUBMISSION.md`, `RUBRIC.md`, `RULES.md`, `GUIDELINE.md`.
Phần nào là **đề xuất của nhóm** (không có trong đề) sẽ ghi rõ "(đề xuất)".

Nhóm: STT 1 Hùng (0–3) · STT 2 Thịnh (3–7) · STT 3 Việt (7–11) · STT 4 Long (11–16) · STT 5 Hưng (16–24).
Lệnh dưới đây ghi cho Windows (PowerShell) và macOS/Linux. Windows dùng `python`, macOS/Linux dùng `python3`.

---

## PHẦN A. Luật không được vi phạm

1. **Gán tay 100% trên CVAT.** Không dùng nhãn KITTI có sẵn, không dùng auto-annotation hay mô hình dự đoán. Vi phạm = 0 điểm (`RULES.md`).
2. **Commit `Phase 1` phải push trước phút 130.** Sau đó không sửa `nop_bai/p1/` nữa (`RUBRIC.md`).
3. **Không bao giờ sửa file trong `goc/`** sau khi đã chép vào. Điểm cá nhân (C2, C4) chấm trên đó.
4. **Không commit:** file `.zip` sinh ra (trừ `cvat/d26_nhom_backup.zip`), `data/pointcloud/`, `data/related_images/`, `task.json`, `annotations.json`, mật khẩu, token, `.env`.
5. **Từng người tự nộp link repo lên LMS bằng tài khoản của mình.** Không ai nộp thay.
6. Dùng AI chỉ để tra cứu thao tác CVAT, kiểm tra cú pháp Git/Python, rà lỗi trình bày. Mọi quyết định gán nhãn và nội dung báo cáo phải do người làm tự thực hiện và giải thích được.

---

## PHẦN B. Việc phải xong TRƯỚC giờ lab (Hùng chủ trì, mọi người làm)

| Ai | Việc | Kiểm chứng |
|---|---|---|
| Việt, Long, Hưng | Bấm **Accept** lời mời collaborator (email hoặc mục Notifications trên GitHub) | Trang Settings → Collaborators của repo không còn "Pending Invite" |
| Hùng | Đổi tên repo đúng mẫu `K5-<Level>-DAY26-<TenNhom>-SequenceTrackingID` (Settings → General → Repository name). Tên hiện tại không đúng mẫu. Hỏi Coach về `<Level>` (L2, L2A hay L2B) | URL repo đúng mẫu; repo vẫn Public |
| Hùng | Kiểm tra repo là fork trực tiếp từ repo đề gốc | Trang repo có dòng "forked from ..." |
| Cả 5 | Cài sẵn Git, Python 3.9+, Docker Desktop, CVAT 2.81.0 | `python --version` ≥ 3.9; `http://localhost:8080` mở được; About ghi 2.81.0 |
| Cả 5 | Đặt email noreply cho Git (repo public) | `git config user.email` ra dạng `...@users.noreply.github.com` |

Lệnh cấu hình Git (mỗi người chạy một lần, thay thông tin của mình; email noreply xem ở GitHub → Settings → Emails):

```bash
git config --global user.name "Ten Cua Ban"
git config --global user.email "ID+username@users.noreply.github.com"
```

Bật CVAT (trong thư mục cài `cvat` trên máy, theo `HUONG_DAN.md` mục 0):

```bash
git checkout v2.81.0
docker compose up -d
```

Máy RAM 8 GB: đóng bớt ứng dụng, giới hạn Docker Desktop khoảng 5 GB. Mac chip Apple: bật *Use Rosetta for x86/amd64 emulation*.

---

## PHẦN C. Quy trình Git của nhóm (đề xuất)

Đề không quy định tên branch hay quy tắc merge, nên nhóm dùng quy tắc đơn giản sau:

- **Branch chính:** `main`. Chỉ **Hùng** merge vào `main`.
- **Branch làm việc:** mỗi người một branch cho mỗi phase, đặt tên `p1/<số>-<ten>` và `p2/<số>-<ten>`. Ví dụ `p1/2-thinh`, `p2/5-hung`. Việc ghi sổ (`QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md`, báo cáo) dùng branch `docs/<ten>`.
- **Mỗi người chỉ sửa file của mình** nên gần như không xung đột: `nop_bai/p1/<số>.json`, `nop_bai/p1/goc/<số>.json`, `nop_bai/p2/<số>.json`, `nop_bai/p2/goc/<số>.json`, `report/team/<MSSV>_<HoTen>.md`.
- **Commit message:** `<phase>: <số> <việc>`, ví dụ `p1: 2 nop khuc 3-7`, `docs: ghi quyet dinh frame 12`. Riêng commit mốc Phase 1 bắt buộc đúng chữ `Phase 1`.
- **Không dùng `git add .` hay `git add -A`.** Luôn `git add <đường dẫn cụ thể>` rồi `git status --short` để chắc chắn không dính `.zip` hay dữ liệu giải nén.
- Nên đặt PR nhỏ, review chéo theo vòng kiểm chéo (người `k` xem PR của người `k+1`) trước khi Hùng merge. Riêng `main` ở phút gần mốc 130 thì Hùng được phép merge nhanh.

Lệnh dùng hằng ngày:

```bash
git clone <URL HTTPS của fork nhóm>
cd <ten-repo>
git pull                                  # trước khi làm
git checkout -b p1/2-thinh                # tạo branch
git add nop_bai/p1/2.json nop_bai/p1/goc/2.json
git status --short                        # phải chỉ thấy file mình định commit
git commit -m "p1: 2 nop khuc 3-7"
git push -u origin p1/2-thinh             # rồi mở Pull Request trên GitHub
```

---

## PHẦN D. Workflow từ đầu đến cuối (theo đúng mốc phút của `README.md`)

### Bước 1. Phút 0–20: dựng khung

**Hùng:**

1. Chép 3 file mẫu ra thư mục gốc:
   - Windows: `copy mau\QUYET_DINH.md .` rồi `copy mau\SO_ID.csv .` rồi `copy mau\KIEM_CHEO.md .`
   - macOS/Linux: `cp mau/QUYET_DINH.md mau/SO_ID.csv mau/KIEM_CHEO.md .`
2. Đưa `TEAM.md` đã điền vào repo, điền MSSV, họ tên, email.
3. Commit khung và push:
   ```bash
   git add TEAM.md QUYET_DINH.md SO_ID.csv KIEM_CHEO.md
   git commit -m "docs: dung khung nhom"
   git push
   ```
4. Báo nhóm `git pull`.

**Cả 5 người:** clone repo bằng URL HTTPS của fork nhóm, rồi tạo task `P1`:

1. CVAT → **Tasks → + → Create from backup** → chọn `cvat/d26_nhom_backup.zip`.
2. Bấm vào tên task `d26v2-nhom-25` và đổi thành `P1` ngay.
3. Mở job, kiểm tra: thấy point cloud và ảnh camera, có 5 lớp (`Car`, `Van`, `Truck`, `Pedestrian`, `Cyclist`), frame chạy 0–24, chưa có khối nào.
4. Nếu báo lỗi định dạng backup: kiểm tra phiên bản CVAT phải là 2.81.0 (bấm tên tài khoản → About), nếu không thì `git checkout v2.81.0` rồi báo Coach.
5. Đọc `GUIDELINE.md` (5 lớp, ôm sát thân, đáy chạm đường, hướng, thuộc tính).

### Bước 2. Phút 20–40: hiệu chỉnh frame 0 và 12

1. **Cả 5 người gán độc lập** frame 0 và frame 12 trong `P1`. Không xem bài nhau trước khi gán xong.
2. Đặt kết quả cạnh nhau, so: số vật mỗi người gán, lớp, hướng, kích thước.
3. **Thịnh** ghi mỗi chỗ khác nhau một dòng vào `QUYET_DINH.md` (ca khó, cách chốt, frame ví dụ). Khi không ai chắc: xem lại ảnh và point cloud, biểu quyết, Thịnh chốt.
4. Người không phụ trách frame 0 hoặc 12 có thể xóa hai frame hiệu chỉnh cho gọn (không bắt buộc, `ghep.py` tự lọc theo khúc).
5. Hùng commit `QUYET_DINH.md`, push.

### Bước 3. Phút 40–110: Phase 1, vẽ cuboid

Mỗi người **chỉ gán khúc của mình** (kể cả frame gối hai đầu):

| STT | Khúc |
|---|---|
| 1 Hùng | 0–3 |
| 2 Thịnh | 3–7 |
| 3 Việt | 7–11 |
| 4 Long | 11–16 |
| 5 Hưng | 16–24 |

Cách vẽ (mỗi vật có trong ảnh camera, cách xe ≤ 40 m, ≥ 10 điểm LiDAR):

1. Chọn công cụ cuboid, chọn lớp, chế độ **Shape** (chưa dùng Track).
2. Chỉnh trên ba hình chiếu Top, Side, Front rồi đối chiếu ảnh camera.
3. Ôm sát thân (không tính gương, ăng-ten), đáy chạm mặt đường, mũi khối chỉ về đầu xe hoặc phía mặt người.
4. Vật chỉ thấy một phần: vẽ theo kích thước thật của vật, không co theo đám điểm.
5. Đặt `occlusion` (0/1/2), `truncated`, `uncertain`. **Để trống `gid`.**
6. Lưu thường xuyên bằng `Ctrl+S` (Mac: `Cmd+S`).

Kích thước tham khảo (dài × rộng × cao, mét): Car 4 × 1,8 × 1,5 · Van 4,8 × 1,9 × 2 · Truck từ 6 × 2,3 × 2,8 · Pedestrian 0,6 × 0,6 × 1,75 · Cyclist 1,8 × 0,7 × 1,7.

### Bước 4. Phút 105–110: xuất bản gốc Phase 1 (mỗi người)

1. `Ctrl+S` để lưu.
2. Trang **Tasks** → menu của task `P1` → **Backup Task**. Tải file `.zip` ở trang **Requests**.
3. **Giải nén ở thư mục ngoài repo** (ví dụ `D:\tmp\p1_hung`). Lấy file `annotations.json`.
4. Chép vào repo, thay `<số>` bằng STT của bạn (ví dụ Thịnh là 2):
   - Windows: `copy D:\tmp\p1_thinh\annotations.json nop_bai\p1\2.json` rồi `copy D:\tmp\p1_thinh\annotations.json nop_bai\p1\goc\2.json`
   - macOS/Linux: `cp ~/tmp/p1_thinh/annotations.json nop_bai/p1/2.json` rồi `cp ~/tmp/p1_thinh/annotations.json nop_bai/p1/goc/2.json`
5. **Từ giờ không sửa file trong `goc/` nữa.**
6. Commit, push branch của mình, mở PR:
   ```bash
   git checkout -b p1/2-thinh
   git add nop_bai/p1/2.json nop_bai/p1/goc/2.json
   git commit -m "p1: 2 nop khuc 3-7"
   git push -u origin p1/2-thinh
   ```

### Bước 5. Phút 110–130: kiểm chéo, ghép, nộp Phase 1

**5a. Đối chiếu frame gối** (cặp liền kề so từng vật: có/không, lớp, kích thước lệch > 15%, hướng lệch > 15°): Hùng–Thịnh ở frame 3, Thịnh–Việt ở frame 7, Việt–Long ở frame 11, Long–Hưng ở frame 16.

**5b. Kiểm chéo:** Hùng kiểm Thịnh, Thịnh kiểm Việt, Việt kiểm Long, Long kiểm Hưng, Hưng kiểm Hùng. Người kiểm ghi lỗi vào `KIEM_CHEO.md` (frame, vật, vấn đề, trạng thái sửa). **Chủ khúc tự sửa** trong CVAT, xuất lại và ghi đè **`nop_bai/p1/<số>.json`** (tuyệt đối không ghi đè `goc/`).

**5c. Hùng ghép Phase 1** (nhóm 5 người nên truyền đủ 5 file):

Windows:

```powershell
python tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json nop_bai/p1/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
```

macOS/Linux:

```bash
python3 tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json nop_bai/p1/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
```

Lệnh tạo `nhom_p1.zip` (mở bằng **Create from backup**) và `nhom_p1.json`. **Hưng** mở `khac_biet_p1.csv`, đếm số dòng lệch (ghi lại làm số liệu "trước") và giao từng dòng cho hai người liên quan sửa. Sửa xong ghép lại, đếm lại (số liệu "sau").

**5d. Hoàn tất Phase 1 (Hùng):**

1. Chép `nhom_p1.json` thành `nop_bai/p1/nhom.json` (phải đổi đúng tên):
   - Windows: `copy nhom_p1.json nop_bai\p1\nhom.json`
   - macOS/Linux: `cp nhom_p1.json nop_bai/p1/nhom.json`
2. Tự kiểm tra, phải báo `0 lỗi`:
   ```bash
   python tools/kiem_tra.py --phase 1 --so-nguoi 5      # macOS/Linux dùng python3
   ```
3. Commit **đúng lời nhắn `Phase 1`**, gồm `nop_bai/p1/` (`1.json`..`5.json`, `nhom.json`, `goc/`), `TEAM.md`, `QUYET_DINH.md`:
   ```bash
   git add nop_bai/p1 TEAM.md QUYET_DINH.md
   git status --short
   git commit -m "Phase 1"
   git push
   git rev-parse --short=7 HEAD      # lấy 7 ký tự đầu của mã commit để điền form
   ```
4. **Push trước phút 130.** Sau đó không sửa `nop_bai/p1/`.
5. Điền [form nộp Phase 1](https://docs.google.com/forms/d/e/1FAIpQLSfvNA5SqNbL5TdMYUgxN8H1xjijw7CXsfwfcQts3Ve3J_xxMA/viewform): họ tên và MSHV trưởng nhóm, MSHV các thành viên, link repo, 7 ký tự đầu mã commit `Phase 1`, tải lên `nhom.json`. Mỗi nhóm nộp một lần.

### Bước 6. Phút 130–140: nghỉ

### Bước 7. Phút 140–200: Phase 2, tracking

**7a. Chuẩn bị (mỗi người):**

1. `git checkout main` rồi `git pull`.
2. Chạy lại **đúng lệnh ghép Phase 1 ở bước 5c** với đủ 5 file để tạo `nhom_p1.zip` trên máy (file `.zip` không nằm trong repo, không commit).
3. CVAT → **Create from backup** → chọn `nhom_p1.zip`. Đổi tên task mới thành `P2`.

**7b. Gộp Track trong khúc của mình:**

1. Với mỗi vật xuất hiện từ 2 frame trở lên: bấm `M` (Merge), bấm khối của vật đó ở từng frame (`F` sang frame sau, `D` lùi), bấm `M` lần nữa để gộp. Chọn khối ở **mọi frame** vật xuất hiện, đừng bỏ cách frame.
2. Gộp xong, mục trong bảng **Objects** đổi từ `CUBOID SHAPE` thành `CUBOID TRACK`.
3. Vật chỉ có 1 frame trong khúc của bạn: giữ `CUBOID SHAPE`, vẫn điền `gid` để `ghep.py` nối với khúc kề bên.
4. Vật bị che hẳn (0 điểm) rồi hiện lại: giữ **một Track, một `gid`**, bấm **Occluded** (`Q` hoặc `/`) ở frame nội suy.
5. Vật ra khỏi vùng gán: bấm **Outside** (`O`) tại frame đầu tiên vật không còn trong vùng.
6. Gộp nhầm thì dùng `Alt+M` (Split) hoặc `Ctrl+Z`.
7. Không dùng Group (`G`). Group không gán cùng ID.

**7c. Điền `gid` theo `SO_ID.csv`:**

1. Mở `DETAILS` ở cuối thẻ của Track (hoặc `CUBOID SHAPE` 1 frame) và điền `gid`.
2. `gid` là số nguyên dương `1`, `2`, `3`..., không số 0 đầu, không khoảng trắng, không chữ cái. Số do CVAT tự đánh ở góc mục **không phải** `gid`.
3. **Thứ tự cấp:** Hùng (khúc 1) cấp `gid` trước và ghi vào `SO_ID.csv`. Người kế tiếp nhận `gid` của vật có mặt ở frame gối, rồi mới cấp số mới. Thịnh nhận từ Hùng ở frame 3, Việt nhận từ Thịnh ở frame 7, Long nhận từ Việt ở frame 11, Hưng nhận từ Long ở frame 16.
4. Vật ra khỏi vùng rồi quay lại: chắc chắn là vật cũ thì giữ `gid`; không chắc thì cấp `gid` mới và ghi vào `QUYET_DINH.md`.
5. Một Track không đổi lớp và kích thước (người đi bộ được lệch dài/rộng tối đa 0,2 m).
6. Bật **Color by → Instance** và tua cả khúc để tìm chỗ đổi màu bất thường.

**7d. Xuất bản gốc Phase 2 (mỗi người):** làm đúng như bước 4, thay `p1` bằng `p2`: Backup Task của task `P2`, lấy `annotations.json` đặt vào `nop_bai/p2/<số>.json` và chép nguyên vẹn vào `nop_bai/p2/goc/<số>.json`, rồi commit và push branch `p2/<số>-<ten>`.

### Bước 8. Phút 200–225: ghép Phase 2 và kiểm chỗ nối

Sau khi kiểm chéo và sửa Phase 2 (ghi đè `nop_bai/p2/<số>.json`, không đụng `goc/`), **Hùng ghép** (thêm `--track`):

Windows:

```powershell
python tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json nop_bai/p2/4.json nop_bai/p2/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
```

macOS/Linux:

```bash
python3 tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json nop_bai/p2/4.json nop_bai/p2/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
```

1. **Hưng** xử lý từng dòng trong `khac_biet_p2.csv` cùng người liên quan.
2. Mở `nhom_p2.zip` trong CVAT với **Color by → Instance**, tua cả 25 frame và soi kỹ các frame nối (3, 7, 11, 16).
3. **Việt** đối chiếu mọi `gid` thực tế trong `nhom_p2.json` với `SO_ID.csv` (không thiếu, không thừa, khớp lớp và frame đầu/cuối).
4. Chép `nhom_p2.json` thành `nop_bai/p2/nhom.json`:
   - Windows: `copy nhom_p2.json nop_bai\p2\nhom.json`
   - macOS/Linux: `cp nhom_p2.json nop_bai/p2/nhom.json`

### Bước 9. Phút 225–240: hoàn thiện và nộp

1. Mỗi người viết `report/team/<MSSV>_<HoTen>.md` (khúc phụ trách, vai trò, phần việc, bằng chứng).
2. **Hưng** tổng hợp `report/team/group_report.md` (xem phần E, mục Hưng).
3. **Hùng** chạy tự kiểm:
   ```bash
   python tools/kiem_tra.py --phase 2 --so-nguoi 5      # macOS/Linux dùng python3
   ```
4. Kiểm tra không có file lạ:
   ```bash
   git status --short
   ```
5. Commit và push lên `main`.
6. Mở URL repo trong **cửa sổ ẩn danh**: xác nhận repo Public và đủ file.
7. **Từng người** tự dán URL fork công khai lên LMS bằng tài khoản của mình trước deadline (ca sáng: trước 23h59 cùng ngày; ca chiều/tối: trước 11h59 ngày hôm sau; theo `SUBMISSION.md`, nếu Coach công bố hạn khác thì theo hạn đó).

---

## PHẦN E. Hướng dẫn riêng từng người

### 1. Hùng — Trưởng nhóm (khúc 0–3)

Việc cố định:

- Giữ repo, tên repo đúng mẫu, quyền collaborator, `TEAM.md`.
- Chép `mau/` ra gốc ở phút 0–20.
- Ghép Phase 1 và Phase 2 bằng `tools/ghep.py`, chép thành `nhom.json`.
- Commit `Phase 1` trước phút 130, điền form Phase 1.
- Chạy `tools/kiem_tra.py` hai phase, kiểm `git status --short`, push cuối.
- Merge các PR vào `main`.
- Cấp `gid` đầu tiên (Phase 2) cho khúc 0–3. Khúc này nằm đầu đoạn nên đông vật nhất, cần gán sớm vì Thịnh phải chờ `gid` ở frame 3.

Kiểm chứng "Xong": `kiem_tra.py` ra `0 lỗi` ở cả hai phase; `git log` có commit đúng chữ `Phase 1` trước phút 130; `git status --short` sạch; mọi thành viên đã dán link LMS.

### 2. Thịnh — Giữ guideline (khúc 3–7)

- Giữ `QUYET_DINH.md`: mỗi dòng gồm ca khó, cách chốt, frame ví dụ.
- Điều hành buổi so frame 0 và 12 (phút 20–40): đếm số vật mỗi người gán, so lớp, hướng, kích thước, ghi từng chỗ khác nhau.
- Khi bất đồng mà `GUIDELINE.md` chưa nói: xem lại ảnh và point cloud, biểu quyết, Thịnh chốt và ghi.
- Ca thường gặp cần chốt sớm: vật chỉ thấy một phần (vẽ theo kích thước thật), Van hay Car, người dắt xe (Pedestrian) hay ngồi trên xe (Cyclist), vật quanh ngưỡng 40 m hoặc 10 điểm LiDAR.
- Phase 2: ghi vào `QUYET_DINH.md` mọi trường hợp vật ra khỏi vùng rồi quay lại mà không chắc là vật cũ (đề yêu cầu cấp `gid` mới và ghi).

Kiểm chứng "Xong": `QUYET_DINH.md` có dòng cho **mọi** chỗ bất đồng ở frame 0 và 12; không còn dòng "chưa chốt".

### 3. Việt — Giữ sổ ID (khúc 7–11)

- Giữ `SO_ID.csv`, theo đúng mẫu cột:
  ```csv
  gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap
  1,Car,sedan trang ben trai gan xe ghi hinh,0,24,1
  ```
- Mọi `gid` mới đều phải có một dòng. Mô tả bằng màu/vị trí đủ để người khác nhận ra vật.
- Kiểm `gid` liên tiếp từ 1, không trùng, không số 0 đầu.
- Phase 2: tới frame gối thì xem `SO_ID.csv` lấy `gid` của vật cũ, không tự cấp số mới cho vật đã có.
- Trước khi nộp: đối chiếu `gid` trong `nop_bai/p2/nhom.json` với `SO_ID.csv` (lớp và frame đầu/cuối khớp).

Kiểm chứng "Xong": mọi `gid` trong `nhom.json` đều có dòng trong `SO_ID.csv` và ngược lại.

### 4. Long — QC (khúc 11–16)

- Giữ `KIEM_CHEO.md` (theo mẫu trong `mau/`): mỗi lỗi ghi frame, vật, vấn đề, trạng thái sửa.
- Long kiểm khúc của Hưng (16–24). Bảng soi mỗi vật (theo `GUIDELINE.md`): có thừa/thiếu khối không, đúng lớp, ôm sát thân, đáy chạm mặt đường, hướng đúng, `occlusion`/`truncated`/`uncertain` hợp lý.
- Theo dõi để lỗi nào cũng chuyển từ "chưa sửa" sang "đã sửa".
- Phase 2: soi chỗ đổi màu bất thường khi bật Color by → Instance, vật vỡ Track, vật bị tráo ID, kích thước Track không ổn định, thiếu `Occluded`/`Outside`.

Kiểm chứng "Xong": `KIEM_CHEO.md` có lỗi cụ thể (không chỉ ghi "ổn") và mọi dòng có trạng thái sửa.

### 5. Hưng — Kiểm hướng/kích thước + viết báo cáo (khúc 16–24)

Kiểm hướng và kích thước:

- Rà lệch **kích thước > 15%** và **hướng > 15°** ở các frame gối (3, 7, 11, 16) và trong `khac_biet_p1.csv`, `khac_biet_p2.csv`.
- Dùng bảng kích thước tham khảo trong `GUIDELINE.md` để phát hiện khối sai rõ ràng.

Viết `report/team/group_report.md`: theo `RUBRIC.md` (C5) báo cáo phải có số liệu bất đồng **trước và sau** kiểm chéo. Gợi ý nội dung (đề xuất):

1. Cách nhóm chia việc (bảng khúc và vai).
2. Bất đồng ở bước hiệu chỉnh frame 0 và 12 (đếm dòng trong `QUYET_DINH.md`) và các quyết định chính.
3. Số dòng lệch trong `khac_biet_p1.csv` trước và sau khi sửa. Đếm bằng:
   - Windows: `(Get-Content khac_biet_p1.csv).Count`
   - macOS/Linux: `wc -l khac_biet_p1.csv`
4. Tương tự cho `khac_biet_p2.csv`.
5. Lỗi kiểm chéo đã tìm và đã sửa (từ `KIEM_CHEO.md`).
6. Khó khăn gặp phải (che khuất, chỗ nối khúc, đổi ID) và cách xử lý.

Nhớ lưu số liệu "trước" ngay khi `ghep.py` chạy lần đầu, vì sau khi sửa file sẽ thay đổi.

Kiểm chứng "Xong": có `group_report.md` với số liệu trước/sau của cả hai phase; đủ báo cáo cá nhân của 5 người trong `report/team/`.

---

## PHẦN F. Checklist trước khi nộp (từ `SUBMISSION.md`)

- [ ] Repo Public, tên đúng mẫu `K5-<Level>-DAY26-<TenNhom>-SequenceTrackingID`.
- [ ] `TEAM.md` đủ 5 dòng, STT khớp `1.json`..`5.json`, có MSSV.
- [ ] Commit `Phase 1` push trước phút 130; `nop_bai/p1/` không bị sửa sau mốc.
- [ ] `nop_bai/p1/goc/` và `nop_bai/p2/goc/` đủ 5 file, giữ nguyên bản gốc.
- [ ] `nop_bai/p1/nhom.json` và `nop_bai/p2/nhom.json` có mặt (tên đúng `nhom.json`).
- [ ] `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md` ở thư mục gốc và đã điền.
- [ ] `report/team/group_report.md` và 5 file `report/team/<MSSV>_<HoTen>.md`.
- [ ] `python tools/kiem_tra.py --phase 2 --so-nguoi 5` báo `0 lỗi`.
- [ ] `git status --short` không có `.zip` lạ, `data/pointcloud/`, `data/related_images/`, `task.json`, `annotations.json`, `.env`.
- [ ] Giữ nguyên `cvat/d26_nhom_backup.zip` và `data/NOTICE.md`.
- [ ] Mở repo trong cửa sổ ẩn danh, thấy đủ file.
- [ ] **Cả 5 người** đã nộp link LMS trước deadline.

---

## PHẦN G. Rủi ro và cách xử lý

| Rủi ro | Cách xử lý |
|---|---|
| Có người chưa nhận lời mời collaborator | Gửi lại lời mời; phương án dự phòng: fork rồi gửi file json cho Hùng commit hộ (khi đó người đó vẫn phải tự nộp link LMS) |
| CVAT không chạy hoặc không mở được backup | Kiểm tra bản 2.81.0; chụp màn hình lỗi, báo Coach. Dừng mọi thao tác ghi đè dữ liệu (`RULES.md`) |
| Lỡ sửa file trong `goc/` | Chép lại bản backup trước đó nếu còn; nếu không, báo ngay trưởng nhóm, **không** tự giấu vì sẽ mất điểm cá nhân |
| Lỡ commit file `.zip` hoặc `annotations.json` ở gốc | `git rm --cached <file>` rồi commit; kiểm lại `git status --short` |
| Chưa kịp mốc phút 130 | Ưu tiên push bản đang có đủ `nop_bai/p1/`, `nhom.json`, `goc/`, `TEAM.md`, `QUYET_DINH.md`. Không sửa sau mốc |
| Vỡ Track ở chỗ nối khúc (frame 3, 7, 11, 16) | Người sau nhận `gid` từ `SO_ID.csv`; soi bằng Color by → Instance; xử lý từng dòng `khac_biet_p2.csv` |
| Sai lệnh vì quên đổi số người | Luôn dùng `--so-nguoi 5` và truyền đủ 5 file cho `ghep.py` |
