"""Run 2D camera detections for Day 26 review; do not upload annotations."""

import argparse
import json
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", type=Path, required=True)
    parser.add_argument("--images", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    from ultralytics import YOLO

    model = YOLO(str(args.model))
    output = {}
    for image in sorted(args.images.glob("*.jpg")):
        prediction = model.predict(str(image), imgsz=800, conf=0.2, device="cpu", verbose=False)[0]
        output[image.stem] = [
            {
                "label": model.names[int(box.cls)],
                "score": round(float(box.conf), 3),
                "xyxy": [round(float(value), 1) for value in box.xyxy[0]],
            }
            for box in prediction.boxes
            if model.names[int(box.cls)] in {"person", "car", "truck", "bus", "motorcycle", "bicycle"}
        ]
        print(f"frame {image.stem}: {len(output[image.stem])} camera detections", flush=True)
    args.output.write_text(json.dumps(output, ensure_ascii=False, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
