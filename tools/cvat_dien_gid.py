"""Điền gid P2 của Quang theo bảng đã đối chiếu; giữ nguyên hình học và P1.

Chạy: python3 tools/cvat_dien_gid.py --apply
Nhập URL job P2, tên tài khoản và mật khẩu khi được hỏi. Mật khẩu không lưu ra tệp.
Không có --apply thì chỉ xem trước thay đổi.
"""

import argparse
import copy
import datetime
import getpass
import json
import re
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
MAPPING = ROOT / "report/qc/quang_p2_gid_map.json"


def frame0_key(track):
    shapes = [s for s in track.get("shapes", []) if s["frame"] == 0 and not s.get("outside")]
    if len(shapes) != 1:
        raise ValueError("Mỗi Track phải có đúng một khối đang hiện tại frame 0.")
    return tuple(round(float(v), 6) for v in shapes[0]["points"])


def geometry(annotations):
    return {
        frame0_key(t): [
            {k: s.get(k) for k in ("frame", "points", "outside", "occluded", "rotation", "z_order")}
            for s in t.get("shapes", [])
        ]
        for t in annotations.get("tracks", [])
    }


def build_updates(annotations, labels, mapping):
    """Khớp theo hình học frame 0, không dựa vào thứ tự/ID CVAT."""
    if annotations.get("shapes") or len(annotations.get("tracks", [])) != 17:
        raise ValueError("Job không có đúng 17 Track và 0 Shape như bản Quang đã đối chiếu.")
    if len(mapping["tracks"]) != 17 or {r["gid"] for r in mapping["tracks"]} != set(map(str, range(1, 18))):
        raise ValueError("Bảng đối chiếu không đủ 17 gid duy nhất.")
    by_id = {int(label["id"]): label for label in labels}
    by_name = {label["name"]: label for label in labels}
    current = {frame0_key(track): track for track in annotations["tracks"]}
    if len(current) != 17:
        raise ValueError("Có Track trùng hình học frame 0; cần đối chiếu lại trước khi sửa ID.")
    updates, summary = [], []
    for row in mapping["tracks"]:
        key = tuple(round(float(v), 6) for v in row["frame0_points"])
        if key not in current:
            raise ValueError(f"Không khớp Track cần gid={row['gid']}; có thể hình học đã đổi. Chưa ghi dữ liệu.")
        before = current[key]
        old_label = by_id[int(before["label_id"])]
        if old_label["name"] not in (row["old_label"], row["label"]):
            raise ValueError(f"Lớp Track gid={row['gid']} khác bảng đã duyệt; chưa ghi dữ liệu.")
        new_label = by_name[row["label"]]
        old_specs = {int(a["id"]): a["name"] for a in old_label["attributes"]}
        new_specs = {a["name"]: int(a["id"]) for a in new_label["attributes"]}
        if "gid" not in new_specs:
            raise ValueError(f"Lớp {row['label']} thiếu thuộc tính gid.")
        after = copy.deepcopy(before)

        def remap(attributes):
            result = []
            for attribute in attributes:
                name = old_specs[int(attribute["spec_id"])]
                if name not in new_specs:
                    raise ValueError(f"Không bảo toàn được thuộc tính {name} khi đổi lớp.")
                item = dict(attribute, spec_id=new_specs[name])
                result.append(item)
            return result

        after["label_id"] = int(new_label["id"])
        after["attributes"] = remap(after.get("attributes", []))
        after["attributes"] = [a for a in after["attributes"] if int(a["spec_id"]) != new_specs["gid"]]
        after["attributes"].append({"spec_id": new_specs["gid"], "value": row["gid"]})
        for shape in after.get("shapes", []):
            shape["attributes"] = remap(shape.get("attributes", []))
        old_gid = next(
            (str(a["value"]) for a in before.get("attributes", []) if old_specs[int(a["spec_id"])] == "gid"),
            "",
        )
        summary.append((before["id"], old_label["name"], old_gid, row["label"], row["gid"]))
        if after != before:
            updates.append(after)
    return updates, summary


def export_result(client, task, mapping):
    from cvat_sdk.core.proxies.types import Location

    with tempfile.TemporaryDirectory(prefix="day26-p2-gid-") as temp:
        backup = Path(temp) / "p2.zip"
        print("Đang xuất backup P2 sau khi kiểm tra lại ID...")
        task.download_backup(backup, location=Location.LOCAL)
        with zipfile.ZipFile(backup) as archive:
            payload = archive.read("annotations.json")
        raw = json.loads(payload)
        docs = raw if isinstance(raw, list) else [raw]
        if len(docs) != 1 or len(docs[0].get("tracks", [])) != 17:
            raise ValueError("Job đã được xử lý nhưng backup không đúng cấu trúc một job/17 Track; chưa ghi tệp nộp.")
        expected = {tuple(round(float(v), 6) for v in r["frame0_points"]): r for r in mapping["tracks"]}
        for track in docs[0]["tracks"]:
            row = expected[frame0_key(track)]
            gid = next((str(a["value"]) for a in track["attributes"] if a.get("name") == "gid"), "")
            if gid != row["gid"] or track["label"] != row["label"]:
                raise ValueError("Backup chưa khớp bảng ID đã duyệt; chưa ghi tệp nộp.")
        output = ROOT / "Quang_P2_co_gid.zip"
        if output.exists():
            stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            output = ROOT / f"Quang_P2_co_gid_{stamp}.zip"
        shutil.copyfile(backup, output)
        working = ROOT / "nop_bai/p2/1.json"
        working.parent.mkdir(parents=True, exist_ok=True)
        working.write_bytes(payload)
        original = ROOT / "nop_bai/p2/goc/1.json"
        if not original.exists():
            original.parent.mkdir(parents=True, exist_ok=True)
            with original.open("xb") as file:
                file.write(payload)
            print(f"Đã giữ bản gốc P2: {original}")
        else:
            print(f"Bản gốc P2 đã có, giữ nguyên: {original}")
        print(f"Backup mới: {output}")
        print(f"JSON P2: {working}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--job-url", help="URL job P2 đang mở trên CVAT")
    parser.add_argument("--user", help="Tên đăng nhập CVAT")
    parser.add_argument("--apply", action="store_true", help="Áp dụng gid/lớp đã đối chiếu và xuất backup")
    args = parser.parse_args()
    if args.apply:
        print("Trước khi tiếp tục, lưu job đang mở bằng Ctrl+S; sau khi sửa xong hãy tải lại trang CVAT.")
    job_url = args.job_url or input("URL job P2: ").strip()
    parts = urlsplit(job_url)
    match = re.fullmatch(r"/tasks/(\d+)/jobs/(\d+)/?", parts.path)
    if parts.scheme not in ("http", "https") or not parts.hostname or parts.username or parts.password or not match:
        parser.error("URL phải có dạng http://localhost:8080/tasks/123/jobs/456")
    task_id, job_id = map(int, match.groups())
    host = f"{parts.scheme}://{parts.netloc}"
    username = args.user or input("Tên đăng nhập CVAT: ").strip()
    print(f"Kết nối: {host}; task {task_id}, job {job_id}.")
    password = getpass.getpass("Mật khẩu CVAT (không hiển thị/không lưu): ")
    mapping = json.loads(MAPPING.read_text(encoding="utf-8"))
    from cvat_sdk import make_client
    from cvat_sdk.api_client import models

    with make_client(host, credentials=(username, password)) as client:
        job = client.jobs.retrieve(job_id)
        if int(job.task_id) != task_id:
            raise ValueError("Task trong URL không khớp job; chưa ghi dữ liệu.")
        task = client.tasks.retrieve(task_id)
        if "p2" not in task.name.lower():
            raise ValueError("Tên task phải chứa P2 để tránh sửa task P1. Chưa ghi dữ liệu.")
        before = job.get_annotations().to_dict()
        labels = [label.to_dict() for label in job.get_labels()]
        updates, summary = build_updates(before, labels, mapping)
        print(f"Task: {task.name}; {len(updates)} Track cần cập nhật.")
        for ident, old_label, old_gid, label, gid in summary:
            print(f"  CVAT ID {ident}: {old_label}, gid={old_gid or '(trống)'} -> {label}, gid={gid}")
        if not args.apply:
            print("Đang xem trước; thêm --apply để áp dụng. Chưa sửa CVAT.")
            return
        if updates:
            latest = job.get_annotations().to_dict()
            if latest != before:
                raise ValueError("Annotation vừa thay đổi từ phiên khác; chưa áp dụng, hãy chạy lại.")
            stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            audit = ROOT / "report/qc" / f"cvat_job_{job_id}_truoc_gid_{stamp}.json"
            audit.parent.mkdir(parents=True, exist_ok=True)
            audit.write_text(json.dumps(before, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            job.update_annotations(models.PatchedLabeledDataRequest(version=before.get("version", 0), tracks=updates))
        after = job.get_annotations().to_dict()
        pending, _ = build_updates(after, labels, mapping)
        if pending or geometry(after) != geometry(before):
            raise RuntimeError("Đã gửi cập nhật nhưng kiểm tra lại chưa khớp; xem bản audit trước sửa.")
        print("Đã kiểm tra lại: 17 gid đúng bảng, lớp khớp, hình học giữ nguyên.")
        export_result(client, task, mapping)
        print("Tải lại trang CVAT để thấy ID mới trước khi tiếp tục thao tác.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nĐã dừng.", file=sys.stderr)
        sys.exit(130)
    except Exception as exc:
        # ApiException có thể chứa response headers/cookies; không in chúng.
        status = getattr(exc, "status", None)
        message = f"CVAT trả HTTP {status}; kiểm tra đăng nhập và quyền trên job." if status else str(exc)
        print(f"Lỗi: {message}", file=sys.stderr)
        sys.exit(1)
