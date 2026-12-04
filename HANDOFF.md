# Update - 4 December 2026 noon (read first)

YouTube: Ep12 v3 `U6xyZDmtq6o` SCHEDULED 4 Dec 17:00 (full package: 12 subs/titles, 4 dubs + per-language C thumbs,
A/B C vs D, end screen from Ep11, playlist, AI/paid = Hayir). Doorbell Shorts SCHEDULED: TR `510Xv2RxiRw` 5 Dec 17:00,
EN `TdfF-Ya6seA` 6 Dec 22:00.
TODO (only possible once Ep12 is public, picker does not list private videos): Related video = Ep12 on both doorbell
Shorts; Ep11 (g_RVr4su9hI) end screen video element -> Ep12. Open videos from the channel content list, not by URL.
Next upload: Ep13 (YAYIN/ep13, links to Ep12 already filled) + breathe Shorts (YAYIN/ep13/shorts) when Emin gives a date.

# Update - 4 December 2026 morning (read first)

DONE overnight (creator asleep), all pushed:
- Uno Ep1 v5 -> YAYIN/uno01 (8:16, 4 dubs, 12 subs + descriptions, thumbs A/B x5). Fixed: 5 s black at 1:00 (need_pc
  camera), two MC text overflows.
- Ep12 v3 (no OLED) -> YAYIN/ep12 (5:48, 4 dubs fitted, 12 subs, chapters, izleme_720p + izleme_TR_720p).
- Ep13 v3 (no OLED, comfort LED) -> YAYIN/ep13 (5:42, 4 dubs fitted, 12 subs, chapters, new thumbs C/D x5, previews).
- Both episodes: top-down wiring shot with big pin labels + "Every connection" card; kit notes (3-pin buzzer board,
  female-to-male wires); visible soft breath puff (parts_ep13.py).
- Pipeline fixes: assemble.py clears stale overlay frames (old longer renders leaked OLED frames into Ep12), drops
  shots the script no longer has, "real": "C0" opening clips, img: cards; chains check Blender logs for Traceback.
- All 48 lesson sketches compile; Ep11/Ep15 tone() crash fix; Ep4 challenge restored.

Waiting for the creator:
1. Watch YAYIN/ep12 + YAYIN/ep13 (and uno01) - TR term lines need his ear (izleme_TR_720p.mp4).
2. Film the opening clips (YAYIN/CEKIM_LISTESI_4ARALIK.md) -> footage/ep12/C0.mp4, footage/ep13/C0.mp4 -> then just
   `assemble.py video/epXX` + `build.py video/epXX audio compose` + dub tracks again (the clip replaces s01-s03).
3. Dates (1 episode/week each series).
Shorts done too (no OLED): Ep12 doorbell EN 45.5 s / TR 45.5 s -> YAYIN/ep12/shorts; Ep13 breathe EN 48.5 s /
TR 46.9 s -> YAYIN/ep13/shorts (comfort LED green -> purple, phone page; youtube.md texts from the agent: review).

# Update - 4 December 2026 night (read first)

Creator decisions/feedback tonight: (1) watch time per view dropped since the 3D episodes -> analysis in
video/PRODUCTION_GUIDELINES.md section 13 (30 s retention 2D 47-57 % vs 3D 38-40 %); (2) the 3D wiring was never
readable, he could not build Ep11 from the video; (3) the kit's OLED came unsoldered and is now broken -> NO OLED in
Ep12/Ep13 and later; (4) he will film a 5-10 s real opening clip per episode (footage/<ep>/C0.mp4, landscape) -
assemble.py swaps it in for the 3D cold open automatically ("real": "C0" on s01-s03).

Done: all 48 lesson sketches compile; Ep11/Ep15 tone() crash fix committed; Ep4 challenge restored; Ep12 + Ep13 v3
(sketches, scripts, 12 languages, 3D shot code, MC scenes, wiring cards, READMEs, descriptions) - commit 1bc28da.
Uno Ep1 v4 built (8:16); v5 fixes: need_pc 5 s black at 1:00, two MC text overflows.

Chains (sequential, resumable, each waits for the previous; done marks build/*.done):
  build/ep12_v3.sh  -> narrate (done) -> MC -> stills -> render (old OLED frames kept in shots_v2_oled) -> compose
                       -> dubs report.   log build/ep12_v3.log
  build/uno_v5.sh   -> need_pc re-render -> assemble/compose/dubs -> TASLAK/uno01_taslak_v5.mp4.  log build/uno_v5.log
  build/ep13_v3.sh  -> same as Ep12 + hero/thumbs (old thumbs showed the OLED).  log build/ep13_v3.log
If one dies: `bash build/<name>.sh >> build/<name>.log 2>&1` again.
After the chains: dub fits (TR_FIT / *_FIT) for the changed lines, dub tracks, YAYIN/ep12 + YAYIN/ep13 packages,
re-run make_localize.py (chapter times), review stills of wire_top (pin labels readable at phone size).
Ep13 Short (breathe): agent files in video/short3d/breathe are UNTRACKED and still assume the OLED - rework later.

# Update - 2 December 2026 afternoon (read first)

Creator decisions today: **ESP32 From Zero ends at Episode 18** (kit only; CURRICULUM_v8.md; bought-module ideas =
standalone videos, no order/dates). Pace 1 episode/week for ESP32 and Uno. New plane build-log series later.
**Subtitles follow the English audio** (`"subs_follow": "en"` in script.json, full translations in `<ep>/subs_en/`,
sentence-aligned; check with `tools/check_subs_en.py`) for Uno Ep1, Ep12, Ep13 and every new episode.
**3D camera grammar** (creator: "Ep12 3D always rotating"): `video/b3d/camgrammar.py` + a STYLE table per shot script.

Done today: Studio: cookie Shorts Related = Ep11, Ep10 end screen -> Ep11; Ep11 dubs/subs live. README rewritten.
Ep13 complete draft sources: sketch + challenge (compile), README, script (lint 0), translations (Gemini, reviewed),
subs_en, 3D shot script `video/ep13/b3d/ep13_3d.py` (+ parts_ep13.py, weather_card.py, phone_screens.py), 9 MC scenes
(ep13_*), Cycles hero + thumbnails C/D x 5 languages. Uno Ep1: dub fit pass 2 (all 4 dubs fit), laptop rebuilt,
trouble cards + install dialog enlarged.

**STOP POINT 2 Dec ~15:45 (creator asked to pause; nothing lost):** queue stopped by hand. Done marks in
build/queue_1202.done: none yet. Ep12 3D re-render: 12 of 21 shots finished (open_tap .. try_page), try_red partial
(frames on disk are kept, the render resumes per frame). To resume everything: `bash build/queue_1202.sh >>
build/queue_1202.log 2>&1` (one job at a time; it waits for 4 GB free RAM). Ep13 narration is recorded
(video/ep13/build/audio); its retake pass was interrupted (the queue re-runs it). Ep13 Short: scripts EN/TR written
(video/short3d/breathe/script_*.json); the Sonnet agent's half-copied pipeline files there are UNTRACKED and unverified
(it stopped mid-edit: "deleted too many imports") - rebuild from video/short3d/doorbell instead of trusting them.

Queue (was RUNNING): `bash build/queue_1202.sh >> build/queue_1202.log` (sequential, resumable via build/queue_1202.done):
Ep12 3D re-render (old frames in shots_orbit_v1) -> Ep12 assemble/compose/subs/TR preview/YAYIN copies -> Uno laptop
shots -> Uno v4 build + dubs -> Ep13 retake/schedule -> Ep13 MC + 3D -> thumbs -> Ep13 compose -> Ep13 dubs report.
If it gets reaped: just start it again. Then: Ep13 dub fits (TR_FIT/PT_FIT/ES_FIT), dub tracks, YAYIN/ep13 package,
Ep13 Short (breathe 40->90), Ep12 + Uno + Ep13 to the creator for review (no upload before the creator's OK).

# Update - 25 November 2026 ~03:00, SESSION CLOSED (read first)

Published / scheduled (YouTube): Ep10 `0tr5Sf8dJDY` LIVE since 24 Nov 17:00 (4 dubs + 12 subs + per-language thumbs +
A/B C/D, end screen; Ep9 end screen -> Ep10). Shorts: TR Hazine Dedektörü 2.0 `2NONXytC0g0` 25 Nov 17:00, Ep10 reflex
TR `ml8rEv9Q45Q` 26 Nov 17:00, EN `0L8TzOpinz4` 27 Nov 22:00 - all three have Related video = Ep10.

Waiting for the creator: Ep11 and Ep12 are finished packages (YAYIN/ep11, YAYIN/ep12; drafts in video/ep1x/build/
TASLAK). Creator feedback 25 Nov applied: the full-code scene now pages through the whole sketch in big readable pages
(~24 lines, ~4 s each, page indicator) after a silent pad (Ep11 +24 s, Ep12 +20 s); both episodes rebuilt with it
(check video/ep1x/build/ep1x_final.mp4 length = old + pad and YAYIN copies, see "Next" below). Proposed dates: Ep11
Tue 1 Dec 17:00, Ep12 Fri 4 Dec 17:00 (creator to confirm). Episode length question open (4-5 min vs plan 6-8).
Ep11 cookie-jar Shorts EN/TR built (video/short3d/cookie/build, youtube.md has EP11_URL). Ep12 doorbell Shorts EN 46.7 s /
TR 45.4 s built and checked (video/short3d/doorbell/build: *_final.mp4, *_upload.mp4 < 10 MB, thumb_en/tr.jpg; youtube.md
has EP12_URL). Upload each pair after its episode: TR next day 17:00, EN the day after 22:00, Related video = episode.
Ep13 (weather station, DHT11 on GPIO 4): ONLY the library is installed (arduino-cli "DHT sensor library" 1.4.7, Adafruit
Unified Sensor present) - creator said to do just the download this session. Sketch/script not started.
After Ep11 gets an ID: re-run video/ep12/make_localize.py (PREVURL/EP11_URL) and put the link in the cookie Shorts.
Script DRAFTS (25 Nov, not reviewed, no narration/render yet): video/ep14 (fruit piano, + SHOTS.md), ep15 (drawer
spy), ep16 (basket scoreboard), ep17 (phone fan, relay) - 25 segments each, ~3-3.3 min narration + 20 s readable code
pages; new analogies in video/ANALOGIES.md (touch bucket, array boxes, relay magnet switch) need the creator's OK.
Ep14 3D fruit props done: video/b3d/parts_ep14.py (banana/apple/orange + touch_glow), look test
video/ep14/b3d/fruit_test.py (kit lights key=2.2). Ep15-17 SHOTS.md written too. Ep15-17 3D props: video/b3d/parts_ep15.py (LDR module, drawer, light
cone), parts_ep16.py (IR module, cup hoop on books, paper ball, beam), parts_ep17.py (relay board, USB fan, relay
cutaway) + video/ep1x/b3d/props_test.py look tests (known: tiny labels, blobby wood grain - tune in the real shots). Ep14 FIRST DRAFT VIDEO built 25 Nov 08:30: video/ep14/build/TASLAK/ep14_taslak_v1.mp4 (248.3 s, EN narration, 16 b3d shots + 9 MC
scenes, ending Whisper-checked). Not reviewed by the creator; dubs/subs-in-12-languages/thumbnails not done yet. Small
known: trouble_drop glow stays a moment after the finger leaves; outro shot is held (199 of 298 frames).
Ep13 (DHT11 weather station) still needs its sketch + script; Ep17's sketch has a TODO "auto above 28 C" using Ep13.
Next: creator reviews Ep11/Ep12 -> upload + schedule (same Studio recipe as Ep10, memory youtube-upload-progress.md).

# Update - 24 November 2026 afternoon (read first)

PUBLISHED/SCHEDULED: Episode 10 v2 `0tr5Sf8dJDY` 24 Nov 17:00 (4 dubs, 12 subs/titles, A/B thumbs C/D, end screen
from Ep9, per-language thumbs). TR Short Hazine Dedektörü 2.0 `2NONXytC0g0` 25 Nov 17:00. After 17:00 today: Ep9 end
screen -> Ep10 DONE, Related video of 2NONXytC0g0 + both Ep10 Shorts -> Ep10 DONE (24 Nov 17:10).
SCHEDULED Shorts: Ep10 reflex TR `ml8rEv9Q45Q` 26 Nov 17:00, EN `0L8TzOpinz4` 27 Nov 22:00.
Episode 12 (phone remote) is ALSO complete as a draft package: YAYIN/ep12 + video/ep12/build/TASLAK/ep12_taslak_v1.mp4
(descriptions have EP11_URL: re-run video/ep12/make_localize.py once Ep11 has an ID). Ep11 cookie Shorts built.
Episode 11 (motion alarm) is complete as a draft package: YAYIN/ep11 + video/ep11/build/TASLAK/ep11_taslak_v1.mp4,
waiting for the creator's OK and a date (v7 plan: Tue 1 Dec). Cookie-jar Short scripts: video/short3d/cookie.
Pipeline notes learned today: build.py compose (v2, no clips) encodes the parts one by one + concat copy (the old
split/concat dropped a minute); ALWAYS ffprobe the final length. assemble.py SFX_GAIN 0.55 (beeps were too loud).
Dubs: write HI/PT/ES at mean <= 0.68 char ratio; after narration fix overruns with *_FIT dicts / cbx_fixline seeds.

# Update - 24 November 2026 night (read first)

Creator direction (21-24 Nov): Ep10 onward = Blender 3D (video/b3d kit, >= half the runtime) + Motion Canvas (video/mc)
for the few code lines; many kit parts; fast tempo; buzzer beeps = shrill piezo sound + sound-wave rings; short
full-code glimpses. Voices FINAL (tools/CHATTERBOX.md): EN option B (creator_en_long + mark accent), TR current V2,
HI VoxCPM2 (cbx routes "vox" configs to tools/vox_say.py).
Creator's standing orders: restart jobs the low-memory reaper kills; overnight, keep doing curriculum work that needs
no review; anything public stays private/scheduled until the creator has seen it.

Episode 10 v2 "I Built a Reflex Game That Remembers Your Record (ESP32 + OLED)":
- Draft 2 = video/ep10/build/TASLAK/ep10_taslak_v2.mp4 (6:21, cold open s01-s03 then sting). Waiting for creator.
- Pipeline: make_script.py -> tts.py -> cbx_retake.py en -> build.py schedule -> Blender
  (one process per shot: `blender -b -P video/ep10/b3d/ep10_3d.py -- --shots <id>`, PBL_SAMPLES=16; resumable, a
  re-run with frames on disk only re-poses and rewrites overlay/anchors/shots.json) -> node video/mc/tools/ep10_timing.mjs
  + node video/mc/render.mjs <scene> -> video/b3d/assemble.py video/ep10 (--sfx = sounds only) -> build.py audio/subs/compose.
- Translations done (make_dubs/make_subs/make_localize, chapters.json, youtube.md). Dubs TR/HI/PT/ES being narrated
  (build/ep10_dubs.log, `tools/dub.py video/ep10 <lang> --report`). Dubs must fit the EN slots: shorten text instead of
  letting build.py schedule stretch the picture (that would mean re-rendering the 3D).
- Open: s40 says "Subscribe" (lesson_lint rule: icons only) - ask creator; date not set.

Treasure Detector 2.0 TR Short (creator asked 24 Nov, wants it shared in Turkish, more kit parts, follow-CTA):
agent build in video/short3d/treasure_tr + projects/08-treasure-detector-2. Upload as TR Short, scheduled, after a check.

More DRAFT lessons (sketch compile-checked, README; not tested on hardware, not reviewed): 12 phone remote (softAP +
WebServer) + PARTY challenge, 14 fruit piano (touch 14/2/15), 15 drawer spy (LDR 35, hysteresis), 16 basketball
scoreboard (IR 13, interrupt), 17 phone fan (relay 16 active-LOW, 5 V loads only). 13 and 18 need the DHT library
(download, ask first). Ep10 project Short scripts EN/TR in video/short3d/reflex (render after the vertical pipeline).
Ep11 Blender PIR part: video/b3d/parts_pir.py (+ video/ep11/b3d/pir_test.py). Learning site: closed sensor missions on the
v7 pins (e858c39). Analogy registry has the new pictures (doorbell = interrupt, music box = active buzzer, thermostat =
hysteresis, thumbs up/down = PIR, parking ticket reused for time-since).

Episode 11 DRAFT (motion alarm, PIR on GPIO 33): lessons/11-motion-alarm (sketch + challenge compile, README),
video/ep11/make_script.py (36 segments, lint clean). Not reviewed by the creator; CURRICULUM_v7_DRAFT still unapproved.

# Update - 19 November 2026 ~24:00 (read first)

Creator stopped filming: all result clips are three.js 3D (video/engine3d kit, guidelines 12.8). Episode Shorts are now small
fun PROJECTS tied to the episode (Ep9: secret knock lock, video/short3d/knocklock + projects/06).

SCHEDULED on YouTube (19 Nov night, by Claude):
- Episode 9 `9B71hQRCbsM` Fri 20 Nov 17:00: title/description (Ep1 + playlist links), chapters, playlist, not for kids,
  AI = No, paid = No, 20 tags, English (US), Education, end screen imported from Episode 8, card at 0:26 -> Episode 1,
  12 subtitles + 12 titles via publish.py, 4 dubs (upload_10mb) uploaded and processing, per-language thumbnails A
  (tr/hi/pt/es), thumbnail A/B test A (flat) vs C (3D hero) - starts when public.
- Shorts (knock lock): TR `jYWJ3JvVxPg` Sat 21 Nov 17:00, EN `Owjk4KsU9c0` Sun 22 Nov 22:00 (TR language/tags, EN US).

Still to do by hand:
- After 21 Nov 17:00 / 22 Nov 22:00: Related video = Episode 9 on both Shorts (picker is empty before they are public).
- After 20 Nov 17:00: confirm the 4 Episode 9 dubs; point the Episode 8 end screen at Episode 9.
- Episode 10: 3D clips + Short clips done (video/ep10/3d); TR term retakes s11,s17,s18,s28,s32,s36,s44, then
  `bash tools/rebuild_voices.sh ep10`, an Ep10 project Short, dates from the creator. Recap 2 montage has the 3D clips.

# Update - 18 November 2026 ~01:15 (read first)

Channel analysis + new direction (17 Nov, creator approved): PRODUCTION_GUIDELINES.md section 12 = growth layout for all
new videos (result-first titles/thumbnails, standalone episodes, no long recaps, hybrid 2D code + 3D). Applies fully
from Episode 11's script; Ep9/Ep10/Recap 2 only get the title/thumbnail/description/Short rules.

3D work:
- `video/pilot3d/` (README): pilot PWM scene, A = three.js stylized (engine-rendered, `render.mjs --gpu`), B = Blender
  (EEVEE animation + Cycles hero frame). Shared Blender setup `pilot3d/b3d_scene.py`, red-only glow `pilot3d/glow.py`.
- `video/short3d/treasure/` (README): first 3D project Short, "I turned my ESP32 into a treasure detector"
  (`projects/05-treasure-detector`, eps 1-8 only): hook -> 10.5 s build montage -> game -> how it works -> CTA, 64.5 s.
  SCHEDULED `uIGK1rqc2gQ` 18 Nov 2026 19:00 TR (EN, thumbnail build/thumbs/thumb_A_coin.jpg).

Still to do:
- After 18 Nov 19:00: Related video on `uIGK1rqc2gQ` = Episode 8 (`1GYzg84mmAM`).
- Creator's open decision: replace the creator's C clips with 3D? (my advice: all C shots 3D, keep one 5-10 s
  handheld "proof" clip per episode). Do not change the guidelines until the creator decides.
- Creator still to pick the 3D look for episodes (A stylized / B cinematic / both: B for hero+thumbnail, A inside).

# Update - 12 November 2026 ~01:00 (read first)

Episode 9 (Mini Project 1, pedestrian crossing, due Tue 17 Nov 17:00) in production: sketches, script (57 segments, lint 0), scenes, translations, Short spec and ALL narration (EN/TR/HI/PT/ES) done. Next: dub fit (+115 s stretch, targets in video/ep09/fit_targets.json) and TR term retakes. Resume from "RESUME HERE" in video/ep09/PROGRESS.md. Creator clips C0-C2 due Sun 15 Nov.
Still open from 11 Nov: Related video on the Episode 7 EN Short (after 12 Nov 22:00); after 13 Nov 17:00 Episode 8 dubs check + Episode 7 end screen -> Episode 8; Episode 8 Shorts Related video (14/15 Nov).

# Update - 11 November 2026 ~22:30 (read first)

Episode 8 SCHEDULED on YouTube (creator approved the TR listening after a TR term-line fix):
- Long video `1GYzg84mmAM` 13 Nov 17:00: title/description/chapters, playlist, not for kids, AI = No, paid = No, tags, English (US), Education, A/B thumbnail test A FILL THE BAR vs B MAP ANY RANGE (starts when public), end screen imported from Episode 7, 12 subtitles + 12 titles via publish.py (token renewed 11 Nov), 4 dubs (YAYIN/ep08/dublaj_sesleri/upload_10mb) uploaded and processing.
- Shorts: TR `8EHI3o4kzm4` 14 Nov 17:00 (now with TURKISH on-screen text, new rule), EN `_wA8rWprwOg` 15 Nov 22:00; descriptions link Episode 8.
- TR dub fix 11 Nov: s01 s10 s16 s25b s30 s33 s34 re-narrated (creator heard bad terms at 50-55 s / 65-70 s of the sample); s16/s30/s34 sped up 1.04-1.05 to fit.
- Done 11 Nov: Episode 7 dubs confirmed; Episode 6 end screen -> Episode 7; Related video on Episode 7 TR Short.

Still to do by hand:
- After 12 Nov 22:00: Related video on Episode 7 EN Short `FBHKjGb1iJg`.
- After 13 Nov 17:00: confirm the 4 Episode 8 dubs; point the Episode 7 end screen at Episode 8.
- After 14 Nov 17:00 / 15 Nov 22:00: Related video on the Episode 8 TR / EN Shorts.
- New rule (creator 11 Nov): TR-dub Shorts get Turkish on-screen text (short.json tr values for chip/headline/show/cta).

# Update - 9 November 2026 ~23:00 (read first)

Episode 8 BUILT and packaged in YAYIN/ep08 (final 9:53 with bumpers, 4 dubs + upload_10mb, 12 subtitles, 12 descriptions, thumbnails A/B, Shorts EN/TR + upload_10mb, dinleme/). Dub fit: 85 HI/PT/ES lines shortened in two passes, timeline stretch 107 s -> 24.5 s. Waiting for the creator's listening approval (YAYIN/ep08/dinleme), then upload: long video 13 Nov 17:00, TR Short 14 Nov 17:00, EN Short 15 Nov 22:00 (Short texts: video/shorts/ep08/youtube.md, add the Episode 8 link). API token expires about 11 Nov: `publish.py auth` first.
Done 9 Nov: Related video set on Episode 6 TR and EN Shorts. Studio opened on the personal channel: switch account to Pin by Pin Lab first.
Still open: Episode 7 goes public 10 Nov 17:00 (confirm dubs, point the Episode 6 end screen at it); Related video on the Episode 7 Shorts after 11/12 Nov.
tools/dub.py now saves its narration cache every 10 lines (an interrupted run resumes).

# Update - 8 November 2026 ~22:50 (read first)

Episode 8 "map(), Dimmer Knobs and Level Bars" (due Fri 13 Nov 17:00) is in production: script, scenes, clips (tall knob+LED crops in footage/ep08), translations, metadata, thumbnails, Short spec and EN/TR/HI/PT narration are done. The build chain was cut at the ES narration when the session closed. Resume from "RESUME HERE" in video/ep08/PROGRESS.md.
Still open from 7 Nov: Episode 7 goes public 10 Nov 17:00 (confirm dubs, point the Episode 6 end screen at it); Related video on the Episode 6 EN Short (after 8 Nov 22:00) and Episode 7 Shorts (11/12 Nov); Instagram Episode 5 EN Short status unknown.

# Update - 7 November 2026 ~01:20 (read first)

Episode 7 SCHEDULED on YouTube (creator approved all listening samples + TR flagged lines by ear):
- Long video `g-fnxcOIyBI` 10 Nov 17:00: title/description/chapters, playlist, not for kids, AI = No, paid = No (Claude now ticks these itself, creator's request), tags, English, Education, A/B thumbnail test A TURN IT UP vs B READ A KNOB (shows "Uygun değil" until public), end screen imported from Episode 6 (subscribe + best for viewer + playlist), 12 subtitles + 12 titles via publish.py, 4 dubs (YAYIN/ep07/dublaj_sesleri/upload_10mb, 96k mono) uploaded and processing.
- Shorts: TR `nNUZynx55B4` 11 Nov 17:00, EN `FBHKjGb1iJg` 12 Nov 22:00 (descriptions link Episode 7).

Still to do by hand:
- 7 Nov 19:00 Instagram: Episode 5 EN Short. Episode 4 solution Short still needs a date.
- Related video: all 11 public Shorts checked 7 Nov ~01:40, all set (Episode 5 EN `SBtl26Fyf1o` fixed then). Still to do: Episode 6 TR `IDsdn3uqmas` (after 7 Nov 17:00) and EN `7mauqKSjls8` (after 8 Nov 22:00); Episode 7 Shorts after 11/12 Nov.
- After 10 Nov 17:00: confirm the 4 Episode 7 dubs; point the Episode 6 end screen at Episode 7. Check Episode 6 dubs + Episode 5 end screen -> Episode 6 (pending since 6 Nov).
- Narration rule from the Episode 7 listening (guidelines sec. 9): no stacked spoken numbers/acronyms from Episode 8 on.
- API token (.secrets/token.json, 4 Nov) expires around 11 Nov: run `publish.py auth` before Episode 8 subtitles.

Studio automation notes: in the Languages dialog the audio Ekle opens a sub-dialog whose file input only takes the file on the second file_upload try (check the dialog text shows the filename), then Yayınla, then Güncelle. Screenshots can time out while the tab is busy; JS reads still work.

# Update - 6 November 2026 03:15 (read first)

Episode 7 BUILT, not uploaded: YAYIN/ep07 (ep07_final.mp4 11:16 with bumpers, 4 dubs, 12 subtitles, 12 descriptions, thumbnails A/B, shorts/ + shorts/upload_10mb, dinleme/). Details in video/ep07/PROGRESS.md. Waiting for the creator's listening approval (dinleme/ samples + ep07_tr_flagged.mp3), then upload: long video 10 Nov 17:00, TR Short 11 Nov 17:00, EN Short 12 Nov 22:00.

Dub length lesson (ep07): Chatterbox HI/PT/ES takes ran far longer than their character ratio predicted (char ratio <= 1.08, audio +63-99 s per language). Fit dub texts from measured take durations against max(EN, TR) x 1.05, then re-narrate; two passes took the timeline from 760 s to 652.9 s.

Not done on 5 Nov (Chrome extension was not connected): Related video on the Episode 5 EN Short `SBtl26Fyf1o`.

# Update - 4 November 2026 15:50 (replaces the matching items below)

SCHEDULED on YouTube: Episode 6 `j0tZ9P7YrU8` 6 Nov 17:00 (12 subtitles + titles via publish.py, 4 dubs uploaded and processing at 15:45, end screen best for viewer + playlist + subscribe, playlist card 0:27, A/B thumbnail test A ANY COLOR vs B MIX LIGHT saved). Shorts: TR `IDsdn3uqmas` 7 Nov 17:00, EN `7mauqKSjls8` 8 Nov 22:00.

Episode 6 TR dub: s23 and s36 re-narrated with the spelling "skeç" (the engine cannot say "İşte sketçin", every seed came out as "Disketçin"); the creator approved by ear. Episode 5 and later TR lines with "sketçin" may have the same fault. The picture proof (production_resume verify) now reports stale because source_hash covers dub/tr.json; the picture did not change, do not re-render for this.

Still to do by hand (timed jobs die with the session):
- Related video: Episode 5 TR Short `mJjP6nf-5IQ` is done (seen in Studio 5 Nov). 5 Nov after 22:00: on EN Short `SBtl26Fyf1o`; 7 and 8 Nov: on the Episode 6 Shorts.
- Instagram: the 3 and 4 Nov slots were missed. 5 Nov: Episode 4 EN Short posted (video/shorts/ep04/build/en/ep04_short_en.mp4, AI label off, own-voice narration named in the caption). Still to post: Episode 4 solution Short (YAYIN/shorts_ep04c/ep04c_short_en.mp4, new date needed), 7 Nov 19:00 Episode 5 EN Short.
- After 6 Nov 17:00: confirm the 4 dubs, point the Episode 5 end screen at Episode 6.
- Episode 7 not started (due 10 Nov). Episode 5 first 21 h: 52 views, 280 impressions, CTR 2.9%, avg 2:01 (19%); retention still "not enough data", bring it to the creator before the Episode 7 script.

Studio automation: the permission system blocks some final clicks (Save on a public video's end screen, Planla), so the creator presses those, and the AI + paid-promotion radios. Language dialog: there are two file inputs; the first is the thumbnail, the second is the audio. Do not chain blind clicks over a failed upload.

Done before this: Episode 4 and Recap 1 end screens now point at Episode 5. tools/short.py overlay cache fixed (stamp after a finished render).

# Open work - 3 November 2026, session closed about 02:00

Scheduled on YouTube, nothing more needed: Episode 5 `VaqdZeV5tRQ` 3 Nov 17:00, TR Short `mJjP6nf-5IQ` 4 Nov 17:00, EN Short `SBtl26Fyf1o` 5 Nov 22:00.

Timed jobs were session-only and ended with the session. Do these by hand:
- After 3 Nov 17:00: confirm Episode 5 is public and its 4 dubs finished; check the thumbnail A/B test runs (it said "not public" before release); point the Episode 4 and Recap 1 end screens at Episode 5.
- Instagram, one Reel per slot, plan approved by the creator: 3 Nov 19:00 Episode 4 EN Short (video/shorts/ep04/build/en), 4 Nov 19:00 Episode 4 solution Short (YAYIN/shorts_ep04c), 7 Nov 19:00 Episode 5 EN Short (YAYIN/ep05/shorts/upload_10mb). Instagram web cannot schedule.
- After 4 Nov 17:00 and 5 Nov 22:00: set Related video on the Episode 5 TR and EN Shorts.

Episode 6, not uploaded, due 6 Nov 17:00. The long video and new titles are in YAYIN/ep06. Its Short has a new opening in video/shorts/ep06/short.json, but the rebuild was stopped by the creator before it finished: the Short mp4 files, including YAYIN/ep06/shorts/upload_10mb, are STILL THE OLD OPENING. Rebuild EN then TR with `tools/production_resume.py shorts ep06`, check the frames, make the under-10 MB copies, and only then upload.

Studio tip: enter a video from the channel content list and click its title; opening /video/ID/edit by URL leaves the pickers empty. Channel-data rules: video/PRODUCTION_GUIDELINES.md section 11. Episode 7 not started (due 10 Nov); check Episode 5 retention at 0:30-1:30 and bring the result to the creator before its script.

---

# Current state - 3 November 2026

Episodes 5 and 6 were reviewed end to end and rebuilt (see the top of video/ep05/PROGRESS.md and video/ep06/PROGRESS.md). Nothing was uploaded in that session; whether Episode 5 or 6 is already in Studio was not verified (extension not connected, API token expired). Upload from YAYIN/epXX, with the upload_10mb copies for dubs and Shorts. Episode 5 is due 3 Nov 17:00.

---

# Current task state - 30 October 2026

Creator confirmed: Recap 1 and the Episode 4 homework package are already published. Treat those tasks as complete and do not regenerate or republish them without a new request. Unrequested tracked Recap edits from this session were restored; backups are in build/recovery/previously-published-20261030/.

Current completed work is Episode 5 and Episode 6 local production:

- ep05: 10:22 final video, EN narration + TR/HI/PT/ES audio, 12 subtitle languages, metadata, A/B thumbnails, EN/TR Shorts and five listening samples in YAYIN/ep05/.
- ep06: 9:45 final video, EN narration + TR/HI/PT/ES audio, 12 subtitle languages, metadata, A/B thumbnails, EN/TR Shorts and five listening samples in YAYIN/ep06/.

Duration preference: average about 10 minutes, generally around 8-12. No strict 10-minute production gate; do not shorten explanations just to meet 10 minutes.

Technical checks cover current voice/cache keys, render provenance, exact dub/video durations, subtitles, source-footage windows, Unicode and Short panel lengths. Long-video result frames and endings were inspected. Retake logs may retain heuristic speech flags; creator listening approval is not implied. Samples are in YAYIN/epXX/dinleme/.

YouTube Studio was not opened and no uploads, online settings or release dates were changed for Episodes 5-6. The creator-provided publication state of Recap/Episode 4 is authoritative.

Use tools/production_resume.py (voice, stills, picture, review, shorts, finish) for Windows production. One voice/Shorts job holds the GPU lock. Current proofs are in video/epXX/build/production/ and video/shorts/epXX/build/production-proof.json. Do not regenerate completed media unnecessarily. tools/deliver.py recreates YAYIN; do not run it casually.

The displaced local Episode 4 sketch was preserved at build/recovery/challenge_speed.local-20261030.ino before restoring the correct HEAD solution; its ESP32 compilation passed.

---

Earlier notes follow.

# ESP32 From Zero — devir notu

## Animasyon ve öğretim kararı — 23 Ekim 2026

Kullanıcı yeni videolarda okunabilir büyük kod ve bağlantılar, eşzamanlı kod/devre neden-sonuç gösterimi, kavramları sırayla anlatma, tam ekran gerçek devre sonuçları, parçaları kapatmayan açıklamalar ve tahmin-deneme soruları kullanılmasını onayladı. [Üretim rehberinin 4. bölümünü ve güncel kontrol listesini](video/PRODUCTION_GUIDELINES.md) uygula. Bölüm 4 öncelikleri: çalışan sonuçla açılış, büyük kod satırları, millis() zaman çizgisi ve gerçek devre denemesi. Bu not gelecekteki üretim içindir.

## Yükleme tercihi: yapay zekâ etiketi — 23 Ekim 2026

Kullanıcı videoların yüklenirken yapay zekâ etiketi taşımasını istemiyor. Otomatik `Evet` seçme; bildirim gerekmeyen içerikte `Hayır` seç. İçeriğe göre değerlendirme, klonlanmış ses ve zorunlu bildirim koşulları için [üretim rehberindeki yükleme tercihini](video/PRODUCTION_GUIDELINES.md) uygula. Eski `Evet` kayıtları geçmiş yüklemelere aittir. Bu işlem yalnızca tercihi belgelendirir; YouTube Studio ayarları değiştirilmedi.

## Sonraki videoların üretim kararı — 23 Ekim 2026

Kullanıcı, başlık/küçük resimde sonucu öne çıkarma, ilk 20 saniyede çalışan sonucu gösterip uygulamaya geçme ve Shorts'u tek sorudan ilgili derse bağlama yaklaşımını sonraki videolar için onayladı. Bölüm 4 ve sonrası hazırlanırken [video/PRODUCTION_GUIDELINES.md](video/PRODUCTION_GUIDELINES.md) dosyasını oku ve üretim kontrol listesini uygula. Bu kayıt mevcut videoları değiştirme veya yeniden yükleme talimatı değildir. Aşağıdaki yayın ve erişim durumu kayıtları 19 Ekim'e aittir; güncel Studio analitiği bu kararda incelenmedi.

## Lisans güncellemesi — 19 Ekim 2026

Kullanıcı isteği: ders örnek kodları ve araç yazılımları MIT; yeni özgün ders/video/çizim katkıları CC BY-NC-SA 4.0. Ayrıntılar LICENSING.md, metinler LICENSES/ altında. Önceki MIT/CC BY hakları korunur; eski materyalin ticari kullanımını geriye dönük engellediğimizi iddia etme. Üçüncü taraf atıfları korundu. Platformun ayrı ticari olmayan yazılım lisansı kendi reposundadır. YouTube ayarları, tarihleri ve medya dosyaları bu lisans işlemiyle değiştirilmedi.


Güncelleme: 19 Ekim 2026. Önce bu dosyayı oku; NEXT.md içindeki eski kayıtlar geçmiş durumu anlatır.

## Tamamlanan işler

- Bölüm 1–3 için 12 dilde manuel altyazı yayımlandı ve Studio'da doğrulandı: **36/36**. Diller: EN, TR, HI, PT-BR, ES-419, DE, FR, AR, ID, JA, RU, VI. İlk 23 API ile, kalan 13 Studio'dan yüklendi. Bekleyen altyazı yok.
- Her bölümün İngilizce başlık/açıklaması ve 11 çevirisi güncellendi. Kategori: Education.
- Küçük resimler yüklendi: ep01 C / START HERE; ep02 A / DON'T FRY IT!; ep03 A / BLINK!.
- Son 20 saniyeye bitiş ekranları kaydedildi: ep01 → ep02 + abone; ep02 → ep03 + abone; ep03 → izleyici için en iyisi + abone.
- Aşağıdaki altı Short yüklendi ve planlandı; yeni eklenen beşinin dil, açıklama ve eğitim kategorisi ayarları yapıldı. ep01 TR kategorisi son kontrolde yeniden doğrulanabilir. Hintçe Short başlığı ayrıca düzeltilip kaydedildi. Yükleme akışında yapay zekâ bildirimi Evet olarak işaretlendi.
- Altyazı zamanlama üretimi düzeltildi: sıfır/tekrarlanan kelime zamanları artık üst üste binen veya ters süreli satırlar üretmiyor. ep01–ep03 altyazıları yeniden üretildi ve YAYIN kopyaları eşitlendi.

## Yayın takvimi

Tarihler 2026; bütün saatler **17:00 Türkiye (14:00 UTC)**. Videoları yeniden yükleme veya tarihlerini değiştirme.

| Tarih | İçerik | Video |
|---|---|---|
| 20 Ekim | Kanal fragmanı | https://youtu.be/I_70hbSQFQo |
| 20 Ekim | Bölüm 1 — kurulum | https://youtu.be/RyR4OEA7ESA |
| 20 Ekim | Bölüm 2 — pinler ve breadboard | https://youtu.be/NwtftTFs_Og |
| 21 Ekim | Bölüm 1 Short EN | https://youtu.be/T6aVIFkQijQ |
| 22 Ekim | Bölüm 1 Short TR | https://youtu.be/XrDz-M0jYT0 |
| 23 Ekim | Bölüm 3 — Blink | https://youtu.be/doPDxOPFjQg |
| 23 Ekim | Bölüm 2 Short EN | https://youtu.be/_M6EGQolUoc |
| 24 Ekim | Bölüm 2 Short TR | https://youtu.be/LLulzWlYYqg |
| 25 Ekim | Bölüm 1 Short HI | https://youtu.be/ZjtXi4-EAd4 |
| 26 Ekim | Bölüm 3 Short EN | https://youtu.be/yu4LkhTPmzI |

Fragman ID'si büyük **I** ile başlar: `I_70hbSQFQo`.

## Kalan işler

1. **Dublajlar henüz yüklenmedi.** ep01–ep03 için TR/HI/PT/ES M4A dosyaları hazır. Studio dublaj yükleme alanını göstermiyor. Kanalın ileri seviye özellikler için videolu doğrulaması incelemede; onay sonrasında erişimi tekrar kontrol et. Bu sesleri mevcut uzun videolara ekle, ayrı uzun videolar yükleme. Onayın alanı hemen açacağını garanti etme.
2. **Altı Short'un İlgili video bağlantıları eklenmedi.** Tıklayınca videolu doğrulama incelemesi uyarısı çıktı. Onaydan sonra launch-plan.json içindeki parent_video_id eşleştirmelerini kullan. Açıklamalarda bölüm URL'leri zaten mevcut.
3. Fragman yayımlandıktan sonra kanal fragmanı olarak ata.
4. Bölüm 4 kullanıcı talebiyle bu görevin dışında tutuldu. 27 Ekim hedefi önceki planda yer alıyor; çekim/yükleme işini ayrıca kullanıcı yönlendirmesiyle ele al. Altyazıları bu düzeltme kapsamında yeniden üretilmedi.

## Dosyalar ve kontroller

- Shorts planı ve video ID'leri: [video/shorts/launch-plan.json](video/shorts/launch-plan.json).
- Yerel yükleme paketi: `YAYIN/`; altı Short'un video ve açıklama kopyaları `YAYIN/20-26_Ekim/`.
- Dublajlar: `YAYIN/epXX/dublaj_sesleri/{tr,hi,pt,es}.m4a`.
- Altyazı üretimi: [tools/build.py](tools/build.py). Regresyon kontrolü: `python -B tools/test_subtitles.py` — 6 test geçti. Bu kontrol yerel `video/ep01–ep03/build/` içindeki 36 SRT dosyasını da doğrular; bu medya çıktıları yeni Git klonunda bulunmaz.
- Yerel son rapor: `build/launch_completion.json`; 36 published, pending_captions boş.
- [tools/finish_launch.py](tools/finish_launch.py) bu oturumdaki API yardımcısıdır; görev tamamlandığı için **yeniden çalıştırma**. API günlük kotası bu oturumda doldu; kalan altyazılar Studio ile tamamlandı.
- `tools/publish.py` altyazı ve çevrilmiş başlık/açıklamalar içindir; dublaj yüklemez.
- `tools/deliver.py` **YAYIN klasörünü silip yeniden oluşturur**. Mevcut yükleme paketini gereksiz yere yeniden üretme.
- Büyük medya, ham çekimler ve `.secrets` Git tarafından izlenmiyor. GitHub kaydı bu dosyaların yedeği değildir. Kimlik bilgilerini çıktıya veya devir notuna yazma.
- Studio'daki altyazı Ekle düğmesi fare hücrenin üzerine gelince görünür. Fareyle alanı işaretleyip kalem düğmesini kullanmak çalıştı; yalnızca boş hücreyi tıklamak yeterli olmadı.

## Paralel öğrenme sitesi

Ayrı repo: https://github.com/emjnbulut/esp32-learning-lab

Canlı adres: https://emjnbulut.github.io/esp32-learning-lab/

Site bu YouTube görevinde değiştirilmedi. Son yerel incelemede HEAD `23f45a3`, sürüm 1.0.0; yorumlayıcı, devre çözücü, görevler ve EN/TR arayüz mevcut. Önce sitenin `docs/HANDOFF.md` dosyasını oku; eski prototipi geri getirme. PUBLIC_RELEASED=[1,2]; kullanıcı istemeden diğer üniteleri açma veya kaldırılan XP sistemini geri ekleme. Site kontrolleri kendi deposunda `npm run check` ve `npm run e2e`; bu oturumda çalıştırılmadı.

Kullanıcı ücretsiz ve özgün görünen, müfredatla paralel ilerleyen bir platform istiyor. Sonraki AI mevcut çalışmayı koruyarak kullanıcının yeni talebini uygulamalı.
