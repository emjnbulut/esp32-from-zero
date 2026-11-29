"""Setup-video demand: search queries in EN/TR/HI/PT/ES, then full metadata (upload date, likes) for top results."""
import json, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
Q = {"en": ["arduino uno setup", "arduino ide 2 install", "arduino uno first program", "arduino port not showing",
            "how to upload code to arduino uno", "arduino uno driver ch340"],
     "tr": ["arduino kurulumu", "arduino ide kurulumu", "arduino uno port görünmüyor", "arduino uno ilk program"],
     "hi": ["arduino uno setup in hindi", "arduino ide install hindi"],
     "pt": ["arduino uno como instalar", "instalar arduino ide"],
     "es": ["instalar arduino ide", "arduino uno primeros pasos"]}
def run(item):
    lang, q = item
    r = subprocess.run(["yt-dlp", "-j", "--skip-download", "--no-warnings", f"ytsearch8:{q}"],
                       capture_output=True, text=True, encoding="utf-8")
    rows = []
    for line in r.stdout.splitlines():
        try: e = json.loads(line)
        except Exception: continue
        rows.append({"lang": lang, "query": q, "title": e.get("title"), "channel": e.get("channel"),
                     "subs": e.get("channel_follower_count"), "views": e.get("view_count"),
                     "likes": e.get("like_count"), "date": e.get("upload_date"), "duration": e.get("duration"),
                     "id": e.get("id")})
    print(lang, q, len(rows), file=sys.stderr, flush=True)
    return rows
items = [(l, q) for l, qs in Q.items() for q in qs]
out = []
with ThreadPoolExecutor(6) as ex:
    for rows in ex.map(run, items): out += rows
json.dump(out, open("setup_hits.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(out))
