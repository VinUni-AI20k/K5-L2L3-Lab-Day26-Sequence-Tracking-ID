# Nộp bài

Bài có hai lần nộp.

## Phase 1: Google Form (trước phút 120)

Gửi **một tệp**: `annotations.json` trong bản Backup Task của Day26-P1, đổi tên thành mã học viên của bạn, ví dụ `MAHOCVIEN.json`. Link form do giảng viên gửi trên lớp. Cách làm ở [GUIDE](GUIDE.md), mục "Nộp Phase 1". Tên tệp có mã học viên chỉ dùng cho form, không đưa vào repo.

## Phase 2: fork công khai và LMS (trước phút 240)

Bạn nộp bằng cách đẩy bài lên **fork công khai của mình**, rồi dán link fork vào LMS.

### 1. Ba tệp cần nộp

```text
submission/
  tracks.json     annotations.json trong bản Backup Task của Day26-A-B
  review.csv      2 dòng qc
  REPORT.md       báo cáo của bạn
```

Cách lấy tệp JSON nằm ở [GUIDE](GUIDE.md), mục 8. Không dùng **Export task dataset**, vì bài chấm không đọc định dạng đó.

### 2. Commit và push lên fork

Mở terminal trong thư mục repo bạn đã clone từ fork. Trên Windows, mở thư mục đó trong File Explorer, gõ `powershell` vào thanh địa chỉ rồi nhấn Enter. Trên macOS, mở Terminal, gõ `cd ` có dấu cách, kéo thư mục vào cửa sổ rồi nhấn Return.

```sh
git remote -v
```

Dòng `origin` phải là fork trong tài khoản của bạn, không phải repo lớp. Repo công khai hiện email trong commit, nên hãy dùng địa chỉ noreply trong **Settings → Emails** của GitHub. Thay `TEN_TAI_KHOAN` và `DIA_CHI_NOREPLY`:

```sh
git config --local user.name "TEN_TAI_KHOAN"
git config --local user.email "DIA_CHI_NOREPLY"
git add -- submission
git status --short
```

Danh sách chỉ có các tệp trong `submission/`. Nếu có tệp ZIP hoặc tệp ngoài thư mục này, dừng lại và bỏ ra. Sau đó:

```sh
git commit -m "Nop bai Day 26"
git push
```

Nếu Git mở cửa sổ đăng nhập, dùng tài khoản sở hữu fork.

### 3. Kiểm tra và gửi link

1. Mở trang fork trên GitHub trong cửa sổ ẩn danh. Trang phải mở được và có đủ ba tệp trong `submission/`. `review.csv` có 2 dòng `qc`, `REPORT.md` đã điền.
2. Nộp link trang gốc của fork lên LMS trước hoặc tại phút 240.

### Nếu không dùng được Git

Trên trang fork, mở thư mục `submission`, chọn **Add file → Upload files**, kéo ba tệp vào rồi bấm **Commit changes**. Nếu vẫn không được, tải ba tệp lên LMS trong cùng hạn.
