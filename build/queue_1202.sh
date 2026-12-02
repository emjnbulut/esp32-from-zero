#!/usr/bin/env bash
# One sequential queue (2 Dec 2026) - parallel jobs got reaped for low memory. Resumable: every step skips work on disk.
#   bash build/queue_1202.sh >> build/queue_1202.log 2>&1
cd "$(dirname "$0")/.." || exit 1
PY=.venv/Scripts/python.exe
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
step() { echo "=== $(date +%H:%M) $*"; }
wait_mem() {  # wait until >= 4 GB RAM is free
  while :; do
    f=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)")
    [ "${f:-0}" -ge 4000 ] && return; echo "waiting for memory: ${f} MB free"; sleep 60
  done
}
done_mark() { grep -q "^DONE $1\$" build/queue_1202.done 2>/dev/null; }
mark() { echo "DONE $1" >> build/queue_1202.done; }

# ---- B. Ep12 3D (camera grammar), resumable per frame
if ! done_mark ep12_render; then
  step ep12 render
  for id in $(cat video/ep12/build/cam_v2_ids.txt); do
    wait_mem
    PBL_SAMPLES=16 "$BL" -b -P video/ep12/b3d/ep12_3d.py -- --shots $id > video/ep12/build/cam_v2_$id.log 2>&1 || { echo "FAIL $id"; exit 1; }
    echo "done $id"
  done
  mark ep12_render
fi

# ---- C. Ep12 assemble + compose + subs (follow English) + TR dub preview + delivery copies
if ! done_mark ep12_finish; then
  step ep12 finish; wait_mem
  $PY video/b3d/assemble.py video/ep12 2>&1 | tail -3
  $PY tools/build.py video/ep12 audio 2>&1 | tail -1
  $PY tools/build.py video/ep12 subs 2>&1 | tail -1
  $PY tools/build.py video/ep12 compose 2>&1 | tail -1
  echo "ep12 final: $(ffprobe -v error -show_entries format=duration -of csv=p=0 video/ep12/build/ep12_final.mp4) s (v2 was 299.5)"
  $PY tools/dub.py video/ep12 tr 2>&1 | grep -v Sampling | tail -1
  cp video/ep12/build/ep12_final.mp4 video/ep12/build/TASLAK/ep12_taslak_v3_cam.mp4
  ffmpeg -y -loglevel error -i video/ep12/build/ep12_final.mp4 -vf scale=-2:720 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k video/ep12/build/TASLAK/ep12_v3_720p.mp4
  ffmpeg -y -loglevel error -i video/ep12/build/ep12_tr_dub.mp4 -vf scale=-2:720 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k video/ep12/build/TASLAK/ep12_v3_tr_720p.mp4
  cp video/ep12/build/ep12_final.mp4 YAYIN/ep12/ep12_final.mp4
  cp video/ep12/build/ep12_*.srt YAYIN/ep12/altyazilar/
  cp video/ep12/build/dub_tr.m4a YAYIN/ep12/dublaj_sesleri/
  mark ep12_finish
fi

# ---- D. Uno Ep1: the two laptop shots again (new laptop model + need_pc push-in)
if ! done_mark uno_laptop; then
  step uno laptop shots
  for id in cold_talk need_pc; do
    [ -d uno/video/ep01/b3d/build/shots/${id}_v3old ] || mv uno/video/ep01/b3d/build/shots/$id uno/video/ep01/b3d/build/shots/${id}_v3old
    wait_mem
    PBL_SAMPLES=16 "$BL" -b -P uno/video/ep01/b3d/ep01_3d.py -- --shots $id > uno/video/ep01/build/b3d_$id.log 2>&1 || { echo "FAIL uno $id"; exit 1; }
    echo "done $id"
  done
  mark uno_laptop
fi

# ---- E. Uno Ep1 v4: 2D cards re-rendered, assemble, audio, subs, compose, 4 dubs, pacing, previews
if ! done_mark uno_v4; then
  step uno v4; wait_mem
  for s in uno01_trouble_noport uno01_trouble_sync uno01_trouble_busy uno01_trouble_linux uno01_install_win; do
    node video/mc/render.mjs $s 2>&1 | tail -1
  done
  $PY video/b3d/assemble.py uno/video/ep01 2>&1 | tail -3
  $PY tools/build.py uno/video/ep01 audio 2>&1 | tail -1
  $PY tools/build.py uno/video/ep01 subs 2>&1 | tail -1
  $PY tools/build.py uno/video/ep01 compose 2>&1 | tail -1
  F=$(ls -t uno/video/ep01/build/*final.mp4 | head -1)
  echo "uno final $F $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F) s"
  for l in tr hi pt es; do $PY tools/dub.py uno/video/ep01 $l 2>&1 | grep -v Sampling | tail -1; done
  $PY uno/tools_pacing.py uno/video/ep01 2>&1 | tail -6
  cp $F uno/video/ep01/build/TASLAK/uno01_taslak_v4.mp4
  ffmpeg -y -loglevel error -i $F -vf scale=-2:720 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k uno/video/ep01/build/TASLAK/uno01_taslak_v4_720p.mp4
  mark uno_v4
fi

# ---- A. Ep13 narration check + timeline
if ! done_mark ep13_schedule; then
  step ep13 retake + schedule; wait_mem
  $PY tools/tts.py video/ep13 2>&1 | grep -v Sampling | tail -2
  $PY tools/cbx_retake.py video/ep13 en 2>&1 | grep -v -E "Sampling|Warning|warn|self.gen" | tail -8
  $PY tools/build.py video/ep13 schedule 2>&1 | tail -2
  $PY tools/lesson_lint.py ep13 | tail -4
  mark ep13_schedule
fi

# ---- F. Ep13 Motion Canvas scenes on the real timing
if ! done_mark ep13_mc; then
  step ep13 mc
  node video/mc/tools/timing.mjs ep13 2>&1 | tail -1
  for s in library_phrasebook ide_library code_create code_read code_timer code_isnan code_comfort code_refresh code_full; do
    node video/mc/render.mjs ep13_$s 2>&1 | tail -1
  done
  mark ep13_mc
fi

# ---- G. Ep13 3D shots on the real timing
if ! done_mark ep13_render; then
  step ep13 render
  PBL_SAMPLES=16 "$BL" -b -P video/ep13/b3d/ep13_3d.py -- --stills > video/ep13/build/b3d_stills_final.log 2>&1
  for id in $(grep -o '"id": "[a-z_]*"' video/ep13/b3d/build/shots.json | cut -d'"' -f4); do
    wait_mem
    PBL_SAMPLES=16 "$BL" -b -P video/ep13/b3d/ep13_3d.py -- --shots $id > video/ep13/build/b3d_$id.log 2>&1 || { echo "FAIL ep13 $id"; exit 1; }
    echo "done $id"
  done
  mark ep13_render
fi

# ---- H. Ep13 thumbnails (hero2 = phone page)
if ! done_mark ep13_thumbs; then
  step ep13 thumbs; wait_mem
  [ -f video/thumbs/build/ep13_hero2.png ] || PBL_CYCLES=1 "$BL" -b -P video/ep13/b3d/ep13_3d.py -- --hero2 > video/ep13/build/hero2.log 2>&1
  node video/tools/thumbs.mjs ep13_C ep13_D ep13_C_tr ep13_D_tr ep13_C_hi ep13_D_hi ep13_C_pt ep13_D_pt ep13_C_es ep13_D_es 2>&1 | tail -1
  mark ep13_thumbs
fi

# ---- I. Ep13 picture + English audio + subs
if ! done_mark ep13_compose; then
  step ep13 compose; wait_mem
  $PY video/b3d/assemble.py video/ep13 2>&1 | tail -3
  $PY tools/build.py video/ep13 audio 2>&1 | tail -1
  $PY tools/build.py video/ep13 subs 2>&1 | tail -1
  $PY tools/build.py video/ep13 compose 2>&1 | tail -1
  echo "ep13 final: $(ffprobe -v error -show_entries format=duration -of csv=p=0 video/ep13/build/ep13_final.mp4) s"
  mkdir -p video/ep13/build/TASLAK
  cp video/ep13/build/ep13_final.mp4 video/ep13/build/TASLAK/ep13_taslak_v1.mp4
  ffmpeg -y -loglevel error -i video/ep13/build/ep13_final.mp4 -vf scale=-2:720 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k video/ep13/build/TASLAK/ep13_taslak_v1_720p.mp4
  mark ep13_compose
fi

# ---- J. Ep13 dubs (TR, HI, PT, ES): narrate + fit report (no speed-up), then tracks
if ! done_mark ep13_dubs; then
  step ep13 dubs
  for l in tr hi pt es; do wait_mem; $PY tools/dub.py video/ep13 $l --report 2>&1 | grep -E "shorten|need"; done
  for l in tr hi pt es; do $PY tools/cbx_retake.py video/ep13 $l 2>&1 | grep -v -E "Sampling|Warning|self.gen" | tail -3; done
  for l in tr hi pt es; do echo "-- $l"; $PY tools/dub.py video/ep13 $l --report 2>&1 | grep -E "shorten|need"; done
  mark ep13_dubs
fi
step QUEUE_DONE
