"""Xem trước/sửa kích thước P2 Quang theo đề xuất có gid rõ ràng từ Khôi.

Mặc định chỉ xem trước Cyclist gid=6. --apply mới ghi lên job P2 và xuất lại
bản làm việc. P1 và mọi tệp goc/ luôn giữ nguyên. Mật khẩu nhập kín trên máy.
"""

import argparse
import copy
import csv
import datetime
import getpass
import json
import math
import os
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path
from urllib.parse import urlsplit
import re

ROOT = Path(__file__).resolve().parent.parent
PROFILE = ROOT / "report/qc/khoi_review_p2.json"


def validate_profile(profile):
    if profile.get("member") != 1 or profile.get("input") != "nop_bai/p2/1.json" or profile.get("original") != "nop_bai/p2/goc/1.json":
        raise ValueError("Công cụ chỉ ghi bản làm việc P2 của Quang; không dùng profile trỏ tới P1/goc hoặc thành viên khác.")
    ids = [row["gid"] for row in profile["changes"]]
    if len(ids) != len(set(ids)):
        raise ValueError("Profile có gid trùng; chưa ghi dữ liệu.")


def load_document(path):
    raw = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    if isinstance(raw, list):
        if len(raw) != 1:
            raise ValueError("Cần annotation của đúng một job.")
        raw = raw[0]
    return raw


def label_name(track, labels=None):
    if "label" in track:
        return track["label"]
    return next(label["name"] for label in labels if int(label["id"]) == int(track["label_id"]))


def get_gid(track, labels=None):
    if labels is None:
        values = [str(a["value"]).strip() for a in track.get("attributes", []) if a.get("name") == "gid"]
    else:
        label = next(label for label in labels if int(label["id"]) == int(track["label_id"]))
        spec = next(int(a["id"]) for a in label["attributes"] if a["name"] == "gid")
        values = [str(a["value"]).strip() for a in track.get("attributes", []) if int(a["spec_id"]) == spec]
    if len(values) != 1 or not re.fullmatch(r"[1-9][0-9]*", values[0]):
        raise ValueError("Có Track thiếu hoặc sai gid; chưa sửa kích thước.")
    return values[0]


def indexed_tracks(document, labels=None):
    tracks = {}
    for track in document.get("tracks", []):
        gid = get_gid(track, labels)
        if gid in tracks:
            raise ValueError(f"gid={gid} bị trùng Track; cần đối chiếu trước.")
        tracks[gid] = track
    return tracks


def close_vector(a, b):
    return len(a) == len(b) and all(math.isclose(float(x), float(y), abs_tol=1e-6, rel_tol=0) for x, y in zip(a, b))


def edit_document(document, profile, gids, labels=None):
    """Chỉ đổi points[6:9] và z theo anchor đã chọn, trên mọi keyframe."""
    validate_profile(profile)
    if document.get("shapes") or len(document.get("tracks", [])) != 17:
        raise ValueError("Job phải có đúng 17 Track và 0 Shape như P2 của Quang.")
    result = copy.deepcopy(document)
    tracks = indexed_tracks(result, labels)
    if set(tracks) != set(map(str, range(1, 18))):
        raise ValueError("Bộ gid không khớp 1–17 của Quang.")
    rules = {row["gid"]: row for row in profile["changes"]}
    if not gids or len(set(gids)) != len(gids):
        raise ValueError("Danh sách gid phải có phần tử và không trùng.")
    changed = []
    for gid in gids:
        if gid not in rules:
            raise ValueError(f"gid={gid} chưa có đề xuất kích thước trong profile.")
        rule = rules[gid]
        dimensions = list(map(float, rule["dimensions"]))
        if len(dimensions) != 3 or not all(math.isfinite(v) and v > 0 for v in dimensions):
            raise ValueError(f"Kích thước gid={gid} phải là ba số dương hữu hạn.")
        anchor = rule.get("anchor", "bottom")
        if anchor not in ("bottom", "center"):
            raise ValueError("anchor phải là bottom hoặc center.")
        track = tracks[gid]
        if label_name(track, labels) != rule["label"]:
            raise ValueError(f"Lớp gid={gid} không khớp profile; chưa ghi dữ liệu.")
        for shape in track.get("shapes", []):
            points = list(shape["points"])
            if len(points) < 9 or not all(math.isfinite(float(v)) for v in points):
                raise ValueError(f"Points gid={gid} không hợp lệ.")
            if not (close_vector(points[6:9], rule["before_dimensions"]) or close_vector(points[6:9], dimensions)):
                raise ValueError(f"gid={gid}, frame={shape['frame']} đã có kích thước khác bản đối chiếu; cần rà lại, chưa ghi dữ liệu.")
            before = points[:]
            bottom = points[2] - points[8] / 2
            override = rule.get("bottom_z_by_frame", {}).get(str(shape["frame"]))
            if override is not None:
                bottom = float(override)
                if not math.isfinite(bottom):
                    raise ValueError("Giá trị đáy phải hữu hạn.")
                points[2] = bottom + dimensions[2] / 2
            elif not close_vector(points[6:9], dimensions) and anchor == "bottom":
                points[2] = bottom + dimensions[2] / 2
            points[6:9] = dimensions
            if not close_vector(before, points):
                shape["points"] = points
                changed.append({"gid": gid, "frame": shape["frame"], "outside": bool(shape.get("outside")),
                                "before": before[6:9], "after": dimensions,
                                "bottom_before": before[2] - before[8] / 2,
                                "bottom_after": points[2] - points[8] / 2})
    return result, changed


def canonical_document(document, labels=None):
    def clean(value, field=""):
        if isinstance(value, dict):
            return {key: clean(item, key) for key, item in value.items() if key not in ("id", "version")}
        if isinstance(value, list):
            items = [clean(item) for item in value]
            if field == "attributes":
                return sorted(items, key=lambda item: str(item.get("spec_id", item.get("name", ""))))
            if field == "shapes":
                return sorted(items, key=lambda item: item["frame"])
            return items
        if isinstance(value, float):
            return round(value, 8)
        return value
    result = clean(document)
    result["tracks"] = {gid: clean(track) for gid, track in indexed_tracks(document, labels).items()}
    return result


def preview(source, profile, gids, output_dir):
    proposal, edits = edit_document(source, profile, gids)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "quang_p2_de_xuat.json").write_text(json.dumps([proposal], ensure_ascii=False) + "\n", encoding="utf-8")
    with (output_dir / "quang_thay_doi_kich_thuoc.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["gid", "frame", "outside", "before", "after", "bottom_before", "bottom_after"])
        writer.writeheader()
        writer.writerows(edits)
    print(f"Xem trước gid={','.join(gids)}: {len(edits)} keyframe thay đổi, gồm cả keyframe Outside nếu có.")
    for gid in gids:
        rule = next(row for row in profile["changes"] if row["gid"] == gid)
        print(f"  gid={gid}: {rule['before_dimensions']} -> {rule['dimensions']}; anchor={rule.get('anchor', 'bottom')}")
    print(f"Bản xem trước: {output_dir / 'quang_p2_de_xuat.json'}")
    print("Anchor bottom giữ nguyên đáy hiện tại, không có nghĩa đã tìm đúng mặt đường.")
    return proposal, edits


def write_audit(source, profile, output_dir):
    tracks = indexed_tracks(source)
    comparison = []
    peer_path = ROOT / "nop_bai/p2/2.json"
    peers = indexed_tracks(load_document(peer_path)) if peer_path.exists() else {}
    for rule in profile["changes"]:
        track = tracks[rule["gid"]]
        key = next(s for s in track["shapes"] if s["frame"] == 3 and not s.get("outside"))
        current = key["points"][6:9]
        peer_key = next((s for s in peers.get(rule["gid"], {}).get("shapes", [])
                         if s["frame"] == 3 and not s.get("outside")), None)
        reference = peer_key["points"][6:9] if peer_key else rule["dimensions"]
        relative = [abs(a - b) / max(min(abs(a), abs(b)), 0.1) for a, b in zip(current, reference)]
        before = [abs(a - b) / max(min(abs(a), abs(b)), 0.1) for a, b in zip(rule["before_dimensions"], reference)]
        comparison.append({"gid": rule["gid"], "lop": label_name(track), "quang_truoc_sua": rule["before_dimensions"],
                           "quang_frame3": current, "khoi_frame3": reference,
                           "nguon_khoi": "nop_bai/p2/2.json" if peer_key else "bang_gui_trong_hoi_thoai",
                           "lech_truoc_sua_pct": round(100 * max(before), 3),
                           "lech_lon_nhat_pct": round(100 * max(relative), 3),
                           "qua_15pct": max(relative) > 0.15, "day_quang_frame3": key["points"][2] - current[2] / 2,
                           "day_khoi_frame3": peer_key["points"][2] - reference[2] / 2 if peer_key else rule.get("reported_khoi_bottom_frame3")})
    with (output_dir / "doi_chieu_quang_khoi_frame3.csv").open("w", encoding="utf-8-sig", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=list(comparison[0]))
        writer.writeheader()
        writer.writerows(comparison)
    text = "# Rà soát P2 theo bảng Khôi\n\n"
    if peers:
        q3 = {gid: track for gid, track in tracks.items() if any(s["frame"] == 3 and not s.get("outside") for s in track["shapes"])}
        k3 = {gid: track for gid, track in peers.items() if any(s["frame"] == 3 and not s.get("outside") for s in track["shapes"])}
        same = set(q3) == set(k3) and all(label_name(q3[gid]) == label_name(k3[gid]) for gid in q3)
        text += f"Đã có `p2/2.json`; đối chiếu trực tiếp frame 3: Quang {len(q3)} Track, Khôi {len(k3)} Track; bộ gid/lớp {'khớp' if same else 'cần rà'}. Kết quả JSON không thay thế xác nhận danh tính/hình học trên CVAT.\n\n"
    else:
        text += "Số liệu Quang đọc từ JSON hiện tại; phía Khôi lấy từ bảng gửi trong hội thoại, chưa có `p2/2.json` để độc lập xác nhận 17 cặp/ID.\n\n"
    text += "| gid | Quang hiện tại frame 3 | Khôi frame 3 | Lệch trước sửa (%) | Lệch hiện tại (%) |\n|---|---|---|---:|---:|\n"
    for row in comparison:
        a = " × ".join(f"{v:.3f}" for v in row["quang_frame3"])
        b = " × ".join(f"{v:.3f}" for v in row["khoi_frame3"])
        text += f"| {row['gid']} | {a} | {b} | {row['lech_truoc_sua_pct']:.3f} | {row['lech_lon_nhat_pct']:.3f} |\n"
    text += f"\nTrong 11 trường hợp Khôi báo: trước sửa có {sum(r['lech_truoc_sua_pct'] > 15 for r in comparison)} cặp vượt 15%; hiện còn {sum(r['qua_15pct'] for r in comparison)} cặp.\n"
    text += "\nTỷ lệ dùng cùng cách kiểm trong `ghep.py`: chênh tuyệt đối chia cho kích thước nhỏ hơn, xét riêng từng chiều.\n"
    text += "\n## Biến thiên kích thước trong bản Giang trên repo\n\n"
    text += "| gid | Lớp | Dao động dài/rộng/cao (m) | Vượt guideline |\n|---|---|---|---|\n"
    giang_path = ROOT / "nop_bai/p2/3.json"
    if giang_path.exists():
        for gid, track in indexed_tracks(load_document(giang_path)).items():
            keys = [s for s in track["shapes"] if not s.get("outside")]
            if not keys:
                continue
            spans = [max(s["points"][i] for s in keys) - min(s["points"][i] for s in keys) for i in (6, 7, 8)]
            allowed = (0.2, 0.2, 0) if track["label"] == "Pedestrian" else (0, 0, 0)
            bad = any(span > bound + 1e-6 for span, bound in zip(spans, allowed))
            text += f"| {gid} | {track['label']} | " + " / ".join(f"{v:.3f}" for v in spans) + f" | {'Có' if bad else 'Không'} |\n"
        gid12 = indexed_tracks(load_document(giang_path)).get("12")
        if gid12:
            key9 = next((s for s in gid12["shapes"] if s["frame"] == 9), None)
            text += f"\nGiang `gid=12`, keyframe 9: `occluded={bool(key9 and key9.get('occluded'))}`. Cờ đã có, chưa xác nhận che khuất chỉ từ cờ.\n"
        gid3 = indexed_tracks(load_document(giang_path)).get("3")
        if gid3:
            text += "\nCar `gid=3` của Giang bắt đầu ở frame " + str(min(s["frame"] for s in gid3["shapes"] if not s.get("outside"))) + "; xem phản hồi cập nhật của Giang trong biên bản về keyframe 7/Occluded và lịch sử phép đếm 8–9 điểm thô. Công cụ Quang không tự thêm/xóa box hoặc đổi cờ của Giang.\n"
    text += "\n## Đề xuất và phạm vi công cụ\n\n"
    text += "- Mặc định chỉ xem trước Cyclist `gid=6` theo bộ Khôi đã chọn: `2.351 × 0.573 × 1.926 m`, áp dụng cùng kích thước cho mọi keyframe để Track ổn định.\n"
    text += "- Anchor `bottom` giữ nguyên đáy mỗi keyframe khi đổi chiều cao; không tự tìm mặt đường. Muốn sửa đáy phải chốt `bottom_z_by_frame` trong profile từ Side view.\n"
    text += "- Car `gid=4`: đáy Quang ≈ −1.570 m, Khôi báo ≈ −1.751 m; chưa tự lấy đáy/kích thước Khôi làm chuẩn.\n"
    text += "- Các gid còn lại là đề xuất cần nhóm chốt; không tự co người xuống chiều cao khoảng 1.30 m để hết cảnh báo.\n"
    text += "- `--gids` chỉ rõ các gid muốn lấy bộ kích thước trong profile sau khi đã chốt. Công cụ không sửa P1, goc/, ID/lớp/hướng hoặc cờ Occluded/Outside.\n"
    (output_dir / "RA_SOAT_P2_KHOI.md").write_text(text, encoding="utf-8")


def render_plots(source, profile, output_dir):
    """Minh họa số liệu, không tự suy ra kích thước hay mặt đường."""
    task_cache_root = Path(tempfile.gettempdir()) / "day26-cvat-qc-plot-cache"
    task_cache_root.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault("MPLCONFIGDIR", str(task_cache_root / "matplotlib"))
    os.environ.setdefault("XDG_CACHE_HOME", str(task_cache_root / "xdg"))
    import numpy as np
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import Rectangle

    with zipfile.ZipFile(ROOT / "cvat/d26_nhom_backup.zip") as archive:
        raw = archive.read("data/pointcloud/000003.pcd")
    header, body = raw.split(b"DATA binary\n", 1)
    if b"FIELDS x y z intensity" not in header:
        raise ValueError("PCD không có layout x/y/z/intensity đã biết.")
    points = np.frombuffer(body, dtype="<f4").reshape(-1, 4)[:, :3]
    tracks = indexed_tracks(source)
    rules = {r["gid"]: r for r in profile["changes"]}
    fig, axes = plt.subplots(2, 3, figsize=(15, 8))
    for row, gid in enumerate(("4", "6")):
        track = tracks[gid]
        p = np.asarray(next(s["points"] for s in track["shapes"] if s["frame"] == 3 and not s.get("outside")))
        c, s = math.cos(p[5]), math.sin(p[5])
        delta = points[:, :2] - p[:2]
        u = delta[:, 0] * c + delta[:, 1] * s
        v = -delta[:, 0] * s + delta[:, 1] * c
        reference = rules[gid]["dimensions"]
        old_bottom = p[2] - p[8] / 2
        candidate_bottom = rules[gid].get("reported_khoi_bottom_frame3")
        if candidate_bottom is None:
            candidate_bottom = old_bottom
        length, width = max(p[6], reference[0]), max(p[7], reference[1])
        mask = (abs(u) < length / 2 + .6) & (abs(v) < width / 2 + .35) & (points[:, 2] > -2.4) & (points[:, 2] < 1.0)
        axes[row, 0].scatter(u[mask], v[mask], c=points[mask, 2], cmap="viridis", s=8)
        axes[row, 1].scatter(u[mask], points[mask, 2], c="0.35", s=8)
        axes[row, 2].scatter(v[mask], points[mask, 2], c="0.35", s=8)
        for dims, bottom, color, label in [(p[6:9], old_bottom, "tab:red", "Quang"), (reference, candidate_bottom, "tab:blue", "Khoi proposal")]:
            l, w, h = dims
            axes[row, 0].add_patch(Rectangle((-l / 2, -w / 2), l, w, fill=False, edgecolor=color, linewidth=1.7, label=label))
            axes[row, 1].add_patch(Rectangle((-l / 2, bottom), l, h, fill=False, edgecolor=color, linewidth=1.7))
            axes[row, 2].add_patch(Rectangle((-w / 2, bottom), w, h, fill=False, edgecolor=color, linewidth=1.7))
        for col, title in enumerate(("Top / local u,v", "Side / local u,z", "Front / local v,z")):
            axes[row, col].set_title(f"Frame 3 / gid {gid} / {title}")
            axes[row, col].set_aspect("equal", adjustable="box")
            axes[row, col].grid(alpha=.25)
            axes[row, col].set_xlabel("meters")
        axes[row, 0].legend(fontsize=8)
    fig.suptitle("Red: Quang; blue: proposed dimensions at Quang XY/yaw. Car bottom from Khoi message; cyclist bottom kept.")
    fig.text(.5, .01, "Raw LiDAR points may include ground/other objects. This comparison does not determine ground truth. Source: lab KITTI backup / data/NOTICE.md.", ha="center", fontsize=8)
    fig.tight_layout(rect=(0, .035, 1, .95))
    target = output_dir / "so_sanh_frame3.png"
    fig.savefig(target, dpi=140)
    plt.close(fig)
    print(f"Hình đối chiếu: {target}")


def protected_files():
    return {path: path.read_bytes() for base in (ROOT / "nop_bai/p1", ROOT / "nop_bai/p2/goc")
            for path in base.rglob("*") if path.is_file()}


def export_working(task, expected, profile, labels):
    validate_profile(profile)
    from cvat_sdk.core.proxies.types import Location
    with tempfile.TemporaryDirectory(prefix="day26-khoi-qc-") as temp:
        backup = Path(temp) / "p2.zip"
        task.download_backup(backup, location=Location.LOCAL)
        with zipfile.ZipFile(backup) as archive:
            payload = archive.read("annotations.json")
        raw = json.loads(payload)
        if not isinstance(raw, list) or len(raw) != 1:
            raise ValueError("Đã cập nhật job nhưng backup không phải một job; chưa ghi tệp nộp.")
        exported = indexed_tracks(raw[0])
        if set(exported) != set(expected):
            raise ValueError("Backup có bộ gid khác sau sửa; chưa ghi tệp nộp.")
        for gid, track in exported.items():
            after = expected[gid]
            if track["label"] != label_name(after, labels):
                raise ValueError("Backup sai lớp so với dữ liệu đã kiểm tra; chưa ghi tệp nộp.")
            saved_keys = {s["frame"]: s for s in track["shapes"]}
            expected_keys = {s["frame"]: s for s in after["shapes"]}
            if set(saved_keys) != set(expected_keys):
                raise ValueError("Backup có keyframe khác sau sửa; chưa ghi tệp nộp.")
            for frame, shape in saved_keys.items():
                other = expected_keys[frame]
                if not close_vector(shape["points"], other["points"]) or any(
                    bool(shape.get(key)) != bool(other.get(key)) for key in ("outside", "occluded")
                ):
                    raise ValueError("Backup không khớp hình học/trạng thái đã kiểm tra; chưa ghi tệp nộp.")
        stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
        output = ROOT / f"Quang_P2_sua_khoi_{stamp}.zip"
        shutil.copyfile(backup, output)
        (ROOT / profile["input"]).write_bytes(payload)
        print(f"Đã xuất backup: {output}")
        print(f"Đã cập nhật bản làm việc: {ROOT / profile['input']}; goc/ giữ nguyên.")


def apply_online(args, profile, gids):
    from cvat_sdk import make_client
    from cvat_sdk.api_client import models
    parts = urlsplit(args.job_url or profile["job_url"])
    match = re.fullmatch(r"/tasks/(\d+)/jobs/(\d+)/?", parts.path)
    if parts.scheme not in ("http", "https") or not parts.hostname or parts.username or parts.password or not match:
        raise ValueError("URL job không hợp lệ.")
    task_id, job_id = map(int, match.groups())
    if not (ROOT / profile["original"]).is_file():
        raise ValueError("Cần giữ bản gốc P2 trước khi sửa theo kiểm chéo.")
    protected = protected_files()
    username = args.user or input("Tên đăng nhập CVAT: ").strip()
    print(f"Lưu Ctrl+S trên CVAT trước khi tiếp tục. Target: task {task_id}, job {job_id}; gid={','.join(gids)}.")
    password = getpass.getpass("Mật khẩu CVAT (không hiển thị/không lưu): ")
    with make_client(f"{parts.scheme}://{parts.netloc}", credentials=(username, password)) as client:
        job = client.jobs.retrieve(job_id)
        task = client.tasks.retrieve(task_id)
        if int(job.task_id) != task_id or "p2" not in task.name.lower():
            raise ValueError("Không đúng task P2; chưa ghi dữ liệu.")
        before = job.get_annotations().to_dict()
        labels = [label.to_dict() for label in job.get_labels()]
        expected, edits = edit_document(before, profile, gids, labels)
        old_tracks, new_tracks = indexed_tracks(before, labels), indexed_tracks(expected, labels)
        changed = [new_tracks[gid] for gid in gids if new_tracks[gid] != old_tracks[gid]]
        print(f"{len(changed)} Track, {len(edits)} keyframe sẽ cập nhật; ID/lớp/hướng/trạng thái giữ nguyên.")
        if changed:
            if job.get_annotations().to_dict() != before:
                raise ValueError("Job vừa thay đổi từ phiên khác; chưa ghi dữ liệu, hãy chạy lại.")
            stamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S_%f")
            audit = ROOT / "report/qc" / f"cvat_job_{job_id}_truoc_size_{stamp}.json"
            audit.parent.mkdir(parents=True, exist_ok=True)
            audit.write_text(json.dumps(before, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            job.update_annotations(models.PatchedLabeledDataRequest(version=before.get("version", 0), tracks=changed))
        after = job.get_annotations().to_dict()
        if canonical_document(after, labels) != canonical_document(expected, labels):
            raise RuntimeError("Đã gửi cập nhật nhưng kiểm tra lại chưa khớp; chưa xuất bản làm việc.")
        export_working(task, indexed_tracks(after, labels), profile, labels)
    if protected_files() != protected:
        raise RuntimeError("Tệp P1/goc đã thay đổi từ phiên khác; cần đối chiếu trước khi tiếp tục.")
    print("Đã kiểm tra lại; P1 và toàn bộ goc/ giữ nguyên. Tải lại trang CVAT để thấy sửa đổi.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profile", type=Path, default=PROFILE)
    parser.add_argument("--gids", help="gid đã chọn từ profile, ngăn cách bằng dấu phẩy; mặc định chỉ 6")
    parser.add_argument("--job-url", help="Mặc định task/job 15 của Quang trong profile")
    parser.add_argument("--user", help="Tên tài khoản CVAT; mật khẩu nhập kín")
    parser.add_argument("--plots", action="store_true", help="Xuất hình Top/Side/Front frame 3 cho gid 4 và 6")
    parser.add_argument("--apply", action="store_true", help="Áp dụng các gid đã chọn lên CVAT và xuất lại working, không sửa goc")
    args = parser.parse_args()
    profile = json.loads(args.profile.read_text(encoding="utf-8"))
    validate_profile(profile)
    gids = [value.strip() for value in args.gids.split(",")] if args.gids else profile["default_gids"]
    source = load_document(ROOT / profile["input"])
    output_dir = ROOT / "report/qc/khoi_preview"
    preview(source, profile, gids, output_dir)
    write_audit(source, profile, output_dir)
    if args.plots:
        render_plots(source, profile, output_dir)
    if args.apply:
        apply_online(args, profile, gids)
    else:
        print("Chưa ghi CVAT hay tệp nộp. Rà camera/point cloud và profile trước khi dùng --apply.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nĐã dừng.", file=sys.stderr)
        sys.exit(130)
    except Exception as exc:
        status = getattr(exc, "status", None)
        message = f"CVAT trả HTTP {status}; kiểm tra đăng nhập và quyền trên job." if status else str(exc)
        print(f"Lỗi: {message}", file=sys.stderr)
        sys.exit(1)
