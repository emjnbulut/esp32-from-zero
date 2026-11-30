#!/usr/bin/env bash
set -u

LESSON_DIR="$(cd "$(dirname "$0")" && pwd)"
UNO_DIR="$(cd "$LESSON_DIR/../.." && pwd)"
RUN="$UNO_DIR/sim/run.mjs"

fail=0
run_case() {
  local name="$1" sketch="$2" scenario="$3"
  echo "=== $name ==="
  if node "$RUN" "$sketch" --scenario "$scenario"; then
    echo "RESULT $name: PASS"
  else
    echo "RESULT $name: FAIL"
    fail=1
  fi
}

run_case "step1_servo_sweep" "$LESSON_DIR/step1_servo_sweep/Step1ServoSweep" "$LESSON_DIR/step1_servo_sweep/scenario.json"
run_case "barrier" "$LESSON_DIR/barrier/Barrier" "$LESSON_DIR/barrier/scenario.json"

if [ "$fail" -ne 0 ]; then
  echo "EP03 TESTS: FAIL"
  exit 1
fi
echo "EP03 TESTS: ALL PASS"
