"""Local full-frame motion metrics; no uploads or external API."""
import cv2
import numpy as np

def analyze_frames(path, max_frames=18000):
    if not 1 <= max_frames <= 18000:
        raise ValueError("Invalid frame limit")
    cap = cv2.VideoCapture(str(path))
    rows = []
    prev = None
    try:
        if not cap.isOpened():
            raise ValueError("Unreadable video")
        fps = float(cap.get(cv2.CAP_PROP_FPS))
        while len(rows) < max_frames:
            ok, frame = cap.read()
            if not ok:
                break
            gray = cv2.resize(cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY), (320,180), interpolation=cv2.INTER_AREA)
            motion = None if prev is None else float(np.mean(cv2.absdiff(gray,prev)) / 255)
            rows.append({"frame":len(rows),"timestamp_ms":float(cap.get(cv2.CAP_PROP_POS_MSEC)), "motion":motion})
            prev = gray
        if not rows:
            raise ValueError("No decoded frames")
        return {"nominal_fps":fps,"decoded_frames":len(rows),"limit_reached":len(rows)==max_frames,"frames":rows,"semantic_analysis":False}
    finally:
        cap.release()
