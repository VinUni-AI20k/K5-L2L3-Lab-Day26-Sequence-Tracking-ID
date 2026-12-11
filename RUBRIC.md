# Thang điểm

| Phần | Điểm | Cách tính |
|---|---:|---|
| Phase 1: task P1 | 40 | Chấm trên tệp gửi Google Form. Xem mục dưới. |
| Track còn thiếu ở A | 20 | Khớp khối và kích thước 8, một ID xuyên suốt 6, cờ Occluded 3, mốc vào và ra 3. |
| Sửa Track ở A và B | 25 | Lệch kích thước, hướng quay 180°, vị trí nhảy, sai cao độ, tách ID: mỗi mục 3 điểm. Đổi ID 6 điểm, gộp ID 4 điểm. |
| Giữ các khối đúng | 5 | Khối, ID và cờ vốn đúng ở A, B không bị sửa hỏng. |
| Quyết định QC | 10 | Hai vị trí khác nhau, tối đa 5 điểm mỗi dòng. Tự động chấm 1 điểm nếu clip, khoảng frame và ID gốc (ID trước khi chỉnh sửa) khớp vị trí được chấp nhận. Tự động chấm thêm 2 điểm nếu cả ba mã `issue`, `decision` và `proposed_fix` khớp. Người chấm đọc `evidence` và cho 0–2 điểm theo chi tiết quan sát và góc nhìn hoặc frame đối chiếu. |
| **Tổng** | **100** | |

## Cách chấm Phase 1

| Thành phần | Tỷ trọng | Tính thế nào |
|---|---:|---|
| Giữ ID | 50% | IDF1: mỗi xe được ghép với một Track, chỉ frame mà Track đó nằm đúng trên xe đó mới được tính. Vỡ Track, tráo ID, thiếu xe đều mất điểm. |
| Khớp khối | 35% | Từng khối: tâm lệch không quá 0,6 m, hướng 15°, mỗi chiều 15%, tâm đứng 0,35 m được đủ. Lệch không quá 1 m và 30° được nửa. Xe xa hoặc thưa điểm tính gấp đôi. |
| Không thừa khối | 15% | Khối trong vùng chấm mà không ứng với xe nào. Thừa từ một nửa số khối cần có trở lên thì mất cả phần này. |

Điểm được quy đổi để tệp ban đầu bằng 0 và bài đúng hoàn toàn bằng 40. Tệp giống hệt nhau giữa hai người sẽ được hỏi lại.

## Chung

- `submission/REPORT.md` là phần bắt buộc, không có điểm riêng. Người chấm dùng báo cáo để đối chiếu khi đọc `evidence`.
- Tại frame được chấm, dung sai tâm XY là 0,4 m, đáy z là 0,2 m, chiều cao là 5% và hướng là 15°. Để chỉnh L/W, chọn frame thấy rõ thân xe. Áp các mặt box sát cụm điểm thân xe trong Top và Front.
- Khi bằng chứng chỉ cho thấy trục xe, điểm hướng dựa trên trục thấy được. Với Track mới, L/W/H được đối chiếu với kích thước chuẩn. Bài chấm dùng box đạt chuẩn kích thước đầu tiên ở frame thấy rõ xe làm mốc. Mỗi chiều ở các frame khác phải nằm trong 5% so với mốc đó, kể cả khi xe bị che.
- Dung sai mốc vào, mốc ra và đầu/cuối khoảng Occluded là 1 frame tại các mốc được chấm.
- Điểm khớp khối tính theo tỷ lệ frame đạt. Điểm một ID cho Track mới tính theo độ phủ và tính nhất quán. Với Track đã có, mỗi xe phải giữ một ID riêng qua cả clip. Các xe thuộc mục sửa ID được kiểm tra ở mục đó. Khi tách box, mỗi box phải vừa với một xe tại frame sửa. Điểm giữ các khối đúng dựa trên tỷ lệ khối đúng cần giữ ở A và B, nhân với tỷ lệ xe còn lại giữ đúng ID và tỷ lệ frame có cờ Occluded đúng trên các Track đã có. Những frame thiếu căn cứ được miễn kiểm tra ở tiêu chí tương ứng.
- Frame thiếu, trùng, dư khối hoặc không hợp lệ ảnh hưởng điểm ở mục liên quan. Phần Track chấm trên các Track.
- Nộp đúng 2 dòng `qc`. Mỗi vị trí QC chỉ tính một lần, kể cả khi đổi mã lỗi hoặc ghi khoảng frame giao nhau của cùng ID trong cùng clip.
- Bài chấm đọc `tracks.json` và tệp Phase 1 lấy từ bản backup CVAT và nội suy giữa các keyframe giống CVAT, nên khối hiện trong CVAT là khối được chấm. Không có công cụ tự kiểm. Hãy duyệt từng frame để tìm lỗi.
