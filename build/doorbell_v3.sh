#!/usr/bin/env bash
# Ep12 doorbell Shorts v3 (no OLED, page status line). Waits for the Ep13 breath fix chain (one heavy job at a time).
#   bash build/doorbell_v3.sh >> build/doorbell_v3.log 2>&1
cd "$(dirname "$0")/.." || exit 1
while ! grep -q "EP13_FIX_DONE" build/ep13_fix.log 2>/dev/null; do sleep 60; done
for l in en tr; do
  echo "=== $(date +%m-%d_%H:%M) doorbell $l"
  .venv/Scripts/python.exe video/short3d/doorbell/make.py --lang $l --renarrate 2>&1 | grep -v Sampling | tail -4
  grep -l Traceback video/short3d/doorbell/build/$l/render_*.log 2>/dev/null && echo "FAIL render $l"
done
echo "=== $(date +%m-%d_%H:%M) DOORBELL_V3_DONE"
