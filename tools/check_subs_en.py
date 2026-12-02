"""Verify <ep>/subs_en/<lang>.json against <ep>/script.json for subs_follow=en.

Checks for tr, hi, pt, es (and any other json in <ep>/subs_en/):
- File exists and has matching "lang" key and "segments" dict.
- All segment IDs from script.json are present (and non-empty), with no extra IDs.
- Each segment has the exact same sentence count as the English source
  ("sub" if present else "text"), splitting on (?<=[.!?।])\\s+.

Usage: python tools/check_subs_en.py <ep> [<ep2> ...]
"""
import json
import re
import sys
from pathlib import Path

SENT_END = re.compile(r"(?<=[.!?।])\s+")
REQUIRED_LANGS = ("tr", "hi", "pt", "es")


def split_sentences(text: str) -> list[str]:
    return [x for x in SENT_END.split(text.strip()) if x]


def resolve_ep(arg: str) -> Path:
    p = Path(arg)
    if (p / "script.json").exists():
        return p
    alt = Path("video") / arg
    if (alt / "script.json").exists():
        return alt
    raise FileNotFoundError(f"Cannot find script.json for episode '{arg}'")


def check_episode(ep: Path) -> int:
    script = json.loads((ep / "script.json").read_text(encoding="utf-8"))
    segs = script["segments"]
    en_by_id = {s["id"]: s.get("sub", s["text"]) for s in segs}
    ids = [s["id"] for s in segs]

    subs_dir = ep / "subs_en"
    found = {p.stem for p in subs_dir.glob("*.json")} if subs_dir.exists() else set()
    langs = list(dict.fromkeys(list(REQUIRED_LANGS) + sorted(found)))

    total_errors = 0
    for lang in langs:
        path = subs_dir / f"{lang}.json"
        if not path.exists():
            print(f"[MISSING] {ep.as_posix()}/subs_en/{lang}.json")
            total_errors += 1
            continue

        data = json.loads(path.read_text(encoding="utf-8"))
        if data.get("lang") != lang:
            print(f"[BAD_LANG] {path.as_posix()}: lang={data.get('lang')!r}, expected {lang!r}")
            total_errors += 1

        t_segs = data.get("segments", {})
        missing = [sid for sid in ids if sid not in t_segs]
        extra = [sid for sid in t_segs if sid not in en_by_id]
        if missing:
            print(f"[MISSING_IDS] {ep.as_posix()} {lang}: {', '.join(missing)}")
            total_errors += len(missing)
        if extra:
            print(f"[EXTRA_IDS] {ep.as_posix()} {lang}: {', '.join(extra)}")
            total_errors += len(extra)

        mismatches = 0
        for sid in ids:
            if sid not in t_segs:
                continue
            tr_text = t_segs[sid]
            if not isinstance(tr_text, str) or not tr_text.strip():
                print(f"[EMPTY] {ep.as_posix()} {lang} {sid}")
                mismatches += 1
                continue
            en_s = split_sentences(en_by_id[sid])
            tr_s = split_sentences(tr_text)
            if len(en_s) != len(tr_s):
                print(
                    f"[SENT_MISMATCH] {ep.as_posix()} {lang} {sid}: "
                    f"en={len(en_s)} != {lang}={len(tr_s)}\n"
                    f"  EN: {en_s}\n"
                    f"  {lang.upper()}: {tr_s}"
                )
                mismatches += 1

        total_errors += mismatches
        if not missing and not extra and mismatches == 0:
            print(f"[OK] {ep.as_posix()} {lang}: {len(ids)}/{len(ids)} segments, 0 mismatches")

    return total_errors


def main() -> int:
    args = sys.argv[1:]
    if not args:
        print("Usage: python tools/check_subs_en.py <ep> [<ep2> ...]", file=sys.stderr)
        return 2
    errors = 0
    for arg in args:
        errors += check_episode(resolve_ep(arg))
    print(f"Total mismatches/errors: {errors}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
