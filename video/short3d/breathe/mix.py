"""Soundtrack of the weather-station Short -> build/<lang>/audio.wav (48 kHz stereo, -16 LUFS): narration + pops / whoosh / taps
from story.events() + the music bed (tools/music.py, level 0.11, ducked under the voice), two-pass loudnorm."""
import json
import os
import re
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
LANG = sys.argv[sys.argv.index("--lang") + 1] if "--lang" in sys.argv else os.environ.get("BREATHE_LANG", "en")
os.environ["BREATHE_LANG"] = LANG
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "video", "b3d"))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import assemble as A  # noqa: E402
import music  # noqa: E402
import story as S  # noqa: E402

SR = A.SR
B = os.path.join(HERE, "build", LANG)


def decode(p):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def chime(vol=0.12):
    return A.seq((0, A.tone(1319, 0.18, vol)), (0.09, A.tone(1760, 0.3, vol)))


def main():
    st = S.Story(LANG)
    voice = decode(os.path.join(B, "voice.wav"))
    n = len(voice)
    fx = np.zeros(n, np.float32)

    def put(sig, t):
        i = int(t * SR)
        if 0 <= i < n:
            j = min(n, i + len(sig))
            fx[i:j] += sig[: j - i]

    for t, kind, arg in st.events():
        if kind == "tap":
            put(A.SFX["tap"](), t)
        elif kind == "key":
            put(A.SFX["tap"]() * 0.5, t)
        elif kind in ("pop", "whoosh"):
            put(A.SFX[kind](), t)
        elif kind == "ding":
            put(chime(), t)
    fx *= A.SFX_GAIN
    mixed = music.mix(voice + fx, SR, decode, level=0.11, fade_in=0.5, fade_out=1.5)
    peak = float(np.max(np.abs(mixed)))
    if peak > 0.98:
        mixed *= 0.98 / peak
    # two-pass loudnorm with a limiter first (buzzer peaks), as in the treasure Short
    pre = "alimiter=limit=0.6:attack=2:release=40:level=false,"
    pcm = mixed.astype(np.float32).tobytes()
    m = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                        pre + "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       input=pcm, capture_output=True, check=True).stderr.decode("utf-8", "ignore")
    j = json.loads(re.findall(r"\{[^{}]*\}", m)[-1])
    ln = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:"
          f"measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                    pre + ln, "-ar", str(SR), "-ac", "2", os.path.join(B, "audio.wav")], input=pcm, check=True)
    print(f"audio.wav ({LANG})", round(n / SR, 2), "s, peak", round(peak, 3))


if __name__ == "__main__":
    main()
