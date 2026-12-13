# Báo cáo nhóm — Day 26 — T12

## 1. Nhóm và phạm vi

Nhóm T12, lớp L2, 5 thành viên; repo công khai `rifujin123/K5-L2-DAY26-T12-SequenceTrackingID`. Thông tin, MSSV và vai trò ở [TEAM.md](../../TEAM.md). Số liệu dưới đọc từ tệp thực tế sau đồng bộ main `afa5847` và bản P2 Quang sửa Cyclist; trạng thái chưa hoàn tất toàn nhóm được giữ rõ.

| STT | Thành viên | Khúc frame | P1 cá nhân | P2 hiện có |
|---|---|---|---:|---|
| 1 | Nguyễn Viết Quang | 0–3 | 68 Shape, có gốc | 17 Track, 0 Shape, có gốc; đã sửa Cyclist gid 6 |
| 2 | Lê Tuấn Khôi | 3–7 | 80 Shape, có gốc | 17 Track, có gốc; bản xuất còn 222 Shape ngoài đoạn 3–7 |
| 3 | Nguyễn Trường Giang | 7–11 | 72 Shape, có gốc | 16 Track + 2 Shape một-frame, có gốc |
| 4 | Phạm Đức Manh | 11–16 | 66 Shape, có gốc | `4.json` có 66 Shape chưa có gid/Track; thiếu gốc P2 |
| 5 | Bùi Thị Thường | 16–24 | 69 Shape, có gốc | 17 Track, 0 Shape, có gốc; còn QC danh tính/kích thước |

## 2. Quy trình và Phase 1

Chia khúc có frame gối 3/7/11/16, kiểm chéo theo vòng 1→2→3→4→5→1. Quang xác nhận đã kiểm với Khôi; Thường ghi review Quang; Giang ghi review Manh; Manh ghi review Thường và xuất bản sửa trên task QC. Các nhận xét và trạng thái cụ thể ở [KIEM_CHEO.md](../../KIEM_CHEO.md).

Đã thu đủ 5 bản làm việc và 5 bản gốc P1. Giữ frame gối cho người đứng trước, bản ghép có **303 Shape, đủ 25 frame 0–24**. Sau đổi lớp Truck→Car theo review Thường, CSV giảm **25 → 24 dòng**: 19 lệch kích thước, 4 chỉ một phía gán, 1 lệch hướng. Theo frame: 3 có 8 dòng, 7 có 5, 11 có 3, 16 có 8.

P1 đã khóa tại commit `7266d3a`/tag `phase-1`, vẫn còn 24 cảnh báo; kiểm cấu trúc đạt 0 lỗi không thay cho QC hình học. Không sửa `nop_bai/p1/` sau khóa. Các bản sửa Manh và bản QC Thường được lưu riêng làm tham khảo, chưa ghi đè snapshot. Chưa xác nhận thời gian bắt đầu để chứng minh push trước phút 130.

Theo phiếu Khôi cập nhật, nhóm chọn không gán thử frame 0/12; không ghi nhận đã hoàn thành bước hiệu chỉnh này. Đã có quyết định bus thuộc lớp Van và chọn Cyclist dài 2,351 m trong [QUYET_DINH.md](../../QUYET_DINH.md).

## 3. Phase 2 và số liệu kiểm chéo

| Phần đối chiếu | Kết quả hiện tại |
|---|---|
| Quang–Khôi, frame 3 | 17/17 gid và lớp khớp; cặp lệch kích thước >15% giảm 11 → 10 sau sửa Cyclist Quang |
| Cyclist gid 6 | Quang 2,351 × 0,573 × 1,926 m; Khôi/Giang dùng số đầy đủ tương ứng, sai khác Quang do làm tròn dưới 0,1% |
| Khôi–Giang, frame 7 | 17 gid chung khớp lớp; gid 16 đã hết cảnh báo, còn gid 15 lệch kích thước khoảng 33,5% |
| P2 nhóm | Chưa ghép đủ 5 thành viên; chưa có `nop_bai/p2/nhom.json` |
| Tự kiểm P2 toàn nhóm | 2 lỗi thiếu tệp: gốc Manh và bản ghép nhóm |

Bản Giang mới (`cd81d0d`, đã merge vào main `afa5847`) có kích thước Track trong giới hạn guideline khi kiểm JSON: xe không đổi kích thước, Pedestrian giữ chiều cao và dài/rộng dao động ≤0,2 m. Giang đã bổ sung Car gid 3 tại frame 7 với Occluded, chỉnh gid 16 và xác nhận gid 12/frame 9 trong biên bản. Lần đối chiếu hiện tại frame 7 khớp 17 gid/lớp, còn kích thước gid 15 lệch khoảng 33,5%. [Tài liệu Khôi–Giang](../qc/kiem_cheo_p2_khoi_giang.md) giữ lịch sử trước cập nhật; phản hồi mới ở KIEM_CHEO.md. Điểm trong hộp có thể thuộc nền/vật khác, nên số đếm không đủ để tự thêm/xóa vật.

P2 Thường đã có 17 Track, đủ gid; biên bản còn yêu cầu kiểm danh tính 7 Track bổ sung, biến thiên kích thước và nguồn Track. Giữ nguyên dữ liệu/ghi nhận của người phụ trách, không coi có đủ tệp là đã xong QC. Bản P2 Manh hiện có toàn Shape chưa gid; cần xuất bài tracking thật và giữ bản trước kiểm chéo. Không lấy tệp Shape hoặc bản P1 thay cho P2 còn thiếu để làm đủ hồ sơ.

## 4. Ba trường hợp và cách xử lý

1. **Nhầm lớp Truck/Car tại frame 3:** Thường xác định vật là Car; Quang đổi lớp ở bản làm việc P1 trước khóa và Track gid 4 ở P2. Bản gốc giữ nguyên; chênh lớp đã hết, hình học Car vẫn cần chốt.
2. **Cyclist gid 6 dài không thống nhất:** Khôi chọn dài 2,351 m. Khôi/Giang cập nhật theo frame 7; Quang áp dụng bộ 2,351 × 0,573 × 1,926 m cho toàn Track, giữ đáy. Đối chiếu lại frame 3 cho sai khác kích thước khoảng 0,078%; chưa dùng kết quả này để tự đóng nhận xét cao độ.
3. **Xe bị che tạm:** Car gid 3 ở frame 7 ban đầu chỉ có trong Khôi, phép đếm hộp cho 8–9 điểm thô. Sau rà camera/point cloud, Giang bổ sung keyframe với Occluded theo điều kiện che tạm trong guideline; biên hiện có cùng gid/lớp. Phần xử lý và số điểm do Giang xác nhận được lưu trong KIEM_CHEO.md, không dùng số đếm thô thay cho kiểm hình học.

Van còn khác chiều dài giữa các đoạn; Car gid 4 và các Pedestrian ở biên cũng cần nhóm chốt trực quan trước khi đóng QC.

## 5. Đóng góp, bằng chứng và phần còn lại

- Quang: P1 0–3, giữ gốc, thu/ghép P1 và tự kiểm; tạo 17 Track P2, điền gid, sửa Cyclist theo QC và cập nhật hồ sơ.
- Khôi: P1/P2 3–7, ghi quyết định bus/Cyclist, đối chiếu Quang/Giang, lưu kết quả và giữ gốc.
- Giang: P1/P2 7–11, sổ chung 18 ID, review Manh; đã xử lý phản hồi P2 Khôi, giữ kích thước trong giới hạn và cập nhật trường hợp xe che tạm.
- Manh: P1 11–16, sửa theo Giang trên task riêng, kiểm Thường và xuất bản QC; P2 tracking/gốc còn thiếu.
- Thường: P1/P2 16–24, 17 Track đủ gid, có gốc; có kết quả sàng lọc Quang, còn các nhận xét trực quan và tính nhất quán ID cần nhóm chốt.

Có đủ 5 báo cáo cá nhân trong `report/team/`; các báo cáo khác giữ nội dung do thành viên phụ trách, không tự xác nhận trải nghiệm hoặc đóng QC thay họ. Bằng chứng số liệu: [CSV P1 đầu](../qc/khac_biet_p1_lan_dau.csv), [CSV P1 mốc khóa](../qc/khac_biet_p1_hien_tai.csv), [đối chiếu Quang–Khôi mới](../qc/khoi_preview/RA_SOAT_P2_KHOI.md), [trạng thái hồ sơ P2](../qc/TRANG_THAI_P2.md).

Còn cần hoàn tất tracking P2 Manh và bản gốc còn thiếu, chốt QC Thường/nhóm, ghép và rà 25 frame, xử lý CSV biên, tự kiểm 0 lỗi và từng thành viên nộp link repo trên LMS. Báo cáo chưa xác nhận toàn nhóm hoàn tất hoặc nộp LMS thành công.
