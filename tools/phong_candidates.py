"""Summarize Day 26 model proposals for visual review, without uploading them."""

import argparse
import csv
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


def support(points, proposal):
    cx, cy, cz = proposal["position"]
    length, width, height = proposal["scale"]
    yaw = proposal["rotation"][2]
    delta = points[:, :3] - np.array([cx, cy, cz])
    along = math.cos(yaw) * delta[:, 0] + math.sin(yaw) * delta[:, 1]
    across = -math.sin(yaw) * delta[:, 0] + math.cos(yaw) * delta[:, 1]
    return int(np.count_nonzero(
        (abs(along) <= length / 2 + 0.1)
        & (abs(across) <= width / 2 + 0.1)
        & (abs(delta[:, 2]) <= height / 2 + 0.15)
    ))


def plot_review(points, rows, destination):
    """Top view only: x is forward, y is left; labels remain model proposals."""
    width = height = 1000
    scale = 18.0
    def pixel(x, y):
        return (int(width / 2 - y * scale), int(height - 100 - x * scale))

    canvas = Image.new("RGB", (width, height), "#121820")
    draw = ImageDraw.Draw(canvas)
    keep = (points[:, 0] >= -5) & (points[:, 0] <= 45) & (abs(points[:, 1]) <= 25)
    for x, y, z in points[keep][::5, :3]:
        color = "#33404a" if z < -0.5 else "#8ca6b4" if z < 1.0 else "#e0bd78"
        px, py = pixel(x, y)
        if 0 <= px < width and 0 <= py < height:
            draw.point((px, py), fill=color)
    draw.line([pixel(0, -25), pixel(0, 25)], fill="#ffffff", width=2)
    draw.text((10, 10), "TOP VIEW | x forward (up), y left (left) | proposals only", fill="white")

    selected = []
    for row in sorted(rows, key=lambda item: -float(item["score"])):
        if float(row["score"]) < 0.4 or float(row["x"]) <= 0:
            continue
        if any(math.hypot(float(row["x"]) - float(other["x"]),
                          float(row["y"]) - float(other["y"])) < 1.4
               for other in selected):
            continue
        selected.append(row)
    colors = {"car": "#47a3ff", "truck": "#47e396", "pedestrian": "#ffff55",
              "motorcycle": "#ff7777", "bicycle": "#ff7777", "bus": "#d88cff"}
    for index, row in enumerate(selected, 1):
        cx, cy = float(row["x"]), float(row["y"])
        length, breadth = float(row["length"]), float(row["width"])
        yaw = float(row["yaw_rad"])
        corners = []
        for along, across in ((-1, -1), (-1, 1), (1, 1), (1, -1)):
            dx, dy = along * length / 2, across * breadth / 2
            x = cx + math.cos(yaw) * dx - math.sin(yaw) * dy
            y = cy + math.sin(yaw) * dx + math.cos(yaw) * dy
            corners.append(pixel(x, y))
        color = colors.get(row["model_label"], "#dddddd")
        draw.line(corners + [corners[0]], fill=color, width=3)
        draw.text(pixel(cx, cy), f"{index}:{row['model_label']} {row['score']}", fill=color)
    canvas.save(destination)
    return len(selected)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent-root", type=Path, required=True)
    parser.add_argument("--preview", type=Path, required=True)
    args = parser.parse_args()
    sys.path.insert(0, str(args.agent_root.resolve()))
    from cvat_agent.pointcloud import read_binary_pcd

    preview = args.preview.resolve()
    rows = []
    for frame in range(16, 25):
        points = read_binary_pcd(preview / "pointclouds" / f"{frame:06d}.pcd")
        for origin in ("original", "rotated"):
            path = preview / f"predictions_{origin}" / f"{frame:06d}.json"
            for proposal in json.loads(path.read_text(encoding="utf-8")):
                score = float(proposal["score"])
                distance = math.hypot(*proposal["position"][:2])
                if score < 0.3:
                    continue
                count = support(points, proposal)
                if count < 10:
                    continue
                rows.append({
                    "frame": frame, "origin": origin, "model_label": proposal["label"],
                    "score": round(score, 3),
                    "distance_from_origin_m": round(distance, 2),
                    "points_in_model_box": count,
                    "x": round(proposal["position"][0], 2),
                    "y": round(proposal["position"][1], 2),
                    "z": round(proposal["position"][2], 2),
                    "length": round(proposal["scale"][0], 2),
                    "width": round(proposal["scale"][1], 2),
                    "height": round(proposal["scale"][2], 2),
                    "yaw_rad": round(proposal["rotation"][2], 3),
                })
    rows.sort(key=lambda row: (row["frame"], -row["score"]))
    destination = preview / "candidates_for_review.csv"
    with destination.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]) if rows else [])
        if rows:
            writer.writeheader()
            writer.writerows(rows)
    plot_counts = {}
    for frame in range(16, 25):
        points = read_binary_pcd(preview / "pointclouds" / f"{frame:06d}.pcd")
        plot_counts[frame] = plot_review(
            points, [row for row in rows if row["frame"] == frame],
            preview / f"review_top_{frame:06d}.png",
        )
    print(json.dumps({"candidates": len(rows), "by_frame": {
        frame: sum(row["frame"] == frame for row in rows) for frame in range(16, 25)
    }, "plotted": plot_counts, "review_csv": str(destination)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
