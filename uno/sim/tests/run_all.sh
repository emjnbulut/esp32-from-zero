#!/usr/bin/env bash
set -u

TESTS_DIR="$(cd "$(dirname "$0")" && pwd)"
SIM_DIR="$(cd "$TESTS_DIR/.." && pwd)"
RUN="$SIM_DIR/run.mjs"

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

run_case "selftest" "$SIM_DIR/selftest/selftest" "$SIM_DIR/selftest/scenario.json"

for d in "$TESTS_DIR"/*/; do
  [ -d "$d" ] || continue
  name="$(basename "$d")"
  run_case "$name" "$d/$name" "$d/scenario.json"
done

if [ "$fail" -ne 0 ]; then
  echo "SIM TESTS: FAIL"
  exit 1
fi
echo "SIM TESTS: ALL PASS"
