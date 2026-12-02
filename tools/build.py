"""Build an episode: schedule -> narration mix -> subtitles -> compose final video.

Usage:
  python tools/build.py video/ep01 schedule     # timings for the animation (after tts.py)
  python tools/build.py video/ep01 audio        # narration (+ music) mix as one WAV
  python tools/build.py video/ep01 subs         # one .srt per language (script, subs/, dub/)
  python tools/build.py video/ep01 compose      # mux render + audio + creator clips -> final.mp4
  python tools/build.py video/ep01 all          # schedule, audio, subs (render separately), compose

Creator clips go in footage/ep01/<CLIP_ID>.<mp4|mov|...>; missing clips keep the placeholder card.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import bumpers  # noqa: E402
import cbx  # noqa: E402
import music  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
SR = 48000

LEAD_IN = 3.2      # title animation before the first word
GAP = 0.45         # pause between segments of the same scene
SCENE_GAP = 1.1    # pause when the scene changes
TAIL = 4.0         # outro hold after the last word
DUB_FIT = 1.03     # a dub may be sped up this much (inaudible); beyond it the segment's slot grows for every language
DUB_BREATH = 0.35  # same as tools/dub.py BREATH


def dub_durations(ep: Path) -> dict:
    """{sid: longest narrated dub duration} from build/dub_<lang>/cache.json (Chatterbox dubs only,
    narrate them first with `tools/dub.py <ep> <lang> --report`)."""
    longest = {}
    for f in sorted((ep / "dub").glob("*.json")):
        if cbx.engine(json.loads(f.read_text(encoding="utf-8"))) != "chatterbox":
            continue
        cache = ep / "build" / f"dub_{f.stem}" / "cache.json"
        if cache.exists():
            base = cbx.dub_tempo(ep, f.stem)
            for sid, c in json.loads(cache.read_text(encoding="utf-8")).items():
                longest[sid] = max(longest.get(sid, 0), c["duration"] / base)
    return longest


def load(ep: Path):
    script = json.loads((ep / "script.json").read_text(encoding="utf-8"))
    timings = json.loads((ep / "build" / "audio" / "timings.json").read_text(encoding="utf-8"))
    return script, timings


def scene_of(s: dict) -> str:
    """v1 scripts name a "scene"; v2 (Blender/Motion Canvas) scripts only have "vis"."""
    return s.get("scene") or s.get("vis", "")


def schedule(ep: Path):
    script, timings = load(ep)
    # v2 episodes fit every dub by its text (*_FIT dicts) instead: "dub_stretch": false keeps the rendered timing
    dubs = dub_durations(ep) if script.get("dub_stretch", True) else {}
    t, prev_scene, segs, stretched = script.get("lead_in", LEAD_IN), None, {}, 0.0
    for s in script["segments"]:
        if prev_scene and scene_of(s) != prev_scene:
            t += script.get("scene_gap", SCENE_GAP) - GAP
        t += s.get("pre", 0)
        dur = timings[s["id"]]["duration"]
        segs[s["id"]] = {
            "start": round(t, 3), "dur": dur, "end": round(t + dur, 3), "scene": scene_of(s),
            "words": [{"w": w["w"], "t": round(w["t"], 3)} for w in timings[s["id"]]["words"]],
        }
        start = t
        t += dur + GAP + s.get("pad", 0)
        extra = max(0.0, dubs.get(s["id"], 0) / DUB_FIT + DUB_BREATH - (t - start))
        t += extra  # the picture waits until the longest dub has finished too
        stretched += extra
        prev_scene = scene_of(s)
    duration = round(t - GAP + TAIL, 3)
    if stretched:
        print(f"stretched for dubs: +{stretched:.1f}s")
    out = {"duration": duration, "segments": segs}
    (ep / "build").mkdir(exist_ok=True)
    (ep / "build" / "schedule.json").write_text(json.dumps(out, indent=1), encoding="utf-8")
    print(f"schedule: {duration:.1f}s ({duration / 60:.2f} min)")
    return out


def decode(path: Path) -> np.ndarray:
    raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"])
    return np.frombuffer(raw, dtype=np.float32)


def audio(ep: Path):
    sched = json.loads((ep / "build" / "schedule.json").read_text(encoding="utf-8"))
    buf = np.zeros(int((sched["duration"] + 1) * SR), dtype=np.float32)
    for sid, s in sched["segments"].items():
        a = decode(ep / "build" / "audio" / f"{sid}.mp3")
        i = int(s["start"] * SR)
        buf[i:i + len(a)] += a
    fx = ep / "build" / "sfx.wav"  # v2 episodes: buzzer/click sounds of the 3D shots (video/b3d/assemble.py)
    if fx.exists():
        a = decode(fx)[:len(buf)]
        buf[:len(a)] += a
    buf = music.mix(buf, SR, decode, level=0.08, fade_in=1.0, win=music.windows(ep, sched), ep=ep)
    peak = np.max(np.abs(buf)) or 1
    buf = buf / peak * 0.89
    pcm = (buf * 32767).astype(np.int16)
    out = ep / "build" / "narration.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", str(out)],
                   input=pcm.tobytes(), check=True)
    print("audio:", out)


# ---------- subtitles ----------
CJK = re.compile(r"[぀-ヿ㐀-鿿가-힯]")


def wide(text: str) -> bool:
    """Japanese/Chinese/Korean: characters are twice as wide and words aren't space-separated."""
    return len(CJK.findall(text)) > len(text) * 0.3


def split_cues(text: str, max_chars=84):
    """Split text into cues at sentence / clause boundaries, each <= max_chars."""
    cjk = wide(text)
    if cjk:
        max_chars //= 2
    sentences = [x for x in re.split(r"(?<=[.!?])\s+|(?<=[。！？])\s*", text.strip()) if x]
    if cjk:  # CJK sentences are short: keep neighbours together while they fit one cue
        merged = []
        for x in sentences:
            if merged and len(merged[-1]) + len(x) <= max_chars:
                merged[-1] += x
            else:
                merged.append(x)
        sentences = merged
    cues = []
    for s in sentences:
        parts = -(-len(s) // max_chars)  # ceil
        while parts > 1:
            target = len(s) // parts
            # nearest clause break to the target, else nearest space (any character for CJK)
            cands = [i for i in range(len(s)) if s[i:i + 2] in (", ", ": ", "; ") or s[i] in "、，；："]
            near = [i for i in cands if abs(i - target) < target * 0.45]
            if near:
                cut = min(near, key=lambda i: abs(i - target))
            else:
                spaces = [target] if cjk else [i for i in range(len(s)) if s[i] == " "]
                cut = min(spaces, key=lambda i: abs(i - target)) if spaces else len(s) - 1
            cues.append(s[: cut + 1].strip())
            s = s[cut + 1:].strip()
            parts -= 1
        if s:
            cues.append(s)
    return cues


def wrap2(cue: str, width=42):
    if wide(cue):
        width //= 2
    if len(cue) <= width:
        return cue
    mid = len(cue) // 2
    if wide(cue):  # CJK: break after the clause mark nearest the middle, else in the middle
        marks = [i + 1 for i, ch in enumerate(cue) if ch in "、，。 " and 0 < i + 1 < len(cue)]
        best = min(marks, key=lambda i: abs(i - mid)) if marks else mid
        cut = best if abs(best - mid) < mid * 0.5 else mid
        while 0 < cut < len(cue) and cue[cut - 1].isascii() and cue[cut - 1].isalnum() and cue[cut].isascii() and cue[cut].isalnum():
            cut += 1  # never split inside a Latin word like "ESP32"
        return cue[:cut].rstrip() + "\n" + cue[cut:].lstrip()
    left, right = cue.rfind(" ", 0, mid + 1), cue.find(" ", mid)
    cut = left if right == -1 or (left != -1 and mid - left <= right - mid) else right
    return cue[:cut] + "\n" + cue[cut + 1:]


def fmt(t):
    ms = int(round(t * 1000))
    h, ms = divmod(ms, 3600000)
    m, ms = divmod(ms, 60000)
    s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def seg_cues(text, seg):
    """Use word anchors when usable, otherwise distribute cues across the segment.

    Whisper can assign identical timestamps to multiple words (even all of them).
    Such anchors must not produce simultaneous or backwards subtitle intervals.
    """
    cues = split_cues(text)
    if not cues:
        return []
    total = sum(len(c) for c in cues)
    words = seg["words"]
    def time_at(frac):
        if not words:
            return seg["start"] + frac * seg["dur"]
        i = min(int(frac * len(words)), len(words) - 1)
        return seg["start"] + words[i]["t"]
    fractions, acc = [0.0], 0
    for cue in cues:
        acc += len(cue)
        fractions.append(acc / total)
    boundaries = [seg["start"], *[time_at(f) for f in fractions[1:-1]], seg["end"]]
    if any(z - a < 0.1 for a, z in zip(boundaries, boundaries[1:])):
        boundaries = [seg["start"] + f * (seg["end"] - seg["start"]) for f in fractions]
    return [(boundaries[i], boundaries[i + 1], wrap2(c)) for i, c in enumerate(cues)]


SENT_END = re.compile(r"(?<=[.!?।。！？])\s+")


def sentence_cues(text, en_text, seg):
    """subs_follow = en (creator 2 Dec 2026): a translated subtitle follows the ENGLISH audio sentence by sentence.
    When the translation has as many sentences as the English line, each sentence gets the time span of its English
    sentence (from the English word times); otherwise the whole line is spread over the segment as before."""
    tr_s = [x for x in SENT_END.split(text.strip()) if x]
    en_s = [x for x in SENT_END.split(en_text.strip()) if x]
    words = seg["words"]
    if len(tr_s) < 2 or len(tr_s) != len(en_s) or not words:
        return seg_cues(text, seg)
    n_en = sum(len(x.split()) for x in en_s)
    starts, acc = [], 0
    for x in en_s:
        i = min(len(words) - 1, round(acc / n_en * len(words)))
        starts.append(seg["start"] + words[i]["t"] if i else seg["start"])
        acc += len(x.split())
    ends = starts[1:] + [seg["end"]]
    if any(z - a < 0.4 for a, z in zip(starts, ends)):
        return seg_cues(text, seg)
    out = []
    for sent, a, z in zip(tr_s, starts, ends):
        sub = [{"t": w["t"] - (a - seg["start"])} for w in words if a <= seg["start"] + w["t"] < z]
        out += seg_cues(sent, {"start": a, "end": z, "dur": z - a, "words": sub})
    return out


def sub_texts(ep: Path, script) -> dict:
    """{lang: {segment id: subtitle text}}. en and tr come from script.json; other languages
    from <ep>/subs/<lang>.json, else from the dub translation <ep>/dub/<lang>.json.
    (The tr dub is spelled phonetically for the voice, so it is never used as subtitles directly;
    subs/tr.json is its display-spelled copy.)"""
    texts = {"en": {s["id"]: s.get("sub", s["text"]) for s in script["segments"]},
             "tr": {s["id"]: s["tr"] for s in script["segments"]}}
    # PRODUCTION_GUIDELINES.md section 6: subtitles must say what the dub says. <ep>/subs/tr.json holds the
    # TR dub's own sentences in display spelling; when it exists it replaces script.json "tr".
    if (ep / "subs" / "tr.json").exists():
        texts["tr"] = json.loads((ep / "subs" / "tr.json").read_text(encoding="utf-8"))["segments"]
    # subs_follow = en: full translations of the ENGLISH line (not the shortened dub) in <ep>/subs_en/<lang>.json
    if script.get("subs_follow") == "en" and (ep / "subs_en").exists():
        for f in sorted((ep / "subs_en").glob("*.json")):
            texts[f.stem] = json.loads(f.read_text(encoding="utf-8"))["segments"]
    for folder in ("subs", "dub"):
        for f in sorted((ep / folder).glob("*.json")) if (ep / folder).exists() else []:
            if f.stem not in texts:
                texts[f.stem] = json.loads(f.read_text(encoding="utf-8"))["segments"]
    return texts


def subs(ep: Path):
    script, _ = load(ep)
    sched = json.loads((ep / "build" / "schedule.json").read_text(encoding="utf-8"))
    for lang, texts in sub_texts(ep, script).items():
        missing = [s["id"] for s in script["segments"] if s["id"] not in texts]
        if missing:
            print(f"subs {lang}: skipped, missing {', '.join(missing)}")
            continue
        cues, c = [], bumpers.cut(ep)
        dub_t = ep / "build" / f"dub_{lang}" / "timing.json"
        follow_en = script.get("subs_follow") == "en"
        dub_t = json.loads(dub_t.read_text(encoding="utf-8")) if lang != "en" and dub_t.exists() and not follow_en else {}
        en_texts = {x["id"]: x.get("sub", x["text"]) for x in script["segments"]}
        for s in script["segments"]:
            seg = sched["segments"][s["id"]]
            if follow_en and lang != "en":  # every language rides on the English audio's timing
                cues += sentence_cues(texts[s["id"]], en_texts[s["id"]], seg)
                continue
            if s["id"] in dub_t:  # a dubbed language: cue times follow the dub's own words (guidelines section 6)
                d = dub_t[s["id"]]
                seg = {"start": d["start"], "end": d["start"] + d["dur"], "dur": d["dur"], "words": d["scaled"]}
            cues += seg_cues(texts[s["id"]], seg)
        lines = []
        for n, (t0, t1, txt) in enumerate(cues, 1):
            nxt = cues[n][0] if n < len(cues) else t1 + 10
            t1 = min(max(t1, t0 + 1.2), nxt - min(0.05, (nxt - t0) / 4))
            if t1 <= t0:
                raise ValueError(f"Invalid subtitle interval in {ep.name}/{lang}: {t0} -> {t1}")
            lines.append(f"{n}\n{fmt(bumpers.shift(t0, c))} --> {fmt(bumpers.shift(t1, c))}\n{txt}\n")
        p = ep / "build" / f"{ep.name}_{lang}.srt"
        p.write_text("\n".join(lines), encoding="utf-8")
        print("subs:", p)


# ---------- compose ----------
def compose(ep: Path):
    b = ep / "build"
    clips = json.loads((b / "clips.json").read_text(encoding="utf-8")) if (b / "clips.json").exists() else []
    footage = ROOT / "footage" / ep.name
    intro, outro = bumpers.render()
    full = b / "narration_full.wav"  # intro sting + narration + outro music
    pcm = (bumpers.wrap(decode(b / "narration.wav"), SR, decode, ep) * 32767).astype(np.int16)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", str(full)],
                   input=pcm.tobytes(), check=True)
    inputs = ["-i", str(b / "video.mp4"), "-i", str(full), "-i", str(intro), "-i", str(outro)]
    filters, last, k = [], "[0:v]", 4
    for c in clips:
        src = next(iter(sorted(footage.glob(c["id"] + ".*"))), None) if footage.exists() else None
        if not src:
            print(f"clip {c['id']}: no footage yet, placeholder stays")
            continue
        inputs += ["-i", str(src)]
        inset = 0 if c.get("full") else 3  # framed clips keep their 3 px border
        w, h = c["w"] - 2 * inset, c["h"] - 2 * inset
        t0, t1 = c["t0"], c["t1"]
        if c.get("full"):
            # the placeholder frame fades in (0.3 s) before t0 and out (0.35 s) after t1; cover both fades,
            # otherwise the "C2 (1920x1080)" marker flashes between back-to-back clips
            t0, t1 = max(0.0, t0 - 0.3), t1 + 0.35
        d = t1 - t0
        filters.append(f"[{k}:v]trim=0:{d:.3f},setpts=PTS-STARTPTS+{t0:.3f}/TB,"
                       f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps=30[c{k}]")
        filters.append(f"{last}[c{k}]overlay={c['x'] + inset}:{c['y'] + inset}:eof_action=pass:"
                       f"enable='between(t,{t0:.3f},{t1:.3f})'[v{k}]")
        last, k = f"[v{k}]", k + 1
        print(f"clip {c['id']}: {src.name}")
    out = b / f"{ep.name}_final.mp4"
    # frames are full-range JPEG; convert to TV range, some players (Windows) show no picture otherwise
    norm = "fps=30,scale=1920:1080:out_range=tv,setsar=1,format=yuv420p"
    filters += [f"{last}{norm}[body]", f"[2:v]{norm}[in]", f"[3:v]{norm}[out]"]
    tc = bumpers.cut(ep)
    if tc is None:  # no bumpers ("bumpers": false): the episode picture alone + its audio
        # Arduino Made Simple plan: -14 LUFS integrated, true peak -1.5 dB (the narration mix itself sits near -22)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(b / "video.mp4"), "-i", str(full), "-map", "0:v", "-map", "1:a",
                        "-vf", norm, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                        "-color_range", "tv", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)],
                       check=True)
        print("final (no bumpers):", out)
        return
    if not clips:
        # v2 episodes (no overlay clips): encode the parts one by one and join them without re-encoding.
        # One filter graph with split/concat (or a second input) queued minutes of 1080p frames in memory:
        # ffmpeg silently dropped ~1 min of Ep10 draft 2, and the low-memory reaper killed the retry (2026-11-25).
        parts_dir = b / "compose_parts"
        parts_dir.mkdir(exist_ok=True)
        enc = ["-an", "-vf", norm, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
               "-color_range", "tv", "-video_track_timescale", "15360"]
        body_len = bumpers.body_seconds(ep)
        jobs = [("intro", ["-i", str(intro)])] if tc <= 0 else [
            ("p0", ["-i", str(b / "video.mp4"), "-t", f"{tc:.3f}"]), ("intro", ["-i", str(intro)])]
        jobs += [("p1", ["-ss", f"{max(0.0, tc):.3f}", "-i", str(b / "video.mp4"), "-t", f"{body_len - max(0.0, tc):.3f}"]),
                 ("outro", ["-i", str(outro)])]
        for name, src in jobs:
            subprocess.run(["ffmpeg", "-v", "error", "-y", *src, *enc, str(parts_dir / f"{name}.mp4")], check=True)
        lst = parts_dir / "list.txt"
        names = [n for n, _ in jobs]
        lst.write_text("".join("file '" + (parts_dir / (n + ".mp4")).as_posix() + "'\n" for n in names), encoding="utf-8")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-i", str(full),
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                        "-movflags", "+faststart", str(out)], check=True)
        print("final:", out)
        return
    if tc > 0:  # cold open: episode up to tc, sting, rest of the episode
        filters += ["[body]split[b0][b1]", f"[b0]trim=0:{tc:.3f},setpts=PTS-STARTPTS[p0]",
                    f"[b1]trim=start={tc:.3f},setpts=PTS-STARTPTS[p1]", "[p0][in][p1][out]concat=n=4:v=1:a=0[vid]"]
    else:
        filters.append("[in][body][out]concat=n=3:v=1:a=0[vid]")
    cmd = ["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filters), "-map", "[vid]"]
    cmd += ["-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-color_range", "tv",
            "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", str(out)]
    subprocess.run(cmd, check=True)
    print("final:", out)


if __name__ == "__main__":
    ep = (ROOT / sys.argv[1]).resolve()
    step = sys.argv[2]
    steps = {"schedule": [schedule], "audio": [audio], "subs": [subs], "compose": [compose],
             "all": [schedule, audio, subs, compose]}[step]
    for fn in steps:
        fn(ep)
