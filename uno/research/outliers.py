import json, statistics, collections
rows = json.load(open("collected.json", encoding="utf-8"))
by = collections.defaultdict(list)
for r in rows: by[r["channel"]].append(r)
out = []
summ = []
for ch, v in by.items():
    vs = [x["views"] or 0 for x in v]
    if len(v) < 4: continue
    med = statistics.median(vs) or 1
    summ.append((med, ch, len(v)))
    for x in v:
        d = x.get("duration") or 0
        out.append((x["views"] / med, x["views"], int(med), ch, d, x["title"]))
out.sort(reverse=True)
print("CHANNEL MEDIANS"); [print(f"  {int(m):>9,}  n={n:<3} {c}") for m, c, n in sorted(summ, reverse=True)]
print("\nTOP OUTLIERS (>=3x, long-form >=120s)")
for m, v, med, ch, d, t in [o for o in out if o[4] >= 120][:45]:
    print(f"  {m:6.1f}x {v:>10,} med {med:>8,} {int(d)//60:>3}m {ch[:18]:<18} {t[:70]}")
print("\nTOP SHORTS OUTLIERS (<120s)")
for m, v, med, ch, d, t in [o for o in out if 0 < o[4] < 120][:15]:
    print(f"  {m:6.1f}x {v:>10,} med {med:>8,} {ch[:18]:<18} {t[:70]}")
json.dump([dict(multiple=round(o[0],2),views=o[1],median=o[2],channel=o[3],duration=o[4],title=o[5]) for o in out[:300]],
          open("outliers.json","w",encoding="utf-8"), ensure_ascii=False, indent=1)
