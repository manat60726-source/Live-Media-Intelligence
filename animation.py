"""Local full-frame motion metrics; no uploads or external API."""
from pathlib import Path
import math
import cv2
import numpy as np


def analyze_frames(path, max_frames=18000):
    if type(max_frames) is not int or not 1 <= max_frames <= 18000:
        raise ValueError("Invalid frame limit")
    path = Path(path).resolve(strict=True)
    if not path.is_file() or path.suffix.lower() not in {'.mp4', '.mov', '.avi', '.mkv', '.webm'}:
        raise ValueError("Expected a local video file")
    cap = cv2.VideoCapture(str(path))
    rows = []
    prev = None
    try:
        if not cap.isOpened():
            raise ValueError("Unreadable video")
        fps = float(cap.get(cv2.CAP_PROP_FPS))
        fps = fps if math.isfinite(fps) and fps > 0 else None
        while len(rows) < max_frames:
            ok, frame = cap.read()
            if not ok:
                break
            gray = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (320,180), interpolation=cv2.INTER_AREA)
            motion = None if prev is None else float(np.mean(cv2.absdiff(gray,prev)) / 255)
            raw = float(cap.get(cv2.CAP_PROP_POS_MSEC))
            timestamp = raw if math.isfinite(raw) and raw >= 0 and (not rows or rows[-1]['timestamp_ms'] is None or raw > rows[-1]['timestamp_ms']) else None
            source = 'decoder'
            if timestamp is None:
                source = 'nominal_fps' if fps else 'unknown'
                timestamp = len(rows)*1000/fps if fps else None
                if rows and rows[-1]['timestamp_ms'] is not None and timestamp is not None:
                    timestamp = max(timestamp, rows[-1]['timestamp_ms']+1000/fps)
            rows.append({'frame':len(rows),'timestamp_ms':timestamp,'timestamp_source':source,'motion':motion})
            prev = gray
        if not rows:
            raise ValueError("No decoded frames")
        return {'nominal_fps':fps,'decoded_frames':len(rows),'limit_reached':len(rows)==max_frames,'frames':rows,'semantic_analysis':False}
    finally:
        cap.release()
