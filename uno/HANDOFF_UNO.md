# Arduino Made Simple — handoff (read first)

## 30 Nov 2026, overnight (Claude, Emin asleep)

**Done and pushed (main):**
- ESP32 Ep01: first 27.4 s trimmed on YouTube (live, 10:08). YouTube shifted the captions itself; chapter times fixed
  in all 12 localized descriptions (API) + localize.json.
- ESP32 Ep11 `g_RVr4su9hI` scheduled 30 Nov 17:00 (full package: 12 subs/titles, 4 dubs, per-language thumbs, A/B C vs D,
  end screen). After 17:00: Ep10 end screen -> Ep11, upload the cookie-jar Shorts, re-run video/ep12/make_localize.py.
- Channel description rewritten (EN, generic channel identity, both series) + TR/HI/PT/ES translations, verified.
- Uno Ep1 sources verified: `uno/research/SOURCES_EP1.md` (Arduino docs-content + Help Center GitHub repos, WCH page).
- Uno Ep1 sketches: `uno/lessons/01-setup` (Blink, MyPattern heartbeat, HelloSerial) — all PASS in the simulator.
- Uno Ep1 script draft v1: `uno/video/ep01/make_script.py` -> script.json (46 segments, EN + TR, lesson_lint 0 warnings,
  ~8.5 min). **Needs Emin's review.** Shot list: `uno/video/ep01/SHOTS.md`.
- 3D: UNO R3 model (published dimensions, PCB traces/vias, no logo), clone variant (CH340G + TQFP 328P), USB-B
  cable, navy grid mat (Emin's pick), studio light. 14 shots scripted in `uno/video/ep01/b3d/ep01_3d.py`
  (stills: `uno/video/ep01/b3d/build/stills/_sheet.jpg`).
- Benchmark of high-bar animated explainers + 3D quality bar: `uno/research/bench/BENCHMARK.md` (applies to BOTH series).
- Gemini (Antigravity) helpers, verified by Claude before merge:
  - A (gemini-4-hydrogen-xhigh): simulator HC-SR04 + servo/pulse/frequency checks + tests — merged, ALL PASS re-run.
  - B (gemini-4-hydrogen-high): Ep1 HI/PT/ES dub texts (length ratio <= 1.01), 7 subtitle languages, 12-language
    titles/descriptions (draft) — merged after one Spanish meaning fix (s41).
  - Next (running): A = Ep2 parking-sensor sketches + sim tests; B = Ep2 sources (HC-SR04 datasheet, pulseIn/tone).
- Sonnet subagent: Arduino IDE 2 screens re-drawn in Motion Canvas (`video/mc/src/scenes/uno01_*.tsx`) — in progress.

**Waiting for Emin:**
1. Read/listen to the Ep1 script (draft narration in the cloned voice is being generated: uno/video/ep01/build/audio).
2. Look at the 3D stills sheet; say what feels off.
3. Ep12 date (proposed Fri 4 Dec 17:00).

**Known gaps (Claude's own list):** cable x-ray shot composition, laptop shot still weak, HC-SR04 model simple,
MC IDE scenes unreviewed, no music/sfx pass yet, Ep1 thumbnail not made.
