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

### Stop point (usage limit, ~05:30)
- Thumbnails A/B x 5 languages: `node uno/video/ep01/make_thumbs.mjs` (Chromium, Devanagari shaped correctly) from
  hero frames `uno/video/ep01/b3d/thumb.py` -> uno/video/ep01/build/thumbs/. Not reviewed yet (check the Hindi lines).
- EN draft narration was still running in background (uno/video/ep01/build/tts.log, audio/ — tts.py resumes skipped
  segments). Next: `cbx_retake.py en`, `build.py uno/video/ep01 schedule`, then full 3D render.
- Sonnet MC subagent STOPPED mid-way: uncommitted `video/mc/src/lib/uno*.tsx`, `video/mc/src/scenes/uno01_*`,
  `video/mc/src/project.ts` changes — review/render each scene before committing.
- Gemini A (ep02 sketches) and B (ep02 sources) were still working; read Documents/PinByPin-agents/bridge/gemini-to-claude.md,
  verify (run tests / open URLs) before merging their branches uno/ep02-sketch, uno/ep02-sources.

### Resumed (~03:30 real clock; earlier "~05:30" stop time was also a guess)
- EN draft narration finished: 46 lines, 452.7 s. Retake pass (Whisper check, cbx_retake.py en) running -> then
  build.py schedule -> full 3D render of the 14 shots with real timing.
- Gemini work verified + merged: Ep2 parking-sensor sketches (uno/lessons/02-parking-sensor, ALL PASS re-run),
  SOURCES_EP2.md (3 primary-source claims spot-checked OK). Now running: A = sim LCD1602-I2C + 4x4 keypad (Ep5),
  B = SOURCES_EP3 (servo) + SOURCES_EP4 (serial/radar).
- Ep2 script draft v1: uno/video/ep02/make_script.py (31 segments, ~5 min, lesson_lint 0). Not reviewed.
- Thumbnails re-drawn in Chromium (Hindi shaped correctly now), variant B text kept clear of the chip.
- Sonnet MC subagent resumed to finish the uno01_* IDE scenes.
- ~04:20 (real clock): retake pass done (14 lines retaken; s30 lowest match 0.77 = number-heavy line, please listen), schedule
  496.1 s (8:16). Full 3D render of the 14 shots running (~4,900 frames, ~1.5-2 h, log uno/video/ep01/build/b3d_render.log).
  assemble.py now understands `ide:` scenes + script `mc_prefix` (uno01_*): `assemble.py uno/video/ep01 --check`.
- Merged (verified): sim lcd_i2c + keypad4x4 (Gemini A), SOURCES_EP3 + SOURCES_EP4 (Gemini B).
  **Needs Emin's OK later:** LiquidCrystal_I2C and Keypad libraries are not installed (needed for Ep5, small downloads).
- Ep2: HC-SR04 detailed model, circuit layout test (uno/video/ep02/b3d/layout_test.py, wiring = sketch pins), shot list.
- Running: Gemini A = Ep3 barrier sketches; Gemini B = SOURCES_EP5/EP6.
- ~04:50 (real clock): merged (verified) Ep3 barrier sketches (Gemini A, ALL PASS re-run) and SOURCES_EP5/EP6 (Gemini B).
  **Decision for Ep6 later:** MFRC522 inputs tolerate only VDD+0.5 V, the Uno drives 5 V SPI signals -> use a level
  shifter / resistor dividers, or say it plainly in the video (most tutorials skip it). Claude recommends showing the
  safe wiring.
- Ep2: 3D shot script written (uno/video/ep02/b3d/ep02_3d.py), stills reviewed and fixed (tracking side camera,
  lane light, echo shot). Ep1 full render still running (slowed by stills renders; GPU now left alone).
- ~05:45: **FIRST FULL DRAFT** uno/video/ep01/build/TASLAK/uno01_taslak_v1.mp4 (8:16, 106 MB) + 720p preview (15 MB, sent
  to Emin). Known: IDE scenes not yet retimed to the narration (Sonnet stopped mid-retime to save tokens; holds at scene
  ends), music = ESP32 placeholder, no dubs yet. Gemini A Ep8 Simon (tests PASS, not reviewed/merged) and B SOURCES_EP10/11
  (not reviewed/merged) are done and paused. Emin said "onay veriyorum" without saying what - asked which of: script,
  library downloads, Ep12 date, Ep6 level shifter.
- ~05:55: merged Ep8 Simon sketches + SOURCES_EP10/11 (verified). Low-token mode: no subagents, no image reviews until Emin replies.
- ~06:30: TR dub fit pass (17 lines shortened, worst x1.10), compose loudnorm -14 LUFS; TR + EN 720p previews sent. Remaining: IDE scene retime + bigger IDE window (Sonnet stopped), music, HI/PT/ES dubs, subtitles re-gen from new TR text.
- ~07:30: all 4 dubs narrated + fitted (TR worst x1.10, PT/HI fit, ES only s03 'Paso a paso.' +0.8 s). Low-match s30/s38 retakes = numbers / English quote vs ASR, accepted. Next needs Emin: IDE retime (token-heavy subagent, stopped on his concern), music, 'onay veriyorum' meaning.
- ~10:30: checked: all 30 uno01_* MC scenes ARE word-timed (atWord or hand times matched to uno01.json); no scene newer than its render, so draft v1 already has the retimed IDE scenes. Committed the missing timing/uno01.json. assemble --check: 44 runs, 496.4 s, 0 missing. Still open: music, Emin's review + 'onay veriyorum' meaning.
- ~10:45: Emin answered: 'onay veriyorum' = ONLY the library downloads (script, Ep12 date, Ep6 level shifter still open). Installed LiquidCrystal I2C 1.1.2 + Keypad 3.1.1; sim keypad model made a passive matrix (Keypad lib drives columns), new tests lcd_lib/keypad_lib, ALL PASS (61da7b4). Music: Emin wants a NEW track for Uno, Claude finds 3 no-attribution YouTube Audio Library candidates and sends short samples, Emin picks. Blocked: Chrome extension not connected.
- ~11:15: BUG fixed: tools/music.py windows() ignored per-segment music="results" flags, so draft v1 had music under the WHOLE episode; now Uno music = cold open (0-18.96 s) + outro only (ESP32 eps unchanged, all None). Downloaded 8 no-attribution Audio Library candidates (uno/video/assets/music_candidates, all instrumental per Whisper). Sent 3 audition clips (build/music_samples: A Intergalactic, B Revive The Light, C Sizzr). After Emin picks: copy pick to video/assets/music? NO - music.track() is global (ESP32 uses Lobby Time) -> add per-series track selection, then rebuild narration + dubs.
- ~11:45: MUSIC DECIDED (Emin: 'A or C, pick the best' -> Claude picked A): Uno track = Intergalactic (Alex Jones / Xander Jones, YouTube Audio Library, no attribution) at uno/video/assets/music/01_Intergalactic.mp3 (gitignored; source copy in music_candidates). Ep1 EN + 4 dubs being rebuilt with it (log build/music_rebuild.log). Ep2: EN narration done (31 lines, retakes; s09 'V C C' heard by Whisper as 'In BC, C' -> Emin should listen), schedule 298.2 s, full 3D render running (Blender pid 16008, BelowNormal).
- ~12:00: Ep1 rebuilt with Intergalactic (EN final + TR/HI/PT/ES dubs); TASLAK/uno01_taslak_v2.mp4 + v2_720p sent. Music only cold open + outro (gap rms 0.0077 in cold open, 0.0 mid). Ep2 render still running.
- ~16:30: Ep1 DRAFT v3 (TASLAK/uno01_taslak_v3*.mp4, sent): hook rework, codeCam zoom in 6 code scenes, 3% push-in on all 2D clips, x-ray camera travel, overlay RGBA/RGB freeze bug fixed (video/b3d/overlay.py). tools_pacing v2->v3: still>=3s 166s->48s, longest 9.2->4.8s, hook motion 4.35->7.57, cuts/30s 6->9, 1 cut per 15.5->12.7s, 140 wpm talking. Remaining: 3-5 s holds in setup dialog scenes (s15-s25), s08 slow line, ES/PT dub overflow lines, thumbnails review, Emin's script OK. Ep2: narration + schedule + all 14 3D shots rendered (not assembled yet; MC scenes for Ep2 not drawn yet).

### Stop point 30 Nov ~16:50 (Emin closed the session) — resume here
Done today (all pushed): Ep1 draft v3 (TASLAK/uno01_taslak_v3*.mp4, sent), music = Intergalactic, libs installed,
sim keypad/LCD real-library tests, music.py per-segment windows + per-series track, overlay RGBA/RGB freeze fix,
uno/tools_pacing.py, Ep2 narration + schedule + all 14 3D shots rendered, Ep11 cookie Shorts scheduled
(TR GYVjz68w2eM 1 Dec 17:00, EN ZzlJjV1rbu0 2 Dec 22:00), Ep12 metadata has the real Ep11 link.
NOT DONE yet:
1. YouTube (after Ep11 g_RVr4su9hI is public): Related video = Ep11 on GYVjz68w2eM + ZzlJjV1rbu0;
   Ep10 end screen video element -> Ep11. (Studio freezes while ffmpeg/python jobs run: suspend them first.)
2. Ep1 v3.1: board_known/board_unknown re-rendered with zoom + ES s03 retake are NOT in the video yet ->
   `assemble.py uno/video/ep01`, `build.py uno/video/ep01 compose`, `dub.py uno/video/ep01 tr|hi|pt|es`, tools_pacing.
3. Waiting for Emin: Ep1 script OK (listen to v3), Ep12 date (proposed Fri 4 Dec 17:00), Ep6 level shifter.
4. Ep2: MC/IDE scenes not drawn, not assembled; s09 'V C C' line needs a listen.
