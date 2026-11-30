"""Music bed under the narration.

The track is the first audio file in video/assets/music/ (sorted by name), or the old
generated video/assets/music.wav. Loops are joined with a long equal-power crossfade so
there is no audible seam, and the music ducks under the voice and comes back up in pauses.
"""
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
XFADE = 4.0     # seconds of overlap where the track wraps around
DUCK = 0.45     # music gain while someone is talking (relative)


def track(ep: Path | None = None) -> Path | None:
    """ep (e.g. uno/video/ep01): a series may keep its own track in <series video dir>/assets/music/."""
    if ep is not None:
        d = Path(ep).resolve().parent / "assets" / "music"
        files = sorted(p for p in d.glob("*") if p.suffix.lower() in (".mp3", ".wav", ".m4a", ".ogg", ".flac")) if d.exists() else []
        if files:
            return files[0]
    d = ROOT / "video" / "assets" / "music"
    files = sorted(p for p in d.glob("*") if p.suffix.lower() in (".mp3", ".wav", ".m4a", ".ogg", ".flac")) if d.exists() else []
    if files:
        return files[0]
    old = ROOT / "video" / "assets" / "music.wav"
    return old if old.exists() else None


def loop_to(m: np.ndarray, n: int, sr: int) -> np.ndarray:
    """Repeat m to n samples, overlapping each repeat by XFADE with an equal-power crossfade."""
    if len(m) >= n:
        return m[:n].copy()
    x = min(int(XFADE * sr), len(m) // 4)
    fade_in = np.sin(np.linspace(0, np.pi / 2, x)) ** 2
    out = np.zeros(n + len(m), dtype=np.float32)
    pos = 0
    while pos < n:
        seg = m.copy()
        if pos > 0:
            seg[:x] *= fade_in
            out[pos:pos + x] *= fade_in[::-1]
        out[pos:pos + len(seg)] += seg
        pos += len(m) - x
    return out[:n]


def duck_env(voice: np.ndarray, sr: int) -> np.ndarray:
    """Gain curve: DUCK while the voice is active, 1.0 in pauses, with smooth attack/release."""
    hop = sr // 50
    frames = -(-len(voice) // hop)
    rms = np.array([np.sqrt(np.mean(voice[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(frames)])
    active = (rms > 0.02).astype(np.float32)
    # hold over short gaps between words (0.6 s) so the music doesn't pump
    hold = int(0.6 * 50)
    active = np.convolve(active, np.ones(hold), mode="same") > 0
    g = np.where(active, DUCK, 1.0).astype(np.float32)
    # one-pole smoothing: ~0.15 s attack, ~0.8 s release
    out = np.empty_like(g)
    cur = g[0]
    for i, v in enumerate(g):
        k = 0.13 if v < cur else 0.025
        cur += (v - cur) * k
        out[i] = cur
    return np.repeat(out, hop)[: len(voice)]


def windows(ep: Path, sched: dict):
    """Where the music may play (PRODUCTION_GUIDELINES.md section 10, Mayer's coherence principle: no music under the
    explanation): the cold open up to the sting, full-screen real footage (build/clips.json) and the outro scene.
    Only for episodes whose script.json says "music": "results"; None = the old bed under the whole episode."""
    import json
    script = json.loads((ep / "script.json").read_text(encoding="utf-8"))
    segs = sched["segments"]
    if script.get("music") != "results":
        # Uno style: segments flagged music="results" (cold open + outro) are the only places with music
        flagged = [s["id"] for s in script.get("segments", []) if s.get("music") == "results" and s.get("id") in segs]
        if not flagged:
            return None
        win = []
        for sid in flagged:
            a, b = segs[sid]["start"] - 0.5, segs[sid]["end"] + 0.5
            if win and a <= win[-1][1] + 1.0:  # merge neighbours so the music does not dip between lines
                win[-1] = (win[-1][0], b)
            else:
                win.append((max(0.0, a), b))
        if flagged[-1] == list(segs)[-1]:
            win[-1] = (win[-1][0], sched["duration"] + 1.0)
        return win
    win = []
    if script.get("sting_after") in segs:
        win.append((0.0, segs[script["sting_after"]]["end"] + 0.5))
    clips = ep / "build" / "clips.json"
    if clips.exists():
        win += [(c["t0"] - 0.3, c["t1"] + 0.35) for c in json.loads(clips.read_text(encoding="utf-8")) if c.get("full")]
    outro = [s["start"] for s in segs.values() if s["scene"] == "outro"]
    if outro:
        win.append((min(outro) - 0.5, sched["duration"] + 1.0))
    return win


def window_env(win, n: int, sr: int, fade=0.8) -> np.ndarray:
    """Gain 1 inside the windows, 0 outside, with `fade` seconds ramps."""
    g = np.zeros(n, dtype=np.float32)
    for a, b in win:
        i, j = max(0, int(a * sr)), min(n, int(b * sr))
        if j <= i:
            continue
        w = np.ones(j - i, dtype=np.float32)
        k = min(int(fade * sr), (j - i) // 2)
        if k:
            w[:k] = np.linspace(0, 1, k)
            w[-k:] = np.linspace(1, 0, k)
        g[i:j] = np.maximum(g[i:j], w)
    return g


def mix(voice: np.ndarray, sr: int, decode, level: float, fade_in=3.0, fade_out=3.0, seamless=False, win=None, ep=None) -> np.ndarray:
    """voice + music bed (if a track exists). `decode(path)` returns mono float32 at sr.
    seamless: for a looping video - no fades; the music that would follow the end is blended
    into the start, so playing the file again continues the music without a jump.
    win: [(t0, t1), ...] seconds where the music plays (see windows()); None = everywhere."""
    t = track(ep)
    if t is None:
        return voice
    n = len(voice)
    if seamless:
        x = int(1.0 * sr)
        m = loop_to(decode(t), n + x, sr)
        k = np.sin(np.linspace(0, np.pi / 2, x)) ** 2
        m[:x] = m[:x] * k + m[n:n + x] * k[::-1]
        return voice + m[:n] * level * duck_env(voice, sr)
    m = loop_to(decode(t), n, sr) * level
    m *= duck_env(voice, sr)
    if win is not None:
        m *= window_env(win, n, sr)
    if fade_in:
        f = int(fade_in * sr); m[:f] *= np.linspace(0, 1, f)
    f = int(fade_out * sr); m[-f:] *= np.linspace(1, 0, f)
    return voice + m
