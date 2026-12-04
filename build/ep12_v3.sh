#!/usr/bin/env bash
# Episode 12 v3 (4 Dec 2026: no OLED, top-down wiring, wiring card, page status line). Sequential + resumable:
#   bash build/ep12_v3.sh >> build/ep12_v3.log 2>&1
# Waits for build/queue_1202.sh to finish first (one heavy job at a time). Done marks: build/ep12_v3.done
cd "$(dirname "$0")/.." || exit 1
PY=.venv/Scripts/python.exe
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
EP=video/ep12
step() { echo "=== $(date +%m-%d_%H:%M) $*"; }
done_mark() { grep -q "^DONE $1\$" build/ep12_v3.done 2>/dev/null; }
mark() { echo "DONE $1" >> build/ep12_v3.done; }
wait_mem() {
  while :; do
    f=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)")
    [ "${f:-0}" -ge 4000 ] && return; echo "waiting for memory: ${f} MB free"; sleep 60
  done
}

while ! grep -q "QUEUE_DONE" build/queue_1202.log; do sleep 60; done

if ! done_mark narrate; then
  step narrate EN; wait_mem
  $PY $EP/make_script.py
  $PY tools/tts.py $EP 2>&1 | grep -v Sampling | tail -3
  $PY tools/cbx_retake.py $EP en 2>&1 | grep -v -E "Sampling|Warning|warn|self.gen" | tail -8
  $PY tools/build.py $EP schedule 2>&1 | tail -2
  $PY tools/lesson_lint.py ep12 | tail -6
  mark narrate
fi

if ! done_mark mc; then
  step mc scenes
  node video/mc/tools/timing.mjs ep12 2>&1 | tail -1
  for s in code_softap page_menu page_links code_on code_loop order_slip code_arg code_answer page_template code_full; do
    node video/mc/render.mjs ep12_$s 2>&1 | tail -1
  done
  mark mc
fi

if ! done_mark stills; then
  step stills
  [ -d $EP/b3d/build/shots_v2_oled ] || mv $EP/b3d/build/shots $EP/b3d/build/shots_v2_oled
  wait_mem
  PBL_SAMPLES=16 "$BL" -b -P $EP/b3d/ep12_3d.py -- --stills > $EP/build/v3_stills.log 2>&1
  if grep -q Traceback $EP/build/v3_stills.log; then echo "FAIL stills"; grep -A12 Traceback $EP/build/v3_stills.log | tail -6; exit 1; fi
  mark stills
fi

if ! done_mark render; then
  step render
  for id in $(grep -o '"id": "[a-z_]*"' $EP/b3d/build/shots.json | cut -d'"' -f4); do
    wait_mem
    PBL_SAMPLES=16 "$BL" -b -P $EP/b3d/ep12_3d.py -- --shots $id > $EP/build/v3_$id.log 2>&1
    if grep -q Traceback $EP/build/v3_$id.log; then echo "FAIL $id"; grep -A12 Traceback $EP/build/v3_$id.log | tail -6; exit 1; fi
    echo "done $id"
  done
  mark render
fi

if ! done_mark compose; then
  step compose; wait_mem
  $PY $EP/make_cards.py
  $PY video/b3d/assemble.py $EP 2>&1 | tail -3
  $PY tools/build.py $EP audio 2>&1 | tail -1
  $PY tools/build.py $EP subs 2>&1 | tail -1
  $PY tools/build.py $EP compose 2>&1 | tail -1
  echo "ep12 final: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $EP/build/ep12_final.mp4) s"
  mkdir -p $EP/build/TASLAK
  cp $EP/build/ep12_final.mp4 $EP/build/TASLAK/ep12_taslak_v3_nooled.mp4
  mark compose
fi

if ! done_mark dubs; then
  step dubs
  for l in tr hi pt es; do wait_mem; $PY tools/dub.py $EP $l --report 2>&1 | grep -E "shorten|need|over"; done
  for l in tr hi pt es; do $PY tools/cbx_retake.py $EP $l 2>&1 | grep -v -E "Sampling|Warning|self.gen" | tail -3; done
  for l in tr hi pt es; do echo "-- $l"; $PY tools/dub.py $EP $l --report 2>&1 | grep -E "shorten|need|over"; done
  mark dubs
fi
step EP12_V3_DONE
