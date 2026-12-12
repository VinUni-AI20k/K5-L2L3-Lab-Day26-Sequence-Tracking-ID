"""Build explicitly automatic, partial CVAT shapes for a separate review task."""

import argparse
import csv
import json
import math
from pathlib import Path


LABELS = {"car": "Car", "truck": "Truck", "pedestrian": "Pedestrian"}
SCORES = {"car": 0.50, "truck": 0.50, "pedestrian": 0.50}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidates", type=Path, required=True)
    parser.add_argument("--label-ids", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    ids = json.loads(args.label_ids.read_text(encoding="utf-8"))
    with args.candidates.open(encoding="utf-8-sig", newline="") as handle:
        candidates = list(csv.DictReader(handle))
    shapes = []
    for frame in range(16, 25):
        selected = []
        proposals = sorted(
            (item for item in candidates if int(item["frame"]) == frame),
            key=lambda item: -float(item["score"]),
        )
        for item in proposals:
            label = item["model_label"]
            if label not in LABELS or float(item["score"]) < SCORES[label]:
                continue
            if float(item["x"]) <= 0 or int(item["points_in_model_box"]) < 20:
                continue
            if any(math.hypot(float(item["x"]) - float(other["x"]),
                              float(item["y"]) - float(other["y"])) < 1.4
                   for other in selected):
                continue
            selected.append(item)
        for item in selected:
            points = [float(item[key]) for key in (
                "x", "y", "z", "yaw_rad", "length", "width", "height"
            )]
            cvat_points = points[:3] + [0.0, 0.0, points[3]] + points[4:] + [0.0] * 7
            shapes.append({
                "type": "cuboid", "frame": frame,
                "label_id": ids[LABELS[item["model_label"]]],
                "points": cvat_points, "group": 0, "source": "auto",
                "occluded": False, "z_order": 0, "rotation": 0,
                "attributes": [],
            })
    payload = {"version": 0, "tags": [], "shapes": shapes, "tracks": [], "intervals": []}
    args.output.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps({"preview_shapes": len(shapes), "frames": {
        frame: sum(shape["frame"] == frame for shape in shapes) for frame in range(16, 25)
    }, "output": str(args.output)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
