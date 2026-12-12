# Rà soát P2 theo bảng Khôi

Đã có `p2/2.json`; đối chiếu trực tiếp frame 3: Quang 17 Track, Khôi 17 Track; bộ gid/lớp khớp. Kết quả JSON không thay thế xác nhận danh tính/hình học trên CVAT.

| gid | Quang hiện tại frame 3 | Khôi frame 3 | Lệch trước sửa (%) | Lệch hiện tại (%) |
|---|---|---|---:|---:|
| 4 | 4.204 × 1.838 × 1.859 | 4.542 × 1.867 × 2.175 | 17.002 | 17.002 |
| 6 | 2.351 × 0.573 × 1.926 | 2.351 × 0.573 × 1.926 | 85.206 | 0.078 |
| 7 | 0.786 × 0.644 × 1.777 | 0.962 × 0.761 × 1.787 | 22.404 | 22.404 |
| 8 | 0.786 × 0.644 × 1.777 | 0.591 × 0.618 × 1.787 | 32.944 | 32.944 |
| 9 | 0.786 × 0.644 × 1.777 | 0.806 × 0.552 × 1.787 | 16.743 | 16.743 |
| 10 | 0.786 × 0.644 × 1.777 | 0.601 × 0.630 × 1.787 | 30.737 | 30.737 |
| 11 | 0.857 × 0.644 × 1.706 | 0.522 × 0.523 × 1.874 | 64.219 | 64.219 |
| 13 | 0.786 × 0.644 × 1.777 | 0.491 × 0.635 × 1.669 | 60.073 | 60.073 |
| 14 | 0.786 × 0.644 × 1.777 | 0.573 × 0.634 × 1.669 | 37.134 | 37.134 |
| 15 | 0.786 × 0.644 × 1.777 | 0.843 × 0.760 × 1.303 | 36.400 | 36.400 |
| 17 | 0.786 × 0.644 × 1.777 | 0.472 × 0.628 × 1.648 | 66.349 | 66.349 |

Trong 11 trường hợp Khôi báo: trước sửa có 11 cặp vượt 15%; hiện còn 10 cặp.

Tỷ lệ dùng cùng cách kiểm trong `ghep.py`: chênh tuyệt đối chia cho kích thước nhỏ hơn, xét riêng từng chiều.

## Biến thiên kích thước trong bản Giang trên repo

| gid | Lớp | Dao động dài/rộng/cao (m) | Vượt guideline |
|---|---|---|---|
| 1 | Car | 0.050 / 0.044 / 0.002 | Có |
| 2 | Car | 0.087 / 0.036 / 0.016 | Có |
| 3 | Car | 0.000 / 0.000 / 0.000 | Không |
| 4 | Car | 0.022 / 0.013 / 0.155 | Có |
| 5 | Van | 0.462 / 0.103 / 0.028 | Có |
| 6 | Cyclist | 0.000 / 0.000 / 0.000 | Không |
| 7 | Pedestrian | 0.502 / 0.220 / 0.053 | Có |
| 8 | Pedestrian | 0.149 / 0.070 / 0.013 | Có |
| 9 | Pedestrian | 0.246 / 0.018 / 0.033 | Có |
| 12 | Pedestrian | 0.087 / 0.060 / 0.197 | Có |
| 13 | Pedestrian | 0.140 / 0.055 / 0.071 | Có |
| 14 | Pedestrian | 0.113 / 0.026 / 0.011 | Có |
| 15 | Pedestrian | 0.233 / 0.170 / 0.437 | Có |
| 16 | Pedestrian | 0.220 / 0.103 / 0.407 | Có |
| 17 | Pedestrian | 0.338 / 0.090 / 0.048 | Có |
| 18 | Car | 0.000 / 0.000 / 0.000 | Không |

Giang `gid=12`, keyframe 9: `occluded=True`. Cờ đã có, chưa xác nhận che khuất chỉ từ cờ.

Car `gid=3` của Giang bắt đầu ở frame 8; đối chiếu Khôi–Giang còn cảnh báo phép đếm 8–9 điểm thô ở frame 7 (xem biên bản). Không tự thêm/xóa box.

## Đề xuất và phạm vi công cụ

- Mặc định chỉ xem trước Cyclist `gid=6` theo bộ Khôi đã chọn: `2.351 × 0.573 × 1.926 m`, áp dụng cùng kích thước cho mọi keyframe để Track ổn định.
- Anchor `bottom` giữ nguyên đáy mỗi keyframe khi đổi chiều cao; không tự tìm mặt đường. Muốn sửa đáy phải chốt `bottom_z_by_frame` trong profile từ Side view.
- Car `gid=4`: đáy Quang ≈ −1.570 m, Khôi báo ≈ −1.751 m; chưa tự lấy đáy/kích thước Khôi làm chuẩn.
- Các gid còn lại là đề xuất cần nhóm chốt; không tự co người xuống chiều cao khoảng 1.30 m để hết cảnh báo.
- `--gids` chỉ rõ các gid muốn lấy bộ kích thước trong profile sau khi đã chốt. Công cụ không sửa P1, goc/, ID/lớp/hướng hoặc cờ Occluded/Outside.
