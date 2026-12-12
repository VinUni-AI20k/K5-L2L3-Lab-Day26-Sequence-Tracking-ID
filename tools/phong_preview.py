"""Create a read-only CenterPoint preview for Phong's Day 26 frames.

The output is local working data. This script does not change CVAT or produce
submission annotations. Predictions must be checked against camera and LiDAR.
"""

import argparse
import json
import subprocess
import sys
import zipfile
from pathlib import Path


FRAMES = range(16, 25)


def infer(agent_root, input_dir, output_dir, convention):
    checkpoint = agent_root / "models/centerpoint/centerpoint_voxel01_nuscenes.pth"
    if not checkpoint.is_file():
        raise FileNotFoundError(checkpoint)
    output_dir.mkdir(parents=True, exist_ok=True)
    command = [
        "docker", "run", "--rm", "--gpus", "all", "--shm-size=2g",
        "-v", f"{agent_root}:/work", "-e", "PYTHONPATH=/work:/opt/mmdetection3d",
        "autolabel-centerpoint:latest", "python", "-m", "cvat_agent.centerpoint_infer",
        "--input-dir", "/work/" + input_dir.relative_to(agent_root).as_posix(),
        "--output-dir", "/work/" + output_dir.relative_to(agent_root).as_posix(),
        "--checkpoint", "/work/" + checkpoint.relative_to(agent_root).as_posix(),
        "--output-convention", convention,
    ]
    subprocess.run(command, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--agent-root", type=Path, required=True)
    parser.add_argument("--backup", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--infer", action="store_true")
    args = parser.parse_args()

    sys.path.insert(0, str(args.agent_root.resolve()))
    from cvat_agent.pointcloud import write_centerpoint_bin

    output = args.output.resolve()
    clouds = output / "pointclouds"
    original_input = output / "model_input_original"
    rotated_input = output / "model_input_rotated"
    clouds.mkdir(parents=True, exist_ok=True)

    with zipfile.ZipFile(args.backup) as archive:
        for frame in FRAMES:
            name = f"data/pointcloud/{frame:06d}.pcd"
            destination = clouds / f"{frame:06d}.pcd"
            if not destination.exists():
                destination.write_bytes(archive.read(name))
            write_centerpoint_bin(destination, original_input / f"{frame:06d}.bin")
            write_centerpoint_bin(
                destination, rotated_input / f"{frame:06d}.bin",
                cvat_right_forward=True,
            )

    if args.infer:
        agent_root = args.agent_root.resolve()
        if not output.is_relative_to(agent_root):
            raise ValueError("Inference output must be inside --agent-root for Docker mounting")
        infer(agent_root, original_input, output / "predictions_original", "model")
        infer(agent_root, rotated_input, output / "predictions_rotated", "cvat_right_forward")

    summary = {
        "frames": list(FRAMES),
        "backup": str(args.backup.resolve()),
        "output": str(output),
        "inference_completed": args.infer,
        "method": "CenterPoint preview in two coordinate orientations; no CVAT upload",
    }
    (output / "preview_manifest.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == "__main__":
    main()
