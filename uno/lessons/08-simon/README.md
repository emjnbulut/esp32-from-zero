# Arduino Made Simple #8 — Simon memory game

| Sketch | What it shows | Simulated test |
|---|---|---|
| `simon/Simon` | 4 LEDs (`2..5`), 4 `INPUT_PULLUP` debounced buttons (`8..11`), passive buzzer (`12`, `tone()`), growing random sequence (`randomSeed(analogRead(A0))` or `#define TEST_SEED`), fail tone + 3x flash + `Score: <N>` + restart | PASS (`node uno/sim/run.mjs uno/lessons/08-simon/simon/Simon --scenario uno/lessons/08-simon/simon/scenario.json`) |

Tested in the avr8js simulator (ATmega328P, 16 MHz), not on a physical board. Facts used in the episode: `uno/research/SOURCES_EP8.md`. Run checks with `uno/lessons/08-simon/run_tests.sh`.
