# Đối chiếu gid P2 của Quang với dữ liệu nhóm

> Lịch sử chuẩn bị ID trước commit `99cd6ab`. Quang hiện đã đủ gid, có bản gốc và đã sửa Cyclist; xem [trạng thái mới](TRANG_THAI_P2.md). Không chạy lại công cụ ID cũ sau khi đổi hình học.

## Kết quả hiện tại

- Nguồn kiểm: `Quang_P2.zip`, SHA-256 annotations `26b0d29b8992c17db87ae1dfde5b77c04c55d73e1188f42b4c28fc255350b84c`.
- Có **17 Track**, **17 Track thiếu `gid`**. Nội dung annotations vẫn giống bản đã nhận trước đó.
- Sổ chung lấy từ `origin/main` commit `f46df9c`: **18 ID**, đã đồng bộ về `SO_ID.csv`.
- Đã có P2 của Giang (frame 7–11); **chưa có P2 của Khôi (`2.json`) ở các nhánh đã fetch**, nên chưa đối chiếu được cùng vật ở frame gối 3.
- Kiểm cú pháp/đối chiếu lớp/khối trùng ID của Giang với sổ: **0 phát hiện** trong khúc 7–11. Kết quả này chưa chứng minh danh tính mỗi vật bằng quan sát.
- **Chưa thể kết luận ID Quang khớp hoặc lệch người khác vì trường gid của Quang đang trống.** Số tự sinh trên thẻ CVAT không phải gid chung.

## Các Track cần điền gid

Số thứ tự dưới là vị trí trong tệp, không phải gid và không phải số ID của CVAT.

| Thứ tự trong tệp | Lớp | gid hiện tại | Tâm frame 3: x, y (m) |
|---|---|---|---|
| 1 | Pedestrian | Trống | 12.28, -8.23 |
| 2 | Pedestrian | Trống | 12.79, -7.53 |
| 3 | Pedestrian | Trống | 12.86, -6.84 |
| 4 | Pedestrian | Trống | 12.75, -5.97 |
| 5 | Pedestrian | Trống | 12.89, -5.01 |
| 6 | Car | Trống | 15.68, 6.18 |
| 7 | Pedestrian | Trống | 20.45, -9.24 |
| 8 | Pedestrian | Trống | 21.52, 8.03 |
| 9 | Pedestrian | Trống | 21.51, 8.67 |
| 10 | Car | Trống | 23.65, 6.08 |
| 11 | Cyclist | Trống | 26.66, 4.22 |
| 12 | Van | Trống | 28.40, 0.21 |
| 13 | Car | Trống | 31.87, 6.28 |
| 14 | Truck | Trống | 38.41, 3.73 |
| 15 | Pedestrian | Trống | 35.10, -4.61 |
| 16 | Pedestrian | Trống | 35.06, -3.77 |
| 17 | Pedestrian | Trống | 35.19, -5.28 |

## ID nhóm hiện đang quy ước

| gid | Lớp | Mô tả từ sổ nhóm |
|---|---|---|
| 1 | Car | hatchback xanh dam do dau le trai gan xe ghi hinh |
| 2 | Car | Mercedes den do thu 2 le trai huong nguoc chieu |
| 3 | Car | Mercedes SLK den do thu 3 le trai khuat tai 4-7 va 16-20 |
| 4 | Car | MPV VW T4 xanh di nguoc chieu lan trai |
| 5 | Van | xe buyt van trang do di cung chieu phia truoc |
| 6 | Cyclist | nguoi di xe dap nguoc chieu lan trai |
| 7 | Pedestrian | ao trang quan den di cung chieu via he phai sat duong nhat |
| 8 | Pedestrian | ao khoac nau quan jean di cung chieu via he phai thu 2 |
| 9 | Pedestrian | toc dai ao nau di cung chieu via he phai thu 3 |
| 10 | Pedestrian | ao xam quan kaki di cung chieu via he phai thu 4 |
| 11 | Pedestrian | ao nau ngoai cung di cung chieu via he phai thu 5 |
| 12 | Pedestrian | ao trang sang giua via he phai bi cay che tai frame 9 |
| 13 | Pedestrian | nam ao den di cung chieu via he trai sat toa nha |
| 14 | Pedestrian | nu ao be di cung chieu via he trai ben phai gid 13 |
| 15 | Pedestrian | ao xanh di nguoc chieu via he phai xa sat duong nhat |
| 16 | Pedestrian | ao den quan short o giua nhom 3 nguoi via he phai xa |
| 17 | Pedestrian | ao so mi ca ro ngoai cung nhom 3 nguoi via he phai xa |
| 18 | Car | hatchback toi mau do thu 4 le trai sau SLK khuat 11-17 |

## Bước sửa

1. Trên CVAT, mở từng Track → **DETAILS → gid**, điền theo đúng vật/mô tả trong `SO_ID.csv`; **không đánh số theo thứ tự Merge**.
2. Rà Track Truck ở frame 3, x≈38.4/y≈3.7 m: sổ nhóm không có lớp Truck và review STT5 đã yêu cầu Car cho khối này. Quang xác nhận/áp dụng sửa lớp trên P2, giữ P1 đã khóa.
3. So từng vật/gid tại frame 3 với Khôi khi có P2 của Khôi.
4. **Ctrl+S → Backup Task mới → Requests tải bản mới**, đặt tên `Quang_P2_co_gid.zip` để phân biệt với bản đang thiếu ID.

Gốc P2 chưa được chốt; JSON nháp và mọi tệp P1 đã khóa không được tự sửa ID/danh tính trong lần kiểm này.
