# Arduino Made Simple #4 — radar screen

| Component | What it shows | Test |
|---|---|---|
| `radar/Radar` | SG90 (pin 6) sweeps HC-SR04 (pins 9/10) 15..165 deg and back (~30 ms settle/step); sends `angle:<deg>,distance:<cm>` at 9600 baud (compatible with IDE 2 Serial Plotter labels and PC readers; `0` on 30 ms timeout) | PASS (`node uno/sim/run.mjs uno/lessons/04-radar/radar/Radar --scenario uno/lessons/04-radar/radar/scenario.json`) |
| `pc/read_radar.py` | Reference PC reader (`pyserial` for live port, `--file` for offline sample parsing of `pc/sample_radar.txt`) | PASS (`python uno/lessons/04-radar/pc/read_radar.py --file uno/lessons/04-radar/pc/sample_radar.txt`) |

Tested in the avr8js simulator (ATmega328P, 16 MHz) and offline with `sample_radar.txt`, not on a physical board. Facts used in the episode: `uno/research/SOURCES_EP4.md`. Run all checks with `uno/lessons/04-radar/run_tests.sh`.
