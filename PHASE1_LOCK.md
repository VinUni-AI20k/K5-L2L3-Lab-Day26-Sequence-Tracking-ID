# Mốc khóa Phase 1

**Nhánh:** `2A2-26` · **Commit:** `Phase 1` · **Tag:** `phase-1`.

Quang yêu cầu chốt/khóa bản dữ liệu hiện tại. Snapshot có đủ 5 bản làm việc, 5 bản gốc và `nop_bai/p1/nhom.json`: **303 Shape, đủ frame 0–24**. Công cụ tự kiểm P1 đạt **0 lỗi**; ZIP `Quang_P1.zip` cục bộ được Git bỏ qua.

**QC tại thời điểm khóa vẫn còn 24 dòng:** frame 3: 8; frame 7: 5; frame 11: 3; frame 16: 8. Các nhận xét hình học trực quan còn mở, đồng thuận hiệu chỉnh 0/12 và chiều dài Van chưa được xác nhận đầy đủ. Việc tạo mốc khóa không có nghĩa các mục này đã xử lý xong. Chưa có bằng chứng để xác nhận mốc push trước phút 130.

Từ mốc này **không sửa bất kỳ tệp nào trong `nop_bai/p1/`**, kể cả bản làm việc, bản nhóm và `goc/`. Các chỉnh sửa tiếp theo thực hiện trên task P2, lưu trong `nop_bai/p2/`. Giữ các nhận xét P1 để đối chiếu, không tự đóng chúng khi chưa có xác nhận.

## Bắt đầu P2

1. Trên CVAT: **Tasks → + → Create from backup** → chọn `nhom_p1.zip` → đặt tên **P2**.
2. Quang làm frame **0–3** trên các khối đã có: Merge cùng vật thành Track và gán `gid`, thống nhất ID frame 3 với Khôi.
3. Lưu kết quả tại `nop_bai/p2/1.json`, giữ bản gốc P2 riêng; xem hướng dẫn trong [plan.md](plan.md).

Nếu máy khác chưa có ZIP, tạo lại từ đúng 5 JSON P1 đã khóa bằng lệnh `tools/ghep.py` trong plan. Lệnh chỉ tạo tệp ghép tạm ở gốc; không chép lại/ghi đè thư mục P1.

## Đối chiếu mốc khóa

```bash
git show --no-patch --oneline phase-1
git diff phase-1 -- nop_bai/p1/
```

Diff phải rỗng. [Manifest SHA-256](report/qc/phase1_lock.json) ghi hash toàn bộ tệp P1 tại mốc này; [CSV QC chưa xử lý hết](report/qc/khac_biet_p1_hien_tai.csv) và [biên bản kiểm chéo](KIEM_CHEO.md) giữ trạng thái thực tế.
