#!/usr/bin/env bash
# Ep13 breathe Short v3 (no OLED: comfort LED + phone page). Waits for the doorbell Shorts (one heavy job at a time).
#   bash build/breathe_v3.sh >> build/breathe_v3.log 2>&1
cd "$(dirname "$0")/.." || exit 1
while ! grep -q "DOORBELL_V3_DONE" build/doorbell_v3.log; do sleep 60; done
for l in en tr; do
  echo "=== $(date +%m-%d_%H:%M) breathe $l"
  .venv/Scripts/python.exe video/short3d/breathe/make.py --lang $l 2>&1 | grep -v Sampling | tail -6
  grep -l Traceback video/short3d/breathe/build/$l/render_*.log 2>/dev/null && echo "FAIL render $l"
done
echo "=== $(date +%m-%d_%H:%M) BREATHE_V3_DONE"
