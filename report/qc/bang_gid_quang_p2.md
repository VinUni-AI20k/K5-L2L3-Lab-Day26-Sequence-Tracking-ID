# Điền gid cho 17 Track P2 của Quang

Trong `Quang_P2.zip` hiện tại, cả 17 `gid` đang trống. Điền trường **DETAILS → gid**, không đổi số ID tự sinh trên thẻ Objects.

Bảng theo `SO_ID.csv`, nhận dạng bằng lớp và tâm khối tại **frame 0**. Thứ tự trong ZIP không phải ID hiển thị của CVAT. Các cặp người bên trái được đối chiếu thêm với vị trí `gid=13/14` trong P2 của Giang; biên frame 3 vẫn cần xác nhận với Khôi khi có bài P2 của Khôi.

| gid cần điền | Thứ tự trong ZIP | Lớp hiện tại → lớp cần dùng | Tâm frame 0: x, y (m) | Tâm frame 3: x, y (m) | Mô tả từ sổ nhóm |
|---|---:|---|---|---|---|
| 1 | 6 | Car | 15.68, 6.18 | 15.68, 6.18 | hatchback xanh dam do dau le trai gan xe ghi hinh |
| 2 | 10 | Car | 23.71, 6.09 | 23.65, 6.08 | Mercedes den do thu 2 le trai huong nguoc chieu |
| 3 | 13 | Car | 31.88, 6.39 | 31.87, 6.28 | Mercedes SLK den do thu 3 le trai khuat tai 4-7 va 16-20 |
| 4 | 14 | Truck → Car | 40.96, 3.23 | 38.41, 3.73 | MPV VW T4 xanh di nguoc chieu lan trai |
| 5 | 12 | Van | 26.25, 0.21 | 28.40, 0.21 | xe buyt van trang do di cung chieu phia truoc |
| 6 | 11 | Cyclist | 29.62, 4.29 | 26.66, 4.22 | nguoi di xe dap nguoc chieu lan trai |
| 7 | 5 | Pedestrian | 11.87, -5.01 | 12.89, -5.01 | ao trang quan den di cung chieu via he phai sat duong nhat |
| 8 | 4 | Pedestrian | 11.72, -5.97 | 12.75, -5.97 | ao khoac nau quan jean di cung chieu via he phai thu 2 |
| 9 | 3 | Pedestrian | 11.89, -6.84 | 12.86, -6.84 | toc dai ao nau di cung chieu via he phai thu 3 |
| 10 | 2 | Pedestrian | 11.78, -7.53 | 12.79, -7.53 | ao xam quan kaki di cung chieu via he phai thu 4 |
| 11 | 1 | Pedestrian | 11.37, -8.23 | 12.28, -8.23 | ao nau ngoai cung di cung chieu via he phai thu 5 |
| 12 | 7 | Pedestrian | 19.56, -9.22 | 20.45, -9.24 | ao trang sang giua via he phai bi cay che tai frame 9 |
| 13 | 9 | Pedestrian | 20.91, 8.69 | 21.51, 8.67 | nam ao den di cung chieu via he trai sat toa nha |
| 14 | 8 | Pedestrian | 20.92, 8.02 | 21.52, 8.03 | nu ao be di cung chieu via he trai ben phai gid 13 |
| 15 | 16 | Pedestrian | 35.90, -3.74 | 35.06, -3.77 | ao xanh di nguoc chieu via he phai xa sat duong nhat |
| 16 | 15 | Pedestrian | 36.00, -4.58 | 35.10, -4.61 | ao den quan short o giua nhom 3 nguoi via he phai xa |
| 17 | 17 | Pedestrian | 36.00, -5.32 | 35.19, -5.28 | ao so mi ca ro ngoai cung nhom 3 nguoi via he phai xa |

## Sửa trên CVAT

1. Mở task P2 đang có 17 Track, về **frame 0**.
2. Bấm khối của vật trong bảng để chọn Track; thẻ tương ứng trong **Objects** bên phải sẽ được chọn.
3. Riêng khối đang mang lớp **Truck** ở frame 0 khoảng **x=40.96, y=3.23** (frame 3: **x=38.41, y=3.73**): đổi lớp Track thành **Car** theo review STT5/Giang, rồi nhập `gid=4`.
4. Với từng Track, mở **DETAILS**, nhập số ở cột `gid cần điền` vào ô **gid**; không tạo Track mới và không đổi số ID tự sinh trên thẻ.
5. `gid` thuộc Track nên nhập một lần cho Track, không nhập lại từng frame. Tua 0–3 để kiểm đúng vật/lớp và bàn giao với Khôi tại frame 3.
6. **Ctrl+S** → về Tasks → **Backup Task** của đúng task P2 → Requests → tải backup mới, đặt tên `Quang_P2_co_gid.zip` rồi đưa vào repo để kiểm lại.

Nguồn dữ liệu: `Quang_P2.zip` annotations SHA-256 `26b0d29b8992c17db87ae1dfde5b77c04c55d73e1188f42b4c28fc255350b84c`, sổ nhóm từ `origin/main` đã đồng bộ. Bảng này là hướng dẫn điền ID; chưa sửa JSON, chưa chốt bản gốc P2. Toàn bộ P1 đã khóa giữ nguyên.
