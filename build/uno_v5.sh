#!/usr/bin/env bash
# Uno Ep1 v5 (4 Dec 2026): need_pc re-render (the old camera start gave ~5 s of black at 1:00), trouble_sync chip
# shortened, blink_setup callout moved (MC already re-rendered). Waits until Ep12 v3 is past its GPU narration step.
#   bash build/uno_v5.sh >> build/uno_v5.log 2>&1
cd "$(dirname "$0")/.." || exit 1
PY=.venv/Scripts/python.exe
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
U=uno/video/ep01
wait_mem() {
  while :; do
    f=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1024)")
    [ "${f:-0}" -ge 4500 ] && return; echo "waiting for memory: ${f} MB free"; sleep 60
  done
}
while ! grep -q "mc scenes\|stills\|EP12_V3_DONE" build/ep12_v3.log; do sleep 60; done
echo "=== $(date +%m-%d_%H:%M) uno need_pc"
[ -d $U/b3d/build/shots/need_pc_v4black ] || mv $U/b3d/build/shots/need_pc $U/b3d/build/shots/need_pc_v4black
wait_mem
PBL_SAMPLES=16 "$BL" -b -P $U/b3d/ep01_3d.py -- --shots need_pc > $U/build/b3d_need_pc_v5.log 2>&1 || { echo FAIL need_pc; exit 1; }
echo "=== $(date +%m-%d_%H:%M) uno assemble + compose"
wait_mem
$PY video/b3d/assemble.py $U 2>&1 | tail -2
$PY tools/build.py $U audio 2>&1 | tail -1
$PY tools/build.py $U subs 2>&1 | tail -1
$PY tools/build.py $U compose 2>&1 | tail -1
F=$U/build/ep01_final.mp4
echo "uno final $(ffprobe -v error -show_entries format=duration -of csv=p=0 $F) s (v4 496.47)"
for l in tr hi pt es; do $PY tools/dub.py $U $l 2>&1 | grep -v Sampling | tail -1; done
$PY uno/tools_pacing.py $U 2>&1 | tail -6
cp $F $U/build/TASLAK/uno01_taslak_v5.mp4
ffmpeg -y -loglevel error -i $F -vf scale=-2:720 -c:v libx264 -preset veryfast -crf 28 -c:a aac -b:a 96k $U/build/TASLAK/uno01_taslak_v5_720p.mp4
echo "=== $(date +%m-%d_%H:%M) UNO_V5_DONE"
