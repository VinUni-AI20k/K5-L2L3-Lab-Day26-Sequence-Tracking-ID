# Hướng dẫn thực hành

Toàn bộ phần gán và sửa nhãn làm trên **CVAT 3D**. Phiếu QC là `submission/review.csv`, báo cáo là `submission/REPORT.md`, mở bằng trình soạn văn bản hoặc Excel. Cài đặt, phím tắt và cách mở task nằm trong [CVAT 3D](docs/CVAT_3D.md).

Buổi này không có giảng và demo. Làm theo thứ tự dưới đây và bám [mốc thời gian](CHECKPOINTS.md). Nếu chậm tiến độ, chuyển sang phần có điểm tiếp theo. Từ phút 220, dừng tìm thêm lỗi và ghi QC từ các vị trí đã xem. Từ phút 230, dừng chỉnh bài, lưu CVAT, tạo backup, hoàn tất báo cáo và nộp. Nếu không push được, xem [Nộp bài](SUBMISSION.md).

## 1. Chuẩn bị

1. Mở repo lớp theo link trên LMS, bấm **Fork** để tạo bản sao trong tài khoản GitHub của bạn, giữ chế độ công khai. Clone **fork của bạn** về máy bằng `git clone`, với URL lấy ở nút **Code**. Máy chưa có Git: trên Windows cài Git for Windows từ trang chính thức, trên macOS chạy `xcode-select --install`.
2. Bật CVAT và tạo hai task **Day26-W** và **Day26-A-B** bằng **Create from backup** theo [CVAT 3D](docs/CVAT_3D.md), mục 0 và 1.
3. Tua hết frame của cả hai task để chắc point cloud, ảnh camera và các khối đều hiện.

## 2. Tự làm quen (phút 0–25)

Phần này không chấm điểm, nhưng làm hết thì các phần sau mới nhanh. Tạo thêm một task nháp bằng **Create from backup** với `cvat/d26_w_backup.zip`, đặt tên `Nhap`. Thử thoải mái trong task đó rồi xóa. Đọc [CVAT 3D](docs/CVAT_3D.md), mục 3, trong lúc làm.

![Màn hình CVAT 3D: khung chính, ảnh camera, ba khung Top, Side, Front và bảng Objects](docs/img/man-hinh.jpg)

Làm đủ sáu việc, tự đánh dấu khi làm được:

1. Bấm vào một khối. Trong **Top**, kéo tâm, kéo cạnh và xoay bằng núm xanh. Bấm `Ctrl` + `Z` để hoàn tác.
2. Mở **Details** của khối, sửa **L**, đọc giá trị `ref`.
3. Bấm `F` vài frame, sửa vị trí khối. Dùng `E`, `R` để nhảy giữa các keyframe và xem các frame ở giữa được nội suy.
4. Bật `Q` (Occluded) ở một frame, bật `O` (Outside) ở một frame khác, rồi tắt lại.
5. Dùng `Alt` + `M` để tách một Track, rồi dùng `M` để gộp lại.
6. Vẽ một Track mới rồi xóa nó.

![Nút Draw new cuboid ở thanh bên trái, chọn Track](docs/img/ve-track.jpg)

## 3. Sửa tám lỗi ở clip W (phút 25–75)

Task **Day26-W** có 22 frame (0–21), 10 frame/s. Tọa độ của clip cố định theo mặt đường, nên **xe đỗ phải đứng yên** qua mọi frame. Clip có **tám lỗi**:

| Nhóm | Số lỗi | Gợi ý |
|---|---:|---|
| Kích thước | 2 | Một lỗi ở một frame, một lỗi phình dần qua nhiều frame |
| Hướng | 2 | Một khối quay ngược 180°, một khối xoay lệch dần |
| Vị trí | 2 | Một khối nhảy ở một frame, một xe đỗ có khối trượt dần |
| Cao độ | 1 | |
| ID | 1 | Một xe bị tách thành hai Track |

1. Tua từng frame bằng `D`/`F`, kiểm tra theo mục **Xem từng frame** dưới đây.
2. Lỗi trôi dần khó thấy khi bấm `F`, vì mỗi bước rất nhỏ. Với từng Track, so frame đầu, frame giữa và frame cuối.
3. Sửa trực tiếp trên khối ở **mọi frame bị lệch**. Với lỗi tách ID, dùng `M` theo đúng thao tác ở [CVAT 3D](docs/CVAT_3D.md), mục 3.
4. Giữ nguyên các khối đã đúng. Lưu bằng `Ctrl` + `S`.

### Xem từng frame (dùng cho cả ba clip)

- **Kích thước.** So chiều dài và rộng trong **Top**, chiều cao trong **Side** và bề rộng trong **Front**. Tìm mặt box hụt thân xe hoặc dư nhiều so với cụm điểm.
- **Đáy box.** Trong **Side** và **Front**, so đáy với điểm mặt đường cạnh xe. Tìm box lơ lửng hoặc chìm dưới mặt đường.
- **Hướng.** Trong **Top**, so đầu box với hướng thân xe ở frame này và các frame kề. Xem ảnh camera để phân biệt đầu và đuôi xe.
- **Vị trí.** Trong **Top**, theo dõi tâm box và cụm điểm qua từng frame. Tìm frame mà tâm box nhảy lệch khỏi quỹ đạo của xe.
- **ID.** Chọn **Appearance → Color by → Instance** để mỗi Track có một màu, rồi đọc số ID trong bảng **Objects**. Theo dõi từng cụm điểm trong **Top**. Xem ảnh camera để nhận ra cùng một xe qua màu và dáng. Kiểm tra một xe bị đổi sang ID khác, hai xe đổi ID cho nhau, hoặc một box hay một ID gộp hai xe.

## 4. Vẽ hai Track còn thiếu ở clip W (phút 75–115)

Hàng xe đỗ bên **trái** đường thiếu khối ở **hai chiếc**. Bạn thấy cụm điểm hình xe mà không có cuboid nào.

1. Tua hết clip để tìm hai cụm điểm đó. Dùng ảnh camera để xác nhận là xe.
2. Đo kích thước ở frame gần và dày điểm nhất (thường là cuối clip). Vẽ **Track** tại frame đầu tiên bạn thấy được cụm điểm, rồi giữ cùng L/W/H cho cả Track.
3. Xe đỗ đứng yên: đặt đúng vị trí và hướng ở một frame dày điểm rồi giữ nguyên qua các frame khác. Kiểm tra lại vài frame đầu, chỗ điểm thưa.
4. Mỗi xe là một Track, kéo dài đến frame 21. Không bật Outside. Để `ref` trống.

## 5. Vẽ Track còn thiếu ở clip A (phút 125–170)

Trong ảnh camera ở các frame đầu của A, tìm chiếc sedan xanh dương ở bên trái xe van vàng nhạt đang đỗ. Theo dõi sedan khi đi khuất sau xe van rồi hiện lại. Đối chiếu cụm điểm trong **Top** để xác định vị trí xe và mốc ra khỏi vùng gán nhãn.

Bỏ qua xe van vàng nhạt ở A và xe van trắng ngà ở B. Không vẽ box cho hai xe van. Dùng chúng để nhận biết chỗ xe khác bị che.

1. Xem hết đoạn xe còn trong vùng gán nhãn. Chọn frame tham chiếu có cụm điểm dày, thấy rõ thân xe. Đặt các mặt box sát rìa cụm điểm thân xe trong Top, Side và Front. Đặt đáy sát mặt đường cạnh xe. Bỏ qua điểm rời và điểm mặt đường khi đo thân xe. Không kéo dài box vào phần không thấy.
2. Vẽ khối bằng **Draw new cuboid**, nhãn `Vehicle`, chọn **Track** (không chọn **Shape**). Căn trong **Top** trước, sau đó **Side** và **Front**. Để `ref` trống cho Track mới.
3. Giữ cùng một Track qua các frame của xe. Chỉnh khối ở các frame cần đổi tư thế. Giữ cùng L/W/H từ frame tham chiếu cho cả Track, kể cả khi xe chỉ còn ít điểm.
4. Thêm keyframe ở chỗ đổi chuyển động, đổi hướng hoặc đổi cờ. Xem lại các frame nội suy. Bật **Occluded** (`Q`) tại frame đầu mà xe khác che gần hết thân xe, chỉ còn rất ít điểm hoặc không còn điểm. Tắt cờ khi thấy lại thân xe và cụm điểm đủ rõ.
5. Bật **Outside** (`O`) tại frame đầu tâm xe ra khỏi vùng gán nhãn, kể cả khi còn điểm ở đuôi hoặc còn thấy xe trong ảnh. Track ở A phải có **Outside** tại frame 12 của CVAT.
6. Đối chiếu dung sai trong [thang điểm](RUBRIC.md). Mỗi frame chỉ dùng tối đa một cờ trong hai cờ Occluded và Outside. Lưu bằng `Ctrl` + `S`.

## 6. Sửa Track ở A và B (phút 170–220)

1. Duyệt từng frame trong A và B theo mục **Xem từng frame** ở phần 3. Kiểm tra kích thước, đáy box, hướng, vị trí và ID. So với các frame kề trước khi sửa.
2. Với lỗi hình học, sửa khối ở các frame cần chỉnh. So với frame dày điểm để chỉnh kích thước và dùng **Side** để kiểm tra cao độ. Khi hướng bị đảo 180°, chỉnh lại hướng theo thân xe và ảnh camera.
3. Với lỗi ID, ghi lại clip, frame và `ref` gốc để điền QC. Dùng `Alt` + `M` để tách Track tại frame đang xem và `M` để gộp các đoạn đúng của cùng một xe. Kiểm tra từng xe giữ một Track qua cả clip.
4. Nếu một box phủ hai xe, chỉnh box về một xe và vẽ Track riêng cho xe còn lại tại frame đó. Gộp Track mới với các đoạn đúng của xe ấy.
5. Sau khi sửa, theo dõi mỗi xe qua cả clip. Kiểm tra mỗi xe giữ một Track riêng và các cờ Occluded đúng ở từng frame. Giữ nguyên các khối đã đúng. Lưu bằng `Ctrl` + `S`.

## 7. Ghi hai quyết định QC (phút 220–240)

1. Duyệt lại A và B trong CVAT bằng mục **Xem từng frame** ở phần 3 để tìm lỗi còn lại và chọn vị trí định ghi QC.
2. Mở `submission/review.csv`. Giữ nguyên dòng tiêu đề, thêm 2 dòng bắt đầu bằng `qc`, ở 2 vị trí khác nhau trong A hoặc B. Có thể dùng vị trí đã sửa, vị trí đã xem và giữ, hoặc vị trí cần kiểm tra thêm. Ghi clip, frame đầu, frame cuối (số frame trong clip, 0–11) và ID gốc (giá trị `ref`). Tránh các khoảng frame giao nhau của cùng ID trong cùng clip.
3. Trong `evidence`, ghi chi tiết thấy trong **Top**, **Side**, **Front**, ảnh camera hoặc các frame lân cận. Nếu nội dung có dấu phẩy thì đặt cả ô trong dấu ngoặc kép. Cột `proposed_fix` bắt đầu bằng đúng mã, rồi có thể thêm ghi chú sau một dấu cách. Lưu dưới dạng UTF-8.

Ví dụ dùng ID giả 99 để minh họa cách ghi.

```csv
stage,clip,frame_start,frame_end,track,issue,decision,evidence,proposed_fix
qc,B,1,1,99,position_jump,escalate,Top có hai cụm điểm nên chưa xác định được tâm,none
```

| Cột | Mã | Nghĩa |
|---|---|---|
| `issue` | `size` | Kích thước thay đổi sai |
| `issue` | `heading_flip` | Hướng bị đảo 180° |
| `issue` | `position_jump` | Tâm khối nhảy vị trí |
| `issue` | `z_error` | Khối sai cao độ |
| `issue` | `id_split` | Một xe bị tách thành nhiều ID |
| `issue` | `id_switch` | Hai xe bị đổi ID |
| `issue` | `merge` | Nhiều xe bị gộp vào một ID hoặc một khối |
| `issue` | `other` | Trường hợp khác, kể cả cảnh báo xem xong nên giữ |
| `decision` | `fix` | Có bằng chứng để sửa |
| `decision` | `keep` | Có bằng chứng để giữ |
| `decision` | `escalate` | Chưa đủ căn cứ để giữ hoặc sửa. Ghi điều còn phân vân và góc nhìn hoặc frame cần người chấm đối chiếu. Dùng `none` nếu chưa đề xuất sửa. |
| `proposed_fix` | `same_size` | Dùng kích thước từ frame tham chiếu |
| `proposed_fix` | `rotate_180` | Xoay hướng 180° |
| `proposed_fix` | `interpolate` | Nội suy vị trí từ các frame phù hợp |
| `proposed_fix` | `align_ground` | Chỉnh đáy theo mặt đường |
| `proposed_fix` | `join_id` | Nối các đoạn của cùng một xe |
| `proposed_fix` | `swap_id` | Đổi lại ID cho đúng từng xe |
| `proposed_fix` | `split_box` | Tách khối hoặc ID cho từng xe |
| `proposed_fix` | `none` | Chưa cần hoặc chưa có căn cứ đề xuất sửa |

## 8. Lưu, lấy tệp nộp, viết báo cáo và nộp

1. Trong CVAT, bấm **Save** ở cả hai task.
2. Ở trang **Tasks**, với từng task chọn **Actions → Backup Task**, rồi tải ZIP ở trang **Requests**. Làm bước này ngay khi xong từng phần lớn để có bản dự phòng.
3. Mở ZIP của **Day26-W**, chép **chỉ** `annotations.json` vào thư mục `submission/` và đổi tên thành `tracks_w.json`. Mở ZIP của **Day26-A-B**, làm tương tự và đổi tên thành `tracks.json`. Không đưa ZIP lên repo. Trên Windows, bật phần mở rộng tên tệp để kiểm tra đuôi.
4. Điền `submission/REPORT.md`. Nên ghi dần mỗi khi xong một phần, vì phút cuối không đủ để nhớ lại. Không đưa task `Nhap` vào bài nộp.
5. Commit, push lên fork và nộp link LMS theo [hướng dẫn nộp bài](SUBMISSION.md).

## Khác với slide

- Bài này không dùng `check_tracks.py` hay `tracks.csv`. Mọi lỗi được tìm và sửa trong CVAT.
- Tốc độ ONCE 1 frame/s ở slide 58 không áp dụng. A và B có 2 frame/s, W có 10 frame/s.
- Slide 58 nói có kiểm tự động. Bài này không có công cụ tự kiểm. Hãy duyệt từng frame.
