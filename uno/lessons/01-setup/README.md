# Arduino Made Simple #1 — setup + first code

| Sketch | What it shows | Simulated test |
|---|---|---|
| `blink/Blink` | official Blink, LED_BUILTIN = pin 13, 1 s on / 1 s off | PASS (`node sim/run.mjs lessons/01-setup/blink/Blink --scenario lessons/01-setup/blink/scenario.json`) |
| `my_pattern/MyPattern` | only the delay() numbers change: heartbeat, two beats + rest = 1 s | PASS |
| `hello_serial/HelloSerial` | Serial.begin(9600), the board prints a greeting and counts seconds | PASS |

Tested in the avr8js simulator (ATmega328P, 16 MHz), not on a physical board. Facts used in the episode:
`uno/research/SOURCES_EP1.md`.
