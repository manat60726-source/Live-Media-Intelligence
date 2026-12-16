import tkinter as tk
from tkinter import filedialog, ttk
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import json
from lmi import visual_report, audio_report

def main():
    root = tk.Tk()
    root.title("LMI Studio")
    root.geometry("600x320")
    pool = ThreadPoolExecutor(max_workers=1)
    status = tk.StringVar(value="Choose a local video.")
    report = None
    ttk.Label(root, text="Live Media Intelligence", font=("TkDefaultFont", 18)).pack(pady=16)
    ttk.Label(root, textvariable=status, wraplength=550).pack(pady=12)
    def save():
        path = filedialog.asksaveasfilename(defaultextension=".json")
        if path and report is not None:
            try:
                with Path(path).open("x", encoding="utf-8") as f:
                    json.dump(report, f, indent=2, allow_nan=False)
                status.set("Report saved.")
            except OSError as exc:
                status.set(str(exc))
    def analyze(path):
        return {"visual": visual_report(path), "audio": audio_report(path)}
    def choose():
        nonlocal report
        path = filedialog.askopenfilename(filetypes=[("Video", "*.mp4 *.mov *.mkv *.avi *.webm")])
        if not path:
            return
        report = None
        save_button.config(state="disabled")
        open_button.config(state="disabled")
        status.set("Analyzing locally...")
        future = pool.submit(analyze, Path(path))
        def poll():
            nonlocal report
            if not future.done():
                root.after(100, poll)
                return
            try:
                report = future.result()
                v, a = report["visual"], report["audio"]
                status.set(f"Frames inspected: {v['frames_read']}\nSelected frames: {len(v['selected'])}\nAudio: {a['status']}\nFirst 120 seconds; timestamps approximate.")
                save_button.config(state="normal")
            except Exception as exc:
                status.set(f"Analysis failed: {exc}")
            finally:
                open_button.config(state="normal")
        root.after(100, poll)
    open_button = ttk.Button(root, text="Choose video and analyze", command=choose)
    open_button.pack(pady=8)
    save_button = ttk.Button(root, text="Save JSON report", command=save, state="disabled")
    save_button.pack(pady=8)
    ttk.Label(root, text="Local processing - no automatic uploads").pack(side="bottom", pady=12)
    root.protocol("WM_DELETE_WINDOW", lambda: (pool.shutdown(wait=False, cancel_futures=True), root.destroy()))
    root.mainloop()

if __name__ == "__main__":
    main()
