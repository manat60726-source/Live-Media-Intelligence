"""Local media evidence extraction; no network or model calls."""
import argparse
import json
import math
import subprocess
from pathlib import Path

import cv2
import numpy as np


def select_frame(elapsed, change, interval=1.0, threshold=0.12):
    return elapsed >= interval or (elapsed >= 0.1 and change >= threshold)


def visual_report(path, max_seconds=120):
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        cap.release()
        raise ValueError("Cannot open video")
    fps = cap.get(cv2.CAP_PROP_FPS)
    if not math.isfinite(fps) or fps <= 0:
        cap.release()
        raise ValueError("Invalid frame rate")
    previous = None
    last = -1.0
    rows = []
    metrics = []
    i = 0
    try:
        while i < math.ceil(max_seconds * fps):
            ok, frame = cap.read()
            if not ok:
                break
            t = i / fps
            gray = cv2.cvtColor(cv2.resize(frame, (160, 90)), cv2.COLOR_BGR2GRAY)
            change = 0.0 if previous is None else float(cv2.absdiff(gray, previous).mean() / 255)
            row = {"seconds": round(t, 4), "frame": i, "change": round(change, 5), "near_repeat": previous is not None and change < 0.002}
            metrics.append(row)
            if previous is None or select_frame(t-last, change):
                rows.append(row)
                last = t
            previous = gray
            i += 1
    finally:
        cap.release()
    return {"fps": fps, "timestamp_basis": "nominal fps; variable-rate media may drift", "frames_read": i, "selected": rows, "frame_metrics": metrics}


def audio_report(path, max_seconds=120):
    command = ["ffmpeg", "-nostdin", "-v", "error", "-protocol_whitelist", "file,pipe", "-i", str(path), "-t", str(max_seconds), "-vn", "-ac", "1", "-ar", "16000", "-f", "s16le", "pipe:1"]
    result = subprocess.run(command, capture_output=True, timeout=180, check=False)
    if result.returncode:
        return {"status": "unavailable"}
    samples = np.frombuffer(result.stdout, dtype="<i2").astype(np.float32) / 32768
    rows = []
    for start in range(0, len(samples), 1600):
        window = samples[start:start+1600]
        rows.append({"seconds": start/16000, "rms": round(float(np.sqrt(np.mean(window**2))), 6), "peak": round(float(np.max(np.abs(window))), 6)})
    return {"status": "ok", "sample_rate": 16000, "windows": rows}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("media", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--max-seconds", type=int, default=120, choices=range(1, 601), metavar="1..600")
    args = parser.parse_args()
    source = args.media.resolve(strict=True)
    if not source.is_file() or source.suffix.lower() not in {".mp4", ".mov", ".mkv", ".avi", ".webm"}:
        parser.error("Provide a supported local video file")
    if args.output.resolve() == source:
        parser.error("Output must differ from input")
    report = {"schema_version": 2, "visual": visual_report(source, args.max_seconds), "audio": audio_report(source, args.max_seconds)}
    with args.output.open("x", encoding="utf-8") as out:
        json.dump(report, out, indent=2, allow_nan=False)


if __name__ == "__main__":
    main()
