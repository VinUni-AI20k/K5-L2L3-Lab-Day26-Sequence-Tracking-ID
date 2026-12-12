# Báo cáo nhóm — Day 26 — T12

**Trạng thái:** snapshot P1 đã khóa theo yêu cầu Quang tại commit `Phase 1`/tag `phase-1`, vẫn còn 24 chênh lệch QC; P2 chưa thực hiện, chưa phải báo cáo cuối. Các số liệu dưới lấy từ JSON và CSV hiện có; Manh và các thành viên xác nhận/bổ sung phần kết luận sau khi xử lý QC.

## 1. Thông tin nhóm

- Tên nhóm: T12, lớp/level L2, 5 thành viên.
- Repo: `K5-L2-DAY26-T12-SequenceTrackingID`.
- Thành viên, MSSV, khúc frame và vai trò: [TEAM.md](../../TEAM.md).

| STT | Thành viên | Khúc P1 | Shape trong tệp cá nhân | Bản gốc |
|---|---|---|---:|---|
| 1 | Nguyễn Viết Quang | 0–3 | 68 | Có |
| 2 | Lê Tuấn Khôi | 3–7 | 80 | Có |
| 3 | Nguyễn Trường Giang | 7–11 | 72 | Có |
| 4 | Phạm Đức Manh | 11–16 | 66 | Có |
| 5 | Bùi Thị Thường | 16–24 | 69 | Có |

Các tệp cá nhân có frame gối nên tổng Shape cá nhân không bằng số Shape bản ghép. Khi giữ frame gối cho người đứng trước, bản ghép hiện có **303 Shape, đủ frame 0–24**.

## 2. Quy trình phối hợp và hiệu chỉnh

- Chia khúc và kiểm chéo theo [PHOI_HOP.md](../../PHOI_HOP.md); giữ bản gốc cá nhân, sửa bản làm việc.
- Quang xác nhận đã kiểm chéo với Khôi; STT5 đã ghi review khúc Quang; Giang đã ghi review khúc Manh và các biên 7/11 trong [KIEM_CHEO.md](../../KIEM_CHEO.md).
- Đã ghi quyết định phối hợp và thay đổi lớp theo review tại [QUYET_DINH.md](../../QUYET_DINH.md).
- **Chưa có biên bản đồng thuận hiệu chỉnh frame 0/12 đầy đủ.** Khôi cần bổ sung quyết định thực tế; chưa khẳng định cả nhóm hoàn tất bước này.

## 3. Số liệu bất đồng trước và sau xử lý

| Phase | Số dòng lần ghép đầu | Số dòng hiện tại | Trạng thái |
|---|---:|---:|---|
| P1 | 25 | 24 | Đã sửa một khác biệt lớp theo review; khóa snapshot với 24 dòng còn mở |
| P2 | Chưa thực hiện | Chưa thực hiện | P1 đã khóa; chưa làm P2 |

P1 hiện còn 19 dòng lệch kích thước >15%, 4 dòng chỉ một bên gán vật và 1 dòng lệch hướng >15°. Phân bố theo frame gối: frame 3 còn 8 dòng, frame 7 có 5 dòng, frame 11 có 3 dòng, frame 16 có 8 dòng.

Nguồn số liệu: [CSV P1 lần đầu](../qc/khac_biet_p1_lan_dau.csv), [CSV P1 hiện tại](../qc/khac_biet_p1_hien_tai.csv). Đây là số dòng cảnh báo, không phải số vật sai đã được con người xác nhận.

## 4. Ba trường hợp cần đối chiếu

1. **Frame 3, x≈38.4/y≈3.7 m — khác lớp Truck/Car:** STT5 đã ghi review xác định Car. Đã áp dụng đổi lớp ở bản làm việc Quang theo đúng nhận xét; bản gốc giữ nguyên, cảnh báo khác lớp đã hết trong lần ghép lại.
2. **Frame 16 — Van có chiều dài không thống nhất:** biên bản Giang ghi chiều dài ở các tệp đang chênh đáng kể do vật chỉ thấy mặt sau. Nhóm chưa chốt kích thước chuẩn; cần camera, point cloud và frame thấy rõ để thống nhất rồi ghi quyết định.
3. **Frame 16 — Pedestrian lệch vị trí/hướng và Car có thể thiếu:** Giang đã ghi vị trí cụ thể và nhận xét trong biên bản; chủ khúc STT4/STT5 còn cần xác nhận, chỉnh trên CVAT và xuất lại. Chưa ghi nhận xử lý xong.

Các trường hợp trên là hiện trạng có bằng chứng; phần lý do chốt và kết quả cuối được bổ sung sau xác nhận của thành viên liên quan.

## 5. Tổng hợp đóng góp

- Quang: P1 đoạn 0–3, giữ bản gốc, nhận/kiểm chéo, thu đủ bài và ghép/tự kiểm nhóm.
- Khôi: P1 đoạn 3–7; giữ guideline/sổ quyết định theo phân công. Chờ hoàn thiện hồ sơ cá nhân và quyết định hiệu chỉnh.
- Giang: P1 đoạn 7–11; đã có báo cáo và review khúc STT4, đề nghị chốt chiều dài Van.
- Manh: P1 đoạn 11–16; giữ QC/báo cáo nhóm theo phân công. Các review đang mở cần được tổng hợp và xác nhận kết quả sửa.
- Thường: P1 đoạn 16–24; đã có báo cáo và review khúc Quang.

Chi tiết và trạng thái cuối của từng người theo [TEAM.md](../../TEAM.md), phiếu phân công và báo cáo cá nhân. Đã có đủ 5 tệp báo cáo cá nhân ở mức tiến độ; bản Khôi/Manh mới điền thông tin và số liệu từ repo, cần chủ nhân xác nhận/bổ sung đóng góp và tự đánh giá trước khi nộp cuối.

## 6. Việc cần hoàn tất và đề xuất quy trình

- Xử lý 24 chênh lệch biên và các nhận xét hình học/thuộc tính trong biên bản; rà đủ 25 frame trên CVAT.
- Bổ sung đồng thuận frame 0/12 và kích thước Van; ghi người xác nhận, frame/vật và lý do chốt.
- Xuất lại JSON sau sửa trước khi ghép lại; lưu CSV lần đầu và lần cuối riêng để tránh mất số liệu.
- P1 đã khóa theo yêu cầu; tiếp tục tracking/gán `gid`, ghép và kiểm P2; hoàn thiện báo cáo cá nhân, báo cáo nhóm và nộp LMS.
