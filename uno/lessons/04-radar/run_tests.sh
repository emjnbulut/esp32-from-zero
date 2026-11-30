#!/usr/bin/env bash
set -u

LESSON_DIR="$(cd "$(dirname "$0")" && pwd)"
UNO_DIR="$(cd "$LESSON_DIR/../.." && pwd)"
RUN="$UNO_DIR/sim/run.mjs"

fail=0
echo "=== radar ==="
if node "$RUN" "$LESSON_DIR/radar/Radar" --scenario "$LESSON_DIR/radar/scenario.json"; then
  echo "RESULT radar: PASS"
else
  echo "RESULT radar: FAIL"
  fail=1
fi

echo "=== pc_reader ==="
if python "$LESSON_DIR/pc/read_radar.py" --file "$LESSON_DIR/pc/sample_radar.txt"; then
  echo "RESULT pc_reader: PASS"
else
  echo "RESULT pc_reader: FAIL"
  fail=1
fi

if [ "$fail" -ne 0 ]; then
  echo "EP04 TESTS: FAIL"
  exit 1
fi
echo "EP04 TESTS: ALL PASS"
