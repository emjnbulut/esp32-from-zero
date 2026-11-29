import json, subprocess, sys, collections
from concurrent.futures import ThreadPoolExecutor
Q = ["how does a microcontroller work 3d animation", "how arduino works animation", "how transistors work 3d animation",
     "electronics explained 3d animation", "how servo motor works animation", "how ultrasonic sensor works animation",
     "how does a breadboard work animation", "how LED works 3d animation", "how computer chips work animation",
     "how rfid works animation", "how stepper motor works animation", "how pir sensor works animation",
     "arduino 3d animation tutorial", "esp32 3d animation"]
def run(q):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "-J", "--no-warnings", f"ytsearch25:{q}"], capture_output=True, text=True, encoding="utf-8")
    try: return [(q, e) for e in json.loads(r.stdout)["entries"]]
    except Exception: return []
rows = []
with ThreadPoolExecutor(7) as ex:
    for res in ex.map(run, Q): rows += res
out = [{"q": q, "channel": e.get("channel"), "cid": e.get("channel_id"), "title": e.get("title"), "views": e.get("view_count") or 0,
        "dur": e.get("duration"), "id": e.get("id")} for q, e in rows]
json.dump(out, open("hits.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
agg = collections.defaultdict(lambda: [0, 0, set()])
for x in out:
    a = agg[x["channel"]]; a[0] += 1; a[1] += x["views"]; a[2].add(x["q"].split(" work")[0][:22])
for ch, (n, v, qs) in sorted(agg.items(), key=lambda kv: -kv[1][1])[:30]:
    print(f"{v:>12,} n={n:<2} {ch[:28]:<28} {sorted(qs)[:3]}")
