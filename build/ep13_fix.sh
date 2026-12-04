#!/usr/bin/env bash
# Ep13: the breath puff was invisible on the teal desk -> soft-edged brighter puff (parts_ep13.py, 4 Dec).
# Re-render the breath shots + open_phone (reframed on the comfort LED), Cycles hero frames + thumbnails, then picture/compose again and the dub tracks.
#   bash build/ep13_fix.sh >> build/ep13_fix.log 2>&1      (waits for the Ep13 v3 chain)
cd "$(dirname "$0")/.." || exit 1
PY=.venv/Scripts/python.exe
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
EP=video/ep13
while ! grep -q "EP13_V3_DONE" build/ep13_v3.log; do sleep 60; done
echo "=== $(date +%m-%d_%H:%M) breath shots"
for id in open_breathe open_phone dht_humid breathe_test; do
  rm -rf $EP/b3d/build/shots/$id
  PBL_SAMPLES=16 "$BL" -b -P $EP/b3d/ep13_3d.py -- --shots $id > $EP/build/fix_$id.log 2>&1
  if grep -q Traceback $EP/build/fix_$id.log; then echo "FAIL $id"; exit 1; fi
  echo "done $id"
done
echo "=== $(date +%m-%d_%H:%M) hero + thumbs"
PBL_CYCLES=1 "$BL" -b -P $EP/b3d/ep13_3d.py -- --hero > $EP/build/hero_v3.log 2>&1
PBL_CYCLES=1 "$BL" -b -P $EP/b3d/ep13_3d.py -- --hero2 > $EP/build/hero2_v3.log 2>&1
node video/tools/thumbs.mjs ep13_C ep13_D ep13_C_tr ep13_D_tr ep13_C_hi ep13_D_hi ep13_C_pt ep13_D_pt ep13_C_es ep13_D_es 2>&1 | tail -1
echo "=== $(date +%m-%d_%H:%M) compose"
$PY video/b3d/assemble.py $EP 2>&1 | tail -2
$PY tools/build.py $EP audio 2>&1 | tail -1
$PY tools/build.py $EP compose 2>&1 | tail -1
echo "ep13 final: $(ffprobe -v error -show_entries format=duration -of csv=p=0 $EP/build/ep13_final.mp4) s"
cp $EP/build/ep13_final.mp4 $EP/build/TASLAK/ep13_taslak_v3_nooled.mp4
echo "=== $(date +%m-%d_%H:%M) EP13_FIX_DONE"
