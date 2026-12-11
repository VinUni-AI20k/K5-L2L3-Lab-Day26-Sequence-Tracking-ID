# Nộp bài

## Loại bài

**Nhóm (4–6 người).**

Cả nhóm làm việc và push bài trên **một repo fork công khai** của trưởng nhóm, nhưng **mỗi thành viên phải tự nộp link repo đó trên LMS bằng tài khoản cá nhân**.

## Tên repo bài nộp

Trưởng nhóm fork trực tiếp từ repo đề gốc, đặt ở chế độ **public**, mời toàn bộ thành viên làm collaborator và đặt tên theo mẫu:

```text
K5-<Level>-DAY26-<TenNhom>-SequenceTrackingID
```

Thay `<Level>` bằng level hoặc lớp Coach công bố (`L2`, `L2A`, `L2B`, `L3`, `L3A` hoặc `L3B`) và `<TenNhom>` bằng tên nhóm viết liền, không dấu, không khoảng trắng.

Ví dụ: `K5-L3-DAY26-Nhom01-SequenceTrackingID`.

Mọi thành viên clone bằng **URL HTTPS của fork nhóm**, không tạo repo độc lập và không để fork private.

## Cấu trúc và tệp phải nộp

```text
<repo-nhom>/
  TEAM.md
  QUYET_DINH.md
  SO_ID.csv
  KIEM_CHEO.md
  nop_bai/
    p1/
      1.json ... <n>.json        # bản sau kiểm chéo Phase 1
      nhom.json                  # bản ghép nhóm Phase 1 (chép từ nhom_p1.json)
      goc/
        1.json ... <n>.json      # bản gốc trước kiểm chéo (chấm điểm cá nhân)
    p2/
      1.json ... <n>.json        # bản sau kiểm chéo Phase 2
      nhom.json                  # bản ghép nhóm Phase 2 (chép từ nhom_p2.json)
      goc/
        1.json ... <n>.json      # bản gốc trước kiểm chéo (chấm điểm cá nhân)
  report/
    team/
      group_report.md            # báo cáo nhóm
      <MSSV>_<HoTen>.md          # mỗi thành viên 1 tệp, ví dụ 20241234_NguyenVanAn.md
```

- Chép `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md` từ thư mục `mau/` ra thư mục gốc ngay ở bước chuẩn bị rồi điền trong quá trình làm bài.
- Giữ nguyên `cvat/d26_nhom_backup.zip` và `data/NOTICE.md`.
- **Không commit** tệp `.zip` tạo ra khi backup/ghép (`nhom_p1.zip`, `nhom_p2.zip`, bản Backup Task), tệp giải nén từ CVAT (`data/pointcloud/`, `data/related_images/`, `task.json`, `annotations.json`), mật khẩu, token hay `.env`.

## Mốc nộp và deadline (GMT+7)

- **Mốc tại lớp — Phase 1:** commit thư mục `nop_bai/p1/` (gồm `1.json`..`<n>.json`, `nhom.json`, `goc/`) cùng `TEAM.md` và `QUYET_DINH.md` với lời nhắn `Phase 1`, push lên repo nhóm **trước phút 130**. Sau mốc này không sửa thư mục `nop_bai/p1/`.
- **Mốc tại lớp — Nộp cuối:** hoàn tất Phase 2, báo cáo nhóm/cá nhân, push lên repo nhóm và nộp link lên LMS trong **phút 225–240**.
- **Hạn nộp LMS mặc định (GMT+7):**
  - Lab **ca sáng**: trước **23h59 GMT+7** cùng ngày học lab.
  - Lab **ca chiều hoặc tối**: trước **11h59 GMT+7** ngày hôm sau.
  - Nếu Key Coach công bố hạn khác trên lớp, áp dụng theo mốc đã công bố. Coach có thể xem xét gia hạn tối đa 48 giờ nếu có lý do chính đáng.

## Tự kiểm tra trước khi push

Chạy công cụ tự kiểm tra (ví dụ dưới dành cho nhóm 4 người; **nhóm 5 hoặc 6 người bắt buộc đổi `--so-nguoi 4` thành `5` hoặc `6`**):

Windows (PowerShell / CMD):

```powershell
python tools/kiem_tra.py --phase 1 --so-nguoi 4
python tools/kiem_tra.py --phase 2 --so-nguoi 4
```

macOS / Linux:

```bash
python3 tools/kiem_tra.py --phase 1 --so-nguoi 4
python3 tools/kiem_tra.py --phase 2 --so-nguoi 4
```

Sau khi lệnh báo `0 lỗi`:

1. Chạy `git status --short` để chắc chắn không stage tệp `.zip` ngoài `cvat/` hay thư mục giải nén `data/pointcloud/`.
2. Push lên fork nhóm và mở URL repo trong **cửa sổ ẩn danh** để xác nhận repo đang `public` và đủ tệp.
3. **Từng thành viên** tự dán URL fork công khai của nhóm lên LMS bằng tài khoản cá nhân trước deadline.

## Checklist

- [ ] Repo fork để `public` và đặt đúng tên `K5-<Level>-DAY26-<TenNhom>-SequenceTrackingID`.
- [ ] Đã điền đủ `TEAM.md` (STT `1..n` khớp đúng tên tệp `1.json..n.json`, Họ tên, MSSV, Vai trò, Khúc frame).
- [ ] Đã push commit `Phase 1` trước phút 130 và không sửa lại `nop_bai/p1/` sau mốc này.
- [ ] Đã giữ nguyên các tệp gốc trong `nop_bai/p1/goc/` và `nop_bai/p2/goc/`.
- [ ] Có đủ `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md` ở thư mục gốc.
- [ ] Có đủ `report/team/group_report.md` và một tệp `report/team/<MSSV>_<HoTen>.md` cho mỗi thành viên.
- [ ] Chạy `tools/kiem_tra.py --phase 2 --so-nguoi <4|5|6>` đạt `0 lỗi`.
- [ ] Không commit `.zip` tạo thêm, dữ liệu giải nén CVAT hay thông tin bí mật.
- [ ] Mọi thành viên đã tự nộp link repo fork công khai trên LMS trước deadline.
