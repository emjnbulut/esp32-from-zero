import subprocess, re, json, glob, os, sys
def dur(f): return float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout)
def cuts(f, th=0.30):
    r = subprocess.run(["ffmpeg","-hide_banner","-i",f,"-vf",f"scale=320:-2,select='gt(scene,{th})',showinfo","-an","-f","null","-"],capture_output=True,text=True)
    return [float(m) for m in re.findall(r"pts_time:([\d.]+)", r.stderr)]
def words(path):
    if not os.path.exists(path): return None, ""
    txt = open(path, encoding="utf-8").read()
    if path.endswith(".vtt"):
        # auto-subs: keep only lines without inline timing tags, dedupe consecutive
        cues = re.findall(r"(\d\d:\d\d:\d\d\.\d+) --> .*?\n(.*?)(?:\n\n|\Z)", txt, re.S)
        lines, seen = [], set()
        for t, body in cues:
            for ln in body.splitlines():
                ln = re.sub(r"<[^>]+>", "", ln).strip()
                if ln and ln not in seen: seen.add(ln); lines.append((t, ln))
    else:
        cues = re.findall(r"(\d\d:\d\d:\d\d,\d+) --> .*?\n(.*?)(?:\n\n|\Z)", txt, re.S)
        lines = [(t, b.replace("\n", " ")) for t, b in cues]
    def s(t): h,m,x = t.replace(",",".").split(":"); return int(h)*3600+int(m)*60+float(x)
    allw = sum(len(l.split()) for _, l in lines)
    first = " ".join(l for t, l in lines if s(t) < 15)
    return allw, first
res = {}
for f in sorted(glob.glob("dl/*.mp4")):
    vid = os.path.basename(f)[:-4]
    d = dur(f); c = cuts(f)
    sub = f"dl/{vid}.en.vtt" if os.path.exists(f"dl/{vid}.en.vtt") else f"dl/{vid}.srt"
    w, first = words(sub)
    c60 = [x for x in c if x < 60]
    res[vid] = dict(dur=round(d), cuts=len(c), asl=round(d/(len(c)+1),1), cuts_first60=len(c60),
                    wpm=round(w/(d/60)) if w else None, first15=first[:300])
    print(vid, json.dumps(res[vid], ensure_ascii=False), flush=True)
json.dump(res, open("metrics.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
