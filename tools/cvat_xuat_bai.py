"""Xuất annotations.json từ backup task vào đúng thư mục nộp bài."""

import argparse
import json
import sys
import tempfile
import zipfile
from pathlib import Path

from cvat_common import MEMBERS, ROOT, add_connection_arguments, connect


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_connection_arguments(parser)
    parser.add_argument("--thanh-vien", type=int, choices=MEMBERS, required=True, help="STT trong TEAM.md")
    parser.add_argument("--phase", type=int, choices=(1, 2), required=True)
    parser.add_argument("--task-id", type=int, required=True, help="ID task trên CVAT")
    parser.add_argument("--cap-nhat", action="store_true", help="Ghi đè bản làm việc sau kiểm chéo; giữ nguyên goc/")
    args = parser.parse_args()
    directory = ROOT / "nop_bai" / f"p{args.phase}"
    working = directory / f"{args.thanh_vien}.json"
    original = directory / "goc" / f"{args.thanh_vien}.json"
    if args.cap_nhat:
        if not original.is_file():
            parser.error(f"Chưa có bản gốc {original}; không thể cập nhật")
    elif working.exists() or original.exists():
        parser.error("Tệp đã tồn tại. Để giữ bản gốc, chỉ dùng --cap-nhat sau khi đã xuất lần đầu.")

    print(f"Xuất bài của {MEMBERS[args.thanh_vien][0]} (frame {MEMBERS[args.thanh_vien][1]}).")
    with tempfile.TemporaryDirectory(prefix="cvat-t12-") as temp:
        backup = Path(temp) / "task.zip"
        with connect(args) as client:
            task = client.tasks.retrieve(args.task_id)
            print(f"Đang xuất task {task.id}: {task.name}")
            from cvat_sdk.core.proxies.types import Location
            task.download_backup(backup, location=Location.LOCAL)
        with zipfile.ZipFile(backup) as archive:
            matches = [item for item in archive.namelist() if item == "annotations.json"]
            if len(matches) != 1:
                raise ValueError("Backup không chứa đúng một annotations.json ở thư mục gốc")
            data = archive.read(matches[0])
        parsed = json.loads(data)
        if not isinstance(parsed, (dict, list)):
            raise ValueError("annotations.json không có định dạng JSON của CVAT")
        directory.mkdir(parents=True, exist_ok=True)
        if not args.cap_nhat:
            original.parent.mkdir(parents=True, exist_ok=True)
            with original.open("xb") as output:
                output.write(data)
        with working.open("wb" if args.cap_nhat else "xb") as output:
            output.write(data)
    print(f"Đã ghi {working}")
    print(f"Bản gốc {'giữ nguyên' if args.cap_nhat else 'đã lưu'}: {original}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        sys.exit(1)
