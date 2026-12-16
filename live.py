"""Explicitly launched local webcam motion preview. No recording or networking."""
import argparse
import time
import cv2

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--camera", type=int, default=0)
    args = parser.parse_args()
    cap = cv2.VideoCapture(args.camera)
    previous = None
    started = time.monotonic()
    count = 0
    try:
        if not cap.isOpened():
            raise RuntimeError("Camera unavailable")
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            gray = cv2.cvtColor(cv2.resize(frame, (160, 90)), cv2.COLOR_BGR2GRAY)
            motion = 0 if previous is None else cv2.absdiff(gray, previous).mean() / 255
            previous = gray
            count += 1
            fps = count / max(time.monotonic() - started, 0.001)
            cv2.putText(frame, f"LOCAL CAMERA | Motion {motion:.3f} | FPS {fps:.1f} | Q to stop", (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 1)
            cv2.imshow("LMI Live - local preview", frame)
            if cv2.waitKey(1) & 255 in (ord("q"), 27):
                break
            if cv2.getWindowProperty("LMI Live - local preview", cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
