#!/usr/bin/env bash
set -u

LESSON_DIR="$(cd "$(dirname "$0")" && pwd)"
UNO_DIR="$(cd "$LESSON_DIR/../.." && pwd)"
RUN="$UNO_DIR/sim/run.mjs"

fail=0
echo "=== simon ==="
if node "$RUN" "$LESSON_DIR/simon/Simon" --scenario "$LESSON_DIR/simon/scenario.json"; then
  echo "RESULT simon: PASS"
else
  echo "RESULT simon: FAIL"
  fail=1
fi

if [ "$fail" -ne 0 ]; then
  echo "EP08 TESTS: FAIL"
  exit 1
fi
echo "EP08 TESTS: ALL PASS"
