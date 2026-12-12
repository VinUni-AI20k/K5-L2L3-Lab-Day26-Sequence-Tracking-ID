"""Tạo task P1/P2 từ backup theo quy trình bài lab."""

import argparse
import sys
from pathlib import Path

from cvat_common import MEMBERS, ROOT, add_connection_arguments, connect


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_connection_arguments(parser)
    parser.add_argument("--thanh-vien", type=int, choices=MEMBERS, required=True, help="STT trong TEAM.md")
    parser.add_argument("--phase", type=int, choices=(1, 2), default=1)
    parser.add_argument("--backup", type=Path, help="Phase 2: backup nhóm sau ghép Phase 1")
    args = parser.parse_args()

    if args.phase == 2 and args.backup is None:
        parser.error("Phase 2 cần --backup trỏ tới nhom_p1.zip đã ghép và kiểm tra")
    backup = args.backup or ROOT / "cvat" / "d26_nhom_backup.zip"
    if not backup.is_file():
        parser.error(f"Không tìm thấy backup: {backup}")
    name, frames = MEMBERS[args.thanh_vien]
    print(f"Thành viên {args.thanh_vien}: {name}, frame {frames}.")
    print("Task giữ đủ 25 frame; tự hiệu chỉnh frame 0 và 12, sau đó gán khúc được giao.")
    with connect(args) as client:
        task = client.tasks.create_from_backup(backup)
        print(f"Đã tạo task ID {task.id} từ backup.")
        try:
            task.update({"name": f"P{args.phase}"})
        except Exception:
            print(f"Không đổi được tên task ID {task.id}; đổi tên thủ công trên CVAT.", file=sys.stderr)
            raise
        print(f"Task P{args.phase}: {args.host.rstrip('/')}/tasks/{task.id}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"Lỗi: {exc}", file=sys.stderr)
        sys.exit(1)
