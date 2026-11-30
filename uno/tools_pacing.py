"""Pacing / retention check of an assembled episode (no human needed).
Usage: python uno/tools_pacing.py uno/video/ep01 [video.mp4]
Reports: words/min per line, pauses, cuts (scene runs) and average shot length, longest static stretches
(frame difference), and the first-30-s hook numbers."""
import json, subprocess, sys
from pathlib import Path
import numpy as np

ep = Path(sys.argv[1]); B = ep / "build"
vid = Path(sys.argv[2]) if len(sys.argv) > 2 else B / "ep01_final.mp4"
script = json.loads((ep / "script.json").read_text(encoding="utf-8"))
sched = json.loads((B / "schedule.json").read_text(encoding="utf-8"))
segs = sched["segments"]
text = {s["id"]: s["text"] for s in script["segments"]}

# --- speech
rates, pauses, prev_end = [], [], None
for sid, s in segs.items():
    w = len(text[sid].split()); d = s["end"] - s["start"]
    rates.append((sid, w / d * 60, d))
    if prev_end is not None and s["start"] - prev_end > 0.9:
        pauses.append((sid, round(s["start"] - prev_end, 2)))
    prev_end = s["end"]
words = sum(len(t.split()) for t in text.values())
print(f"speech: {words} words in {sched['duration']:.0f} s = {words / sched['duration'] * 60:.0f} wpm overall, "
      f"{words / sum(d for _, _, d in rates) * 60:.0f} wpm while talking")
slow = [f"{i}({r:.0f})" for i, r, _ in rates if r < 115]
print("  slow lines (<115 wpm):", " ".join(slow) or "none")
print("  pauses > 0.9 s:", pauses or "none")

# --- visual activity: mean abs difference of 64x36 grey frames at 5 fps
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(vid), "-vf", "fps=5,scale=64:36,format=gray",
                               "-f", "rawvideo", "-"])
f = np.frombuffer(raw, np.uint8).reshape(-1, 36, 64).astype(np.float32)
diff = np.abs(np.diff(f, axis=0)).mean(axis=(1, 2))
t = np.arange(len(diff)) / 5
still = diff < 0.35
spans, start = [], None
for i, s in enumerate(still):
    if s and start is None: start = i
    if (not s or i == len(still) - 1) and start is not None:
        if (i - start) / 5 >= 3.0: spans.append((round(start / 5, 1), round((i - start) / 5, 1)))
        start = None
scene_of = lambda tt: next((f"{sid}:{next(x.get('scene') or '' for x in script['segments'] if x['id'] == sid)}"
                             for sid, sg in segs.items() if sg["start"] - 0.6 <= tt < sg["end"] + 0.6), "?")
print("  still stretches by scene:", "; ".join(f"{a}s+{d}s {scene_of(a + d / 2)}" for a, d in sorted(spans, key=lambda x: -x[1])[:14]))
print(f"visual: {len(spans)} still stretches >= 3 s, total {sum(d for _, d in spans):.0f} s;"
      f" longest: {sorted(spans, key=lambda x: -x[1])[:6]}")
cuts = np.where(diff > 18)[0] / 5
cuts = [c for i, c in enumerate(cuts) if i == 0 or c - cuts[i - 1] > 0.6]
print(f"cuts (hard visual changes): {len(cuts)} -> one every {sched['duration'] / max(1, len(cuts)):.1f} s")
h = [c for c in cuts if c < 30]
print(f"hook 0-30 s: {len(h)} cuts at {[round(c, 1) for c in h]}, mean motion {diff[:150].mean():.2f} (episode {diff.mean():.2f})")
