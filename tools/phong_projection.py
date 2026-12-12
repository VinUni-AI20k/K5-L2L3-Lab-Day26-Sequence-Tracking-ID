"""Diagnostic approximate LiDAR-to-camera projection for Day 26 review.

The camera parameters are a visual hypothesis, not a calibration file. This
image must not be used as proof of a correctly fitted cuboid.
"""

import argparse
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent-root", type=Path, required=True)
    parser.add_argument("--preview", type=Path, required=True)
    parser.add_argument("--frame", type=int, default=16)
    parser.add_argument("--focal", type=float, default=721.0)
    parser.add_argument("--cx", type=float, default=609.0)
    parser.add_argument("--cy", type=float, default=172.0)
    args = parser.parse_args()
    sys.path.insert(0, str(args.agent_root.resolve()))
    from cvat_agent.pointcloud import read_binary_pcd

    preview = args.preview.resolve()
    points = read_binary_pcd(preview / "pointclouds" / f"{args.frame:06d}.pcd")
    points = points[(points[:, 0] > 2) & (points[:, 0] < 45)][::2]
    # Approximate KITTI Velodyne axes: x forward, y left, z up.
    depth = points[:, 0] - 0.27
    u = args.cx - args.focal * points[:, 1] / depth
    v = args.cy - args.focal * (points[:, 2] + 0.08) / depth
    canvas = Image.open(preview / "cameras" / f"{args.frame:06d}.jpg").convert("RGB")
    draw = ImageDraw.Draw(canvas, "RGBA")
    for px, py, distance in zip(u, v, depth):
        if 0 <= px < canvas.width and 0 <= py < canvas.height:
            color = (255, 80, 40, 140) if distance < 15 else (255, 230, 60, 130)
            draw.ellipse((px - 1, py - 1, px + 1, py + 1), fill=color)
    detections = json.loads((preview / "camera_detections.json").read_text(encoding="utf-8"))
    for index, item in enumerate(detections[f"{args.frame:06d}"], 1):
        left, top, right, bottom = item["xyxy"]
        draw.rectangle((left, top, right, bottom), outline=(0, 255, 100, 230), width=2)
        draw.text((left, top), f"{index} {item['label']}", fill=(0, 255, 100, 255))
        inside = (u >= left) & (u <= right) & (v >= top) & (v <= bottom)
        hist, edges = np.histogram(depth[inside], bins=np.arange(2, 46, 1))
        peaks = np.argsort(hist)[-3:][::-1]
        print(index, item["label"], "pixels", item["xyxy"], "points", int(inside.sum()),
              "depth_peaks", [(int(edges[i]), int(hist[i])) for i in peaks if hist[i] > 0])
    target = preview / f"projection_{args.frame:06d}.png"
    canvas.save(target)
    print(target)


if __name__ == "__main__":
    main()
