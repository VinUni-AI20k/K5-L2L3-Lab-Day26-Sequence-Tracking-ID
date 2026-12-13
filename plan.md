# Checklist của Quang — làm theo thứ tự

**Quang = STT 1, làm frame 0–3, tệp cá nhân `1.json`, phụ trách ghép và tự kiểm cả nhóm.** Lệnh dùng Bash/Linux, Python 3.9+, chạy ở gốc repo; chỉ lệnh Docker chạy trong thư mục cài CVAT. Xong việc nào tick việc đó.

**Nhánh làm việc hiện tại: `2A2-26`.** Lần đầu đẩy nhánh này lên GitHub dùng `git push -u origin 2A2-26`; những lần sau dùng `git push`.

## Hồ sơ Quang sau sửa Cyclist — chuẩn bị nộp

- [x] P2 Quang có 17 Track, gid 1–17 duy nhất, đúng lớp theo sổ, đủ 68 box hiện ở frame 0–3.
- [x] Đã sửa Cyclist gid 6 thành **2,351 × 0,573 × 1,926 m** trên task 15/job 15 và xuất `Quang_P2_sua_khoi_20261212_231032_751283.zip`. Chỉ kích thước/tâm z Track này thay đổi, đáy giữ nguyên.
- [x] Kiểm lại bản xuất khớp `nop_bai/p2/1.json`; giữ nguyên `p2/goc/1.json` và toàn bộ P1 đã khóa tại tag `phase-1`.
- [x] Đồng bộ main `afa5847`: đã có P2 Khôi, Giang, Thường và tệp Shape Manh. Frame 3 Quang–Khôi khớp 17/17 gid/lớp, cảnh báo kích thước giảm **11 → 10**; gid 6 còn lệch khoảng 0,078% do làm tròn. Frame 7 Khôi–Giang mới khớp 17 gid/lớp, còn một cảnh báo kích thước gid 15.
- [x] Viết báo cáo cá nhân Quang: kết quả, sửa QC, bằng chứng và tự đánh giá; cập nhật báo cáo nhóm, TEAM và phiếu việc theo dữ liệu thật.
- [x] Công cụ sửa có 9 kiểm thử đạt; lưu bảng đối chiếu và hình PCD. Chi tiết: [hướng dẫn](report/qc/HUONG_DAN_SUA_KHOI_P2.md).
- [x] Tạo commit `8e9abaa` cho P2 Quang sau sửa và báo cáo; gộp thêm bản Giang mới để gửi cùng hồ sơ nhóm.
- [ ] Nộp link repo lên đúng bài Day 26 trên LMS và xác nhận trạng thái thành công. Chưa có link LMS/phiên đăng nhập để thực hiện trong phiên này.

## Phần nhóm còn thiếu — không đánh dấu xong khi chỉ có bài Quang

| Người | P2 làm việc/gốc | Việc tiếp theo |
|---|---|---|
| Quang (1) | Đủ, 17 Track | Cùng Khôi chốt 10 cặp kích thước còn lệch; nhận xác nhận QC hình học |
| Khôi (2) | Đủ, 17 Track; còn 222 Shape ngoài khúc | Rà 3–7, trạng thái gid 3/12, chốt biên 3 và 7 |
| Giang (3) | Đủ, 16 Track + 2 Shape một-frame | Đã sửa kích thước trong giới hạn guideline, thêm Car gid 3/frame 7 Occluded; chốt gid 15 với Khôi |
| Manh (4) | `4.json` chỉ có 66 Shape chưa gid; thiếu gốc P2 | Hoàn tất tracking/điền gid trên CVAT, xuất P2 thật và giữ gốc trước QC |
| Thường (5) | Đủ, 17 Track | Chốt QC danh tính/ID bổ sung, kích thước và review Quang |

- [ ] Nhận đủ P2 thật và bản gốc còn thiếu. **Không chép tệp Shape Manh làm bản tracking hoặc tạo hộ bản gốc đã mất.**
- [ ] Cùng Khôi chốt gid **4,7,8,9,10,11,13,14,15,17** tại frame 3, nhất là đáy Car gid 4. Đọc [bảng đối chiếu hiện tại](report/qc/khoi_preview/RA_SOAT_P2_KHOI.md), xem camera/point cloud rồi chủ khúc sửa trên CVAT.
- [ ] Ghép đủ 5 bài bằng lệnh bước 9 dưới đây, lưu `nop_bai/p2/nhom.json`, rà CSV và đủ frame 0–24 trên CVAT.
- [ ] Chạy `python3 tools/kiem_tra.py --phase 2 --so-nguoi 5` đạt 0 lỗi; lần kiểm hiện tại còn **2 lỗi**: `goc/4.json`, `nhom.json`.
- [ ] Chủ báo cáo còn lại xác nhận phần của mình; từng người nộp link LMS bằng tài khoản cá nhân.

Hướng dẫn ID đã dùng: [bảng 17 Track](report/qc/bang_gid_quang_p2.md), [công cụ ID](report/qc/SUA_GID_TREN_CVAT.md). ID hiện đủ; không chạy lại công cụ điền ID cũ sau khi hình học đã thay đổi. ZIP sinh thêm chỉ lưu cục bộ, không commit.

**Các bước P1/P2 bên dưới lưu cách làm trước đây; lấy trạng thái và việc còn lại theo hai mục trên. P1 đã khóa, không chạy lại các lệnh ghi P1.**

## Bắt đầu P2 riêng của Quang khi backup ghép chưa hiển thị box

Quang báo `nhom_p1.zip` và `P2_T12_303_BOX.zip` mở trên CVAT không có box. Việc đếm 303 Shape trong JSON chỉ xác nhận nội dung tệp, chưa kiểm chứng khôi phục trên giao diện; chưa xác định nguyên nhân. Dùng backup cá nhân Quang đã xuất để tiếp tục phần 0–3:

1. **Tasks → + → Create from backup** → chọn **`Quang_P1.zip`** → đặt tên task mới **`P2_Quang`**.
2. Mở job → frame 0–3: dùng lại 68 Shape đã gán, không vẽ lại. Mỗi vật được nối thành một Track riêng và nhận `gid`; vật một-frame giữ Shape có `gid`.
3. `Quang_P1.zip` là bản cá nhân trước sửa QC; áp dụng các sửa đổi đã được nhóm xác nhận trên task P2, thống nhất lớp/ID tại frame 3 với Khôi.
4. Xuất bản P2 thành `nop_bai/p2/1.json` và bản gốc P2 riêng. Giữ nguyên toàn bộ `nop_bai/p1/` đã khóa.

Cách này phục vụ phần cá nhân 0–3; bản ghép toàn nhóm vẫn nằm trong snapshot P1 và sẽ dùng để đối chiếu khi ghép P2 của đủ 5 người.

## Phase 1 đã khóa theo yêu cầu Quang

- [x] Chốt snapshot **303 Shape**, đủ 25 frame, 11 JSON bằng commit `Phase 1` và tag **`phase-1`** trên nhánh `2A2-26`.
- [x] Ghi [mốc khóa và hướng dẫn P2](PHASE1_LOCK.md), [manifest SHA-256](report/qc/phase1_lock.json); kiểm cấu trúc P1 đạt 0 lỗi.
- **24 chênh lệch QC vẫn được ghi nhận**, chưa đánh dấu xử lý xong. Chưa xác nhận được mốc trước phút 130.
- **Không chạy lại các lệnh ghi `nop_bai/p1/` ở các bước lịch sử bên dưới.** Mọi chỉnh sửa tiếp theo dùng task P2 và `nop_bai/p2/`.
- **Làm ngay:** CVAT → Tasks → + → Create from backup → chọn `nhom_p1.zip` ở gốc repo → đổi tên **P2** → Quang nối Track/gán `gid` cho **frame 0–3**. Các Shape đã có sẵn.

## Tiến độ hiện tại

- [x] Đã nhận đủ **10 JSON P1 của cả 5 người**, gồm bản làm việc và bản gốc; Giang/Thường đã cập nhật, không còn thiếu bài P1.
- [x] Đã áp dụng đúng review STT5: frame 3, x≈38.4/y≈3.7 m đổi **Truck → Car** trong `p1/1.json`; các trường hình học và `goc/1.json` giữ nguyên.
- [x] Đã ghép đúng thứ tự 1–5 thành **303 Shape, đủ frame 0–24**, lưu `nop_bai/p1/nhom.json` và `nhom_p1.zip` để QC.
- [x] Đã lưu [CSV lần đầu](report/qc/khac_biet_p1_lan_dau.csv) **25 dòng** và [CSV hiện tại](report/qc/khac_biet_p1_hien_tai.csv) **24 dòng**; [biên bản](KIEM_CHEO.md) đã có review Quang/Khôi, Thường/Quang, Giang/Manh.
- [x] Tự kiểm **P1 đạt 0 lỗi**. Cảnh báo còn lại là ZIP `Quang_P1.zip` được Git bỏ qua; không đưa ZIP này vào commit.
- [x] Đã cập nhật báo cáo tiến độ nhóm/Quang, chuẩn bị báo cáo Khôi/Manh từ dữ liệu có thật; đủ 5 tệp báo cáo cá nhân, các thành viên còn cần xác nhận nội dung cuối.
- [x] Đã kiểm phiên bản CVAT qua API: **2.83.0**. API task trả 401 khi chưa đăng nhập; chưa tự mở/đổi task bằng API. Hướng dẫn lab dùng 2.81.0; hiện backup đã gán/xuất được, chưa thay phiên bản khi đang làm bài.

## Những việc thực sự còn phải làm

- [ ] **Theo dõi QC của snapshot đã khóa khi làm P2:** Quang còn các nhận xét hình học của Thường ở frame 0/3; các chủ khúc xử lý trên P2, không ghi lại vào P1. CSV hiện còn **frame 3: 8, frame 7: 5, frame 11: 3, frame 16: 8**. 24 dòng gồm 19 lệch kích thước, 4 chỉ một bên gán, 1 lệch hướng; xem tọa độ trong CSV/biên bản.
- [x] **Đã tạo và hoàn tất xuất P2 riêng của Quang:** dùng backup cá nhân sau khi bản ghép chưa hiển thị trên CVAT; task `p2`, task/job 15, đã lưu bản làm việc/gốc và push.
- [ ] **Bổ sung xác nhận còn thiếu về hiệu chỉnh 0/12 và Van:** ghi đúng việc nhóm thực sự đã làm/chốt; không sửa dữ liệu P1 đã khóa hoặc ghi rằng đã đồng thuận khi chưa có bằng chứng.
- [x] **Đã khóa snapshot P1 hiện tại theo yêu cầu Quang.** Bản ghép 303 Shape được giữ nguyên; 24 chênh lệch và các nhận xét trực quan còn mở được lưu cùng mốc khóa, chưa coi là đã xử lý xong.
- [ ] **Thực hiện toàn bộ P2:** tạo P2 từ P1 đã chốt, Quang cấp/bàn giao `gid`, Merge từng vật, xử lý Occluded/Outside, xuất bản làm việc/gốc, ghép `--track` và tự kiểm. Hiện Quang/Khôi/Giang đã có P2; Manh mới có Shape chưa gid và thiếu gốc P2, Thường đã có P2 nhưng còn QC, nên chưa ghép nhóm.
- [ ] **Hoàn tất hồ sơ và LMS:** từng người xác nhận báo cáo/đóng góp/tự đánh giá sau P2; hoàn thiện báo cáo nhóm, push bản cuối và mỗi người tự nộp LMS.

**Làm ngay:** kiểm chéo P2 với Khôi/Thường, thu đủ tệp để thực hiện bước 9–10; Quang không cần tạo task/nhập lại ID. Bước 1–6 bên dưới là lịch sử P1; không chạy lệnh ghi đè P1 sau mốc khóa.

| Người | Frame | Tệp ở mỗi phase | Quang cần làm gì với người này? |
|---|---|---|---|
| Quang | 0–3 | `1.json` | Tự gán và tự sửa |
| Khôi | 3–7 | `2.json` | **Kiểm chéo cả đoạn 3–7 ở P1 và P2; cùng so frame 3** |
| Giang | 7–11 | `3.json` | Nhận tệp để ghép; phối hợp cập nhật `SO_ID.csv` |
| Manh | 11–16 | `4.json` | Nhận tệp để ghép; gửi lỗi QC và số liệu cho báo cáo nhóm |
| Thường | 16–24 | `5.json` | Nhận tệp để ghép; **Thường kiểm lại frame 0–3 của Quang** |

**Đưa bài vào CVAT:** tạo ZIP bằng lệnh bên dưới → mở `http://localhost:8080` → **Tasks → + → Create from backup → chọn ZIP → chờ tạo task → mở task → mở job**. Dùng cách này cho mọi ZIP trong plan. `git push` dùng để đưa tệp lên GitHub.

## 1. Chuẩn bị — phút 0–20

- [x] **Kiểm repo nhóm:** trên GitHub xác nhận đúng fork `K5-L2-DAY26-T12-SequenceTrackingID`, public, đủ 5 collaborator; `TEAM.md` đúng người/frame như bảng trên.
- [x] **Tạo sổ và thư mục tạm trên máy.** Chạy một lần; `cp -n` giữ tệp cũ nếu đã có:

  ```bash
  mkdir -p /tmp/day26
  cp -n mau/QUYET_DINH.md QUYET_DINH.md
  cp -n mau/SO_ID.csv SO_ID.csv
  cp -n mau/KIEM_CHEO.md KIEM_CHEO.md
  ```

  `mkdir` tạo thư mục chứa ZIP tạm; ba lệnh `cp` chép mẫu sổ ra gốc repo để điền dần. Khôi ghi quyết định sau khi nhóm đối chiếu, Giang ghi ID khi tracking, Manh ghi lỗi sau kiểm chéo. **Bước này chưa cần commit/push.** Lần push bài cá nhân ở bước 3 là sau khi đã gán và xuất được JSON; bộ sổ được commit cùng mốc P1 ở bước 6.

- [x] **CVAT đã mở được:** Quang đã gán và xuất backup P1. Khi cần bật lại: trong thư mục cài CVAT chạy `docker compose up -d`, mở `http://localhost:8080`.
- [x] **Đã đọc phiên bản thực tế:** `/api/server/about` trả **2.83.0**. Lab hướng dẫn 2.81.0; task hiện đã gán/xuất được. Chưa tự đổi phiên bản hoặc khởi động lại dịch vụ đang có bài.
- [x] **Đã tạo task gán P1:** backup Quang có frame 0–24, 5 lớp và Shape ở 0–3. Tên task trong backup vẫn là `d26v2-nhom-25`; nếu trên CVAT chưa đổi tên, bấm tên task → đổi thành **P1**.
- [ ] **Xác nhận môi trường cả nhóm:** cả 5 người thấy được point cloud/ảnh camera và đủ 25 frame; chưa có xác nhận đầy đủ trong repo.

## 2. Gán P1 của Quang — phút 20–110

- [ ] **Gán thử frame 0 và 12:** tự gán trước, sau đó cùng cả 5 người so số vật, lớp, kích thước, hướng. Chỗ khác nhau xem lại ảnh/point cloud; nhờ Khôi ghi cách đã thống nhất vào `QUYET_DINH.md`. Frame 12 chỉ dùng hiệu chỉnh, có thể xóa khỏi task Quang sau khi chốt.

**Cách gán mỗi vật:** chọn **Cuboid → lớp → Shape**, vẽ/chỉnh trên **Top, Side, Front**, đối chiếu camera. Chỉ gán vật thấy trong camera, cách xe ghi hình **≤ 40 m**, có **≥ 10 điểm LiDAR**. Khối ôm thân, đáy chạm đường, mũi hướng đầu xe/mặt người; phần bị che vẫn vẽ theo kích thước thật.

**Thuộc tính:** `occlusion=0` thấy gần đủ / `1` che dưới nửa / `2` che quá nửa; `truncated=có` nếu cắt mép ảnh; `uncertain=có` nếu chưa chắc lớp/kích thước. **P1 để trống `gid`, chưa dùng Track.** Người dắt xe đạp = Pedestrian; người ngồi trên xe đạp = Cyclist, một khối cả người và xe. Chi tiết lớp xem [GUIDELINE.md](GUIDELINE.md).

- [x] **Frame 0:** đã gán và xuất **17 Shape** trong `nop_bai/p1/1.json`; chất lượng sau kiểm chéo theo dõi ở `KIEM_CHEO.md`.
- [x] **Frame 1:** đã gán và xuất **17 Shape** trong `nop_bai/p1/1.json`; chất lượng sau kiểm chéo theo dõi ở `KIEM_CHEO.md`.
- [x] **Frame 2:** đã gán và xuất **17 Shape** trong `nop_bai/p1/1.json`; chất lượng sau kiểm chéo theo dõi ở `KIEM_CHEO.md`.
- [x] **Frame 3:** đã gán và xuất **17 Shape** trong `nop_bai/p1/1.json`; chất lượng sau kiểm chéo theo dõi ở `KIEM_CHEO.md`.

## 3. Xuất P1 của Quang, giữ bản gốc

- [x] **Tải bài từ CVAT — đã xong, giữ nguyên bản gốc:** lưu job → về **Tasks → menu task P1 → Backup Task → Requests → tải ZIP**. Dùng trình quản lý tệp chuyển/đổi tên ZIP thành `/tmp/day26/Quang_P1.zip`, rồi chạy:

  ```bash
  python3 -m zipfile -e /tmp/day26/Quang_P1.zip /tmp/day26/quang-p1
  cp /tmp/day26/quang-p1/annotations.json nop_bai/p1/1.json
  cp -n nop_bai/p1/1.json nop_bai/p1/goc/1.json
  cmp nop_bai/p1/1.json nop_bai/p1/goc/1.json
  git add nop_bai/p1/1.json nop_bai/p1/goc/1.json
  git commit -m "Quang P1 ban goc"
  git push
  ```

  Lần xuất đầu, `cmp` không báo khác biệt là đúng. **Từ đây không chép đè `goc/1.json`.** Khi sửa theo QC, chỉ cập nhật `p1/1.json`. Các thành viên cũng phải giữ bản gốc trước khi nhận sửa.

## 4. Kiểm P1 của ai, mở bài họ trên CVAT thế nào? — phút 110–130

- [x] **Lấy bài Khôi:** đã nhận từ `origin/main`: `nop_bai/p1/2.json` và `nop_bai/p1/goc/2.json`, **80 Shape trong frame 3–7**. Đã nhận tương tự bài Manh `4.json`/`goc/4.json`, **66 Shape trong frame 11–16**.

**Tạo lệnh đóng một JSON thành ZIP mở được trên CVAT:** dán nguyên khối này vào terminal **một lần**. Mở terminal mới thì dán lại. Hàm chỉ bọc JSON vào backup dữ liệu, không thay nội dung nhãn.

```bash
cvat_zip() {
  python3 - "$1" "$2" <<'PY'
import sys, zipfile
from pathlib import Path
annotation = Path(sys.argv[1]).read_bytes()
with zipfile.ZipFile('cvat/d26_nhom_backup.zip') as src:
    with zipfile.ZipFile(sys.argv[2], 'w', zipfile.ZIP_DEFLATED) as dst:
        for name in src.namelist():
            dst.writestr(name, annotation if name == 'annotations.json' else src.read(name))
print('Da tao:', sys.argv[2])
PY
}
```

- [ ] **Rà lại tệp hiện tại của Khôi:** đã chuẩn bị sẵn `/tmp/day26/Khoi_P1_tu_main_bba0bed.zip`. Nếu muốn tạo lại ZIP từ JSON mới nhất, chạy:

  ```bash
  cvat_zip nop_bai/p1/2.json /tmp/day26/Khoi_P1.zip
  ```

  Đưa **`/tmp/day26/Khoi_P1_tu_main_bba0bed.zip`** đã tạo sẵn (hoặc `Khoi_P1.zip` vừa tạo lại) vào CVAT bằng **Create from backup**, đổi tên task thành **QC_Khoi_P1**, mở job. Kiểm từng frame **3, 4, 5, 6, 7**: thiếu/thừa vật, sai lớp, đáy nổi/chìm, khối quá to/nhỏ, sai hướng, thuộc tính. Kích thước lệch quá **15%** hoặc hướng quá **15°** cần xem lại.

- [ ] **Chốt 8 cảnh báo còn lại ở frame 3 với Khôi:** mở task **P1 của Quang** và **QC_Khoi_P1** ở hai tab, cùng đến frame 3, đối chiếu từng vật. Ghi lỗi vào `KIEM_CHEO.md` theo cột **Phase=1, người kiểm→chủ khúc=1→2, frame, vật, vấn đề, đã sửa**; gửi Manh cập nhật QC và Khôi tự sửa task của Khôi.
- [x] **Đã nhận review từ Thường:** các nhận xét ở frame 0/3 đã có trong `KIEM_CHEO.md`; sửa lớp Truck → Car đã áp dụng. Các chỉnh sửa hình học còn mở phải thực hiện trên task **P1_Quang_QC**, lưu, backup/tải lại; chạy lại hai lệnh giải nén và chép vào `p1/1.json` ở bước 3, **bỏ lệnh chép vào `goc/`**. Commit/push bản sửa, nhờ Thường xác nhận; báo Manh đóng lỗi. Khôi làm tương tự với bài Khôi.

## 5. Ghép P1 cả nhóm và xem trên CVAT

- [x] **Đã thu đủ bài và ghép lần đầu:** cả 5 người đã có bản làm việc/gốc. Khi nhận thêm bản sửa từ `main`, trên nhánh `2A2-26` chạy lại các lệnh dưới rồi kiểm đủ:

  ```bash
  git fetch origin
  git merge --no-edit origin/main
  ls nop_bai/p1/{1,2,3,4,5}.json nop_bai/p1/goc/{1,2,3,4,5}.json
  ```

  Đủ **10 tệp** rồi ghép đúng thứ tự **Quang, Khôi, Giang, Manh, Thường**:

  ```bash
  python3 tools/ghep.py nop_bai/p1/1.json nop_bai/p1/2.json nop_bai/p1/3.json nop_bai/p1/4.json nop_bai/p1/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p1.zip --bao-cao khac_biet_p1.csv
  cp -n khac_biet_p1.csv /tmp/day26/khac_biet_p1_dau.csv
  ```

- [ ] **Xử lý `khac_biet_p1.csv`:** mở bằng Excel/LibreOffice. Cột `nguoi=1-2` → Quang/Khôi sửa tại frame 3; `2-3` → Khôi/Giang tại 7; `3-4` → Giang/Manh tại 11; `4-5` → Manh/Thường tại 16. Đọc từng dòng, nhờ chủ khúc sửa CVAT → xuất/push JSON bản làm việc → Quang fetch/merge `origin/main` → chạy lại lệnh ghép đến khi đã xử lý hết. Giữ nguyên mọi tệp `goc/`.
- [ ] **Xem bản ghép:** đưa **`nhom_p1.zip` ở gốc repo** vào CVAT, đặt tên **QC_Nhom_P1**. Tua **0–24**, đặc biệt frame **3, 7, 11, 16**; so đủ vật, đúng lớp, khối/hướng hợp lý. Khi ghép, frame gối lấy người đứng trước: frame 3 lấy Quang, 7 lấy Khôi, 11 lấy Giang, 16 lấy Manh.

## 6. Chốt và push P1 trước phút 130

- [x] **Đã lưu bản nhóm để QC và tự kiểm P1 đạt 0 lỗi:** sau mỗi lần nhận bản sửa, cập nhật lại:

  ```bash
  cp nhom_p1.json nop_bai/p1/nhom.json
  python3 tools/kiem_tra.py --phase 1 --so-nguoi 5
  ```

  Sửa hết `[FAIL]`, đọc từng `[WARN]`, chạy lại đến **`ĐẠT Phase 1: 0 lỗi`**. Gửi Manh số dòng dữ liệu CSV **lần đầu** ở `/tmp/day26/khac_biet_p1_dau.csv` và **lần cuối** ở `khac_biet_p1.csv` để ghi báo cáo; không tính dòng tiêu đề.

- [x] **Đã push mốc khóa P1 theo yêu cầu Quang:** commit `Phase 1`, tag `phase-1`. Khối lệnh dưới là thao tác lịch sử; không tạo lại mốc này:

  ```bash
  git add nop_bai/p1 TEAM.md QUYET_DINH.md SO_ID.csv KIEM_CHEO.md
  git diff --cached --name-only
  git commit -m "Phase 1"
  git push
  git log -1 --oneline
  ```

  Kiểm commit đã có trên GitHub, ghi lại hash. **Sau mốc này không sửa toàn bộ `nop_bai/p1/`.** ZIP ghép ở gốc repo không đưa lên GitHub.

## 7. Tạo P2, cấp ID và tracking của Quang — phút 140–200

- [ ] **Tạo task P2:** cả nhóm đồng bộ bản P1 đã chốt từ `main` (trên nhánh cá nhân dùng `git fetch origin`, `git merge --no-edit origin/main`). Trên máy nào chưa có ZIP, lấy đúng mốc tag `phase-1` rồi chạy **lệnh ghép P1 ở bước 5** để tạo `nhom_p1.zip`; chỉ đọc P1, không chép/sửa lại `nop_bai/p1/`. Đưa **`nhom_p1.zip`** vào CVAT, đổi tên task thành **P2**, mở job kiểm đủ 25 frame và cuboid.
- [ ] **Nhận ID chung cho đoạn 0–3:** sổ nhóm hiện đã có **18 ID** do Giang cập nhật. Dùng đúng vật/mô tả trong `SO_ID.csv`: **1–4 là Car, 5 là Van, 6 là Cyclist, 7–17 là Pedestrian, 18 là Car xuất hiện sau**. Không cấp lại theo thứ tự Merge. Mở frame **3** cùng Khôi, chỉ từng vật và ID; chỉ cấp số mới khi chắc chắn là vật chưa có trong sổ và đã thống nhất với người giữ sổ.

**Cách nối một vật:**

1. Bấm **`M`** → chọn khối vật ở frame đầu → **`F`** sang frame sau và chọn tiếp khối **cùng vật** → chọn đủ mọi frame vật xuất hiện trong đoạn 0–3 → **`M`** chốt.
2. Bảng Objects phải hiện **CUBOID TRACK** → mở **DETAILS → gid**, điền số trong sổ. Vật chỉ có một frame: giữ **CUBOID SHAPE**, vẫn điền `gid`.
3. Che hoàn toàn rồi hiện lại: cùng Track/ID, bật **Occluded `Q`** tại frame bị che. Ra khỏi vùng: **Outside `O`** tại frame đầu không còn trong vùng. **Không bật Outside chỉ vì hết đoạn ở frame 3.** Nếu ra rồi quay lại mà không chắc vật cũ, thống nhất ID mới và nhờ Khôi ghi quyết định.
4. Giữ nguyên lớp/kích thước; Pedestrian được lệch dài/rộng theo bước chân tối đa 0,2 m. Merge nhầm: `Ctrl+Z` hoặc **Split `Alt+M`**, rồi kiểm lại. Dùng `gid` chung, không lấy số ID tự sinh trên thẻ CVAT.

- [ ] **Track xong frame 0:** mọi vật đúng ID, kể cả vật một-frame.
- [ ] **Track xong frame 1:** đúng vật qua frame trước/sau, không ghép nhầm.
- [ ] **Track xong frame 2:** kiểm vật che/ra vùng, khối nội suy.
- [ ] **Track xong frame 3:** đối chiếu `gid` trực tiếp với Khôi. Bật **Color by → Instance**, tua 0–3 kiểm đổi Track bất thường, rồi `Ctrl+S`.

## 8. Xuất P2 và kiểm Khôi lần nữa

- [ ] **Xuất bản gốc P2:** task **P2 → Backup Task → Requests**, tải ZIP, chuyển/đổi tên thành `/tmp/day26/Quang_P2.zip`, chạy:

  ```bash
  python3 -m zipfile -e /tmp/day26/Quang_P2.zip /tmp/day26/quang-p2
  cp /tmp/day26/quang-p2/annotations.json nop_bai/p2/1.json
  cp -n nop_bai/p2/1.json nop_bai/p2/goc/1.json
  cmp nop_bai/p2/1.json nop_bai/p2/goc/1.json
  git add nop_bai/p2/1.json nop_bai/p2/goc/1.json
  git commit -m "Quang P2 ban goc"
  git push
  ```

- [ ] **Kiểm P2 của Khôi:** nhờ Khôi đưa P2 vào `main`, Quang đồng bộ rồi chạy hàm đã tạo ở bước 4:

  ```bash
  git fetch origin
  git merge --no-edit origin/main
  cvat_zip nop_bai/p2/2.json /tmp/day26/Khoi_P2.zip
  ```

  Đưa **`/tmp/day26/Khoi_P2.zip`** vào CVAT, tên **QC_Khoi_P2**. Kiểm **3–7**, bật **Color by → Instance**: cùng vật có giữ ID không, hai vật có trùng ID không, Merge thiếu frame không, Shape một-frame có `gid` không, Occluded/Outside đúng không. So biên 3 với Quang, biên 7 nhờ Khôi/Giang xác nhận. Ghi QC **Phase=2, 1→2**, để Khôi sửa.

- [ ] **Nhận QC P2 từ Thường:** Thường kiểm 0–3; Quang tự sửa trên task **P2** → lưu/backup → chạy lại hai lệnh giải nén và chép vào `p2/1.json` ở trên, **không chép vào `p2/goc/`** → commit/push bản sửa, báo Thường/Manh xác nhận.

## 9. Ghép P2 và rà toàn bộ chuỗi — phút 200–225

- [ ] **Thu đủ bản sửa P2 của 5 người rồi ghép:**

  ```bash
  git fetch origin
  git merge --no-edit origin/main
  ls nop_bai/p2/{1,2,3,4,5}.json nop_bai/p2/goc/{1,2,3,4,5}.json
  python3 tools/ghep.py nop_bai/p2/1.json nop_bai/p2/2.json nop_bai/p2/3.json nop_bai/p2/4.json nop_bai/p2/5.json --goc cvat/d26_nhom_backup.zip --ra nhom_p2.zip --bao-cao khac_biet_p2.csv --track
  cp -n khac_biet_p2.csv /tmp/day26/khac_biet_p2_dau.csv
  ```

- [ ] **Sửa hết lỗi CSV P2:** mở `khac_biet_p2.csv`; các cặp/người sửa như bước 5. Bắt buộc xử lý **thiếu gid, khác gid, một gid cho hai khối, một gid có nhiều lớp**; nhờ Giang đối chiếu sổ. Chủ khúc sửa task → xuất/push bản làm việc → Quang fetch/merge `origin/main` rồi ghép lại, không thay bản gốc.
- [ ] **Kiểm bản cuối trên CVAT:** đưa **`nhom_p2.zip`** vào CVAT, tên **QC_Nhom_P2**, bật **Color by → Instance**, tua **đủ 0–24**. Xem kỹ chuyển frame **3→4, 7→8, 11→12, 16→17**: một vật một Track/ID, không mất/nhân đôi, lớp/kích thước ổn định, che/ra vùng đúng. Sai thì nhờ chủ khúc sửa rồi ghép lại.
- [ ] **Lưu bản nhóm:** cùng Giang so `gid`/lớp/frame đầu-cuối với `SO_ID.csv`, sau đó:

  ```bash
  cp nhom_p2.json nop_bai/p2/nhom.json
  ```

  Gửi Manh số dòng CSV P2 đầu/cuối như P1. Script báo ghép xong hoặc tự kiểm 0 lỗi vẫn cần kiểm trực quan ở trên.

## 10. Báo cáo, push cuối và nộp LMS — phút 225–240

- [x] **Đã viết báo cáo Quang:** có kết quả P1/P2, sửa Cyclist theo QC, đối chiếu 11 → 10 cặp, bằng chứng và tự đánh giá theo phần đã làm; các QC còn mở được nêu rõ. Lệnh dưới chỉ dùng nếu cần khởi tạo trên máy khác:

  ```bash
  cp -n report/team/MSSV_HoTen.md report/team/2A202603056_NguyenVietQuang.md
  ```

- [ ] **Kiểm hồ sơ nhóm:** nhờ Manh hoàn tất `report/team/group_report.md` với số liệu CSV thật trước/sau, 3 ca khó; đủ 5 báo cáo cá nhân theo `TEAM.md`, không còn `...`. Xác nhận vòng QC **1→2→3→4→5→1** đã xong cả hai phase; cập nhật đóng góp trong `TEAM.md` và tick phiếu `phancong/01-quangts2531.md` theo việc thực sự xong.
- [ ] **Tự kiểm cuối:** thay `HASH_P1` bằng hash đã ghi ở bước 6:

  ```bash
  git diff HASH_P1 -- nop_bai/p1/
  python3 tools/kiem_tra.py --phase 2 --so-nguoi 5
  git status --short
  ```

  Diff P1 phải trống; tự kiểm phải **`ĐẠT Phase 2: 0 lỗi`**; đọc/xử lý cảnh báo. Mỗi phase đủ **11 JSON**: 5 bản làm việc + 5 bản gốc + `nhom.json`.

- [ ] **Push bản cuối:** xem danh sách staged; chỉ commit hồ sơ/JSON, giữ nguyên backup đề và `data/NOTICE.md`. Không đưa ZIP sinh thêm, dữ liệu giải nén, token/`.env` vào Git:

  ```bash
  git add nop_bai/p2 TEAM.md QUYET_DINH.md SO_ID.csv KIEM_CHEO.md report/team plan.md phancong/01-quangts2531.md
  git diff --cached --name-only
  git diff --cached --check
  git commit -m "Hoan tat Phase 2 va bao cao"
  git push
  ```

- [ ] **Tự nộp LMS:** mở link repo bằng cửa sổ ẩn danh để kiểm public/đủ tệp → đăng nhập LMS tài khoản **Quang** → dán link fork nhóm → gửi → kiểm trạng thái nộp thành công. Nhờ **từng người còn lại tự nộp** và xác nhận. Hạn mặc định: ca sáng 23:59 cùng ngày, ca chiều/tối 11:59 hôm sau, GMT+7; theo hạn Coach nếu có thay đổi.

Nguồn: [phân công Quang](phancong/01-quangts2531.md), [thao tác CVAT](HUONG_DAN.md), [quy trình nhóm](PHOI_HOP.md), [quy định nộp](SUBMISSION.md).
