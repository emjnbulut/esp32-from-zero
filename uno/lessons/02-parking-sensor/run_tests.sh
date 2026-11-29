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

run_case "step1_distance" "$LESSON_DIR/step1_distance/Step1Distance" "$LESSON_DIR/step1_distance/scenario.json"
run_case "parking_sensor" "$LESSON_DIR/parking_sensor/ParkingSensor" "$LESSON_DIR/parking_sensor/scenario.json"

if [ "$fail" -ne 0 ]; then
  echo "EP02 TESTS: FAIL"
  exit 1
fi
echo "EP02 TESTS: ALL PASS"
