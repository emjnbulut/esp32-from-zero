"""Collect public YouTube listings for the Arduino niche (yt-viral method).
Step 1: search queries -> candidate channels. Step 2: each channel's last N uploads (flat, metadata only).
Output: collected.json [{channel,title,views,url,duration,query_hit}]"""
import json, subprocess, sys, collections
QUERIES = ["arduino uno tutorial", "arduino tutorial for beginners", "arduino project", "arduino uno project beginner",
           "arduino dersleri", "arduino uno başlangıç", "arduino projeleri", "arduino in 100 seconds",
           "how arduino works", "arduino explained"]
def ytdlp(url, n):
    r = subprocess.run(["yt-dlp", "--flat-playlist", "-J", "--playlist-end", str(n), "--no-warnings", url],
                       capture_output=True, text=True, encoding="utf-8")
    try: return json.loads(r.stdout).get("entries", []) or []
    except Exception: return []
chans = collections.Counter(); names = {}; search_hits = []
for q in QUERIES:
    for e in ytdlp(f"ytsearch40:{q}", 40):
        cid = e.get("channel_id")
        if not cid: continue
        chans[cid] += 1; names[cid] = e.get("channel")
        search_hits.append({"query": q, "channel": e.get("channel"), "title": e.get("title"),
                            "views": e.get("view_count"), "url": e.get("url"), "duration": e.get("duration")})
    print("search", q, file=sys.stderr)
json.dump(search_hits, open("search_hits.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
top = [c for c, _ in chans.most_common(40)]
rows = []
for cid in top:
    ents = ytdlp(f"https://www.youtube.com/channel/{cid}/videos", 60)
    for e in ents:
        rows.append({"channel": names[cid], "title": e.get("title"), "views": e.get("view_count") or 0,
                     "url": e.get("url"), "duration": e.get("duration")})
    print("channel", names[cid], len(ents), file=sys.stderr)
json.dump(rows, open("collected.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(rows), "videos from", len(top), "channels")
