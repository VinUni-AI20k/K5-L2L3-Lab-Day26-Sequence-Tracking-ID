"""Các tiện ích chung cho script CVAT của nhóm T12."""

import getpass
import sys
from pathlib import Path

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, "reconfigure"):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace")

ROOT = Path(__file__).resolve().parent.parent
MEMBERS = {
    1: ("Nguyễn Viết Quang", "0–3"),
    2: ("Lê Tuấn Khôi", "3–7"),
    3: ("Nguyễn Trường Giang", "7–11"),
    4: ("Phạm Đức Manh", "11–16"),
    5: ("Bùi Thị Trường", "16–24"),
}


def add_connection_arguments(parser):
    parser.add_argument("--host", default="http://localhost:8080", help="Địa chỉ CVAT")
    parser.add_argument("--user", required=True, help="Tên đăng nhập CVAT")


def connect(args):
    try:
        from cvat_sdk import make_client
    except ImportError as exc:
        raise RuntimeError("Thiếu SDK: chạy python -m pip install cvat-sdk==2.81.0") from exc
    password = getpass.getpass("Mật khẩu CVAT: ")
    return make_client(args.host, credentials=(args.user, password))
