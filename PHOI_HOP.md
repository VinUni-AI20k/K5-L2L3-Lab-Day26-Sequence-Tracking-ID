# Quy trình chia việc và đồng thuận

## 1. Vai trò và bộ sổ

Mỗi người giữ một vai chính (4 vai đầu). Với **nhóm 4 người**, người giữ vai **QC** kiêm thêm viết báo cáo và kiểm hướng/kích thước. Với **nhóm 5–6 người**, chia riêng hai vai bổ sung bên dưới.

| Vai | Giữ gì |
|---|---|
| Trưởng nhóm | `TEAM.md`, ghép tệp, quản lý repo nhóm |
| Giữ guideline | `QUYET_DINH.md`: ca khó, cách chốt, frame ví dụ |
| Giữ sổ ID | `SO_ID.csv`: `gid`, lớp, mô tả (màu/vị trí), frame đầu, frame cuối, người cấp |
| QC | `KIEM_CHEO.md`: biên bản kiểm chéo |
| (Nhóm 5–6) Kiểm hướng và kích thước | Rà lệch kích thước/hướng ở các frame gối và trong `khac_biet*.csv` |
| (Nhóm 5–6) Viết báo cáo | Tổng hợp `report/team/group_report.md` |

Ngay trong phút 0–20, trưởng nhóm điền `TEAM.md` (STT `1..n` khớp tên tệp `1.json..n.json`) và chép `QUYET_DINH.md`, `SO_ID.csv`, `KIEM_CHEO.md` từ thư mục `mau/` ra **thư mục gốc** của repo.

## 2. Hiệu chỉnh trước khi chia (phút 20–40)

Cả nhóm gán độc lập **frame 0 và frame 12**, đặt cạnh nhau, đếm số vật mỗi người gán, so lớp, hướng và kích thước.
Mỗi chỗ khác nhau ghi một dòng vào `QUYET_DINH.md`. Chốt xong mới chia khúc làm Phase 1.

## 3. Chia khúc (frame tính theo CVAT, 0–24)

Khúc kề nhau gối **1 frame**. Khúc chia theo số khối nên số frame mỗi người khác nhau (đầu đoạn đông vật hơn).

| Người (`STT`) | Nhóm 3 (N36) | Nhóm 4 | Nhóm 5 | Nhóm 6 |
|---|---|---|---|---|
| 1 | 0–6 | 0–4 | 0–3 | 0–3 |
| 2 | 6–12 | 4–9 | 3–7 | 3–6 |
| 3 | 12–24 | 9–15 | 7–11 | 6–9 |
| 4 | | 15–24 | 11–16 | 9–12 |
| 5 | | | 16–24 | 12–17 |
| 6 | | | | 17–24 |

> Nhóm N36 có 3 người: mỗi người kiêm 2 vai (1: Trưởng nhóm + Viết báo cáo · 2: Giữ guideline + QC · 3: Giữ sổ ID + Kiểm hướng/kích thước). Chi tiết ở [TEAM.md](TEAM.md).

## 4. Đồng thuận sau khi gán

1. **Frame gối nhau:** hai người cạnh nhau so từng vật: có/không, lớp, kích thước lệch quá 15%, hướng lệch quá 15°.
2. **Kiểm chéo:** người `k` kiểm khúc của người `k+1` (người cuối kiểm người `1`), ghi lỗi vào `KIEM_CHEO.md` gồm frame, vật, vấn đề và trạng thái sửa. Chủ khúc tự sửa.
3. **Bất đồng:** theo [GUIDELINE.md](GUIDELINE.md); guideline chưa nói thì xem lại ảnh và point cloud, biểu quyết, người giữ guideline chốt và ghi vào `QUYET_DINH.md`.
4. **Phase 2 (`gid`):** dùng số nguyên dương liên tiếp (`1`, `2`, `3`..., không thêm số 0 ở đầu). Người 1 cấp `gid` cho khúc của mình; người kế tiếp nhận `gid` của vật có mặt ở frame gối nhau, rồi mới cấp số mới. Mọi số mới đều ghi vào `SO_ID.csv`, ví dụ:
   ```csv
   gid,lop,mo_ta,frame_dau,frame_cuoi,nguoi_cap
   1,Car,sedan trang ben trai gan xe ghi hinh,0,24,1
   ```
5. **Ghép:** trưởng nhóm chạy `tools/ghep.py` (xem [HUONG_DAN.md](HUONG_DAN.md)), mở `khac_biet_p1.csv` (Phase 2: `khac_biet_p2.csv`), xử lý từng dòng rồi ghép lại.
6. **Giữ tệp gốc:** mỗi người xuất bản của mình vào `nop_bai/p1/goc/` (và `nop_bai/p2/goc/`) **trước** khi sửa theo kiểm chéo (để chấm điểm cá nhân).
