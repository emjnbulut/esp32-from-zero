# Arduino Made Simple #3 — automatic barrier

| Sketch | What it shows | Simulated test |
|---|---|---|
| `step1_servo_sweep/Step1ServoSweep` | SG90 servo on pin 6 (`Servo.write()`): 0 -> 90 -> 180 -> 90 -> 0 with `delay()` | PASS (`node uno/sim/run.mjs uno/lessons/03-automatic-barrier/step1_servo_sweep/Step1ServoSweep --scenario uno/lessons/03-automatic-barrier/step1_servo_sweep/scenario.json`) |
| `barrier/Barrier` | ~15 Hz HC-SR04 (pins 9/10) + smooth 1 deg/10 ms SG90 ramp (`millis()`), 15/20 cm hysteresis, 2 s close delay, green/red LEDs (pins 4/2) | PASS (`node uno/sim/run.mjs uno/lessons/03-automatic-barrier/barrier/Barrier --scenario uno/lessons/03-automatic-barrier/barrier/scenario.json`) |

Tested in the avr8js simulator (ATmega328P, 16 MHz), not on a physical board. Facts used in the episode: `uno/research/SOURCES_EP3.md`. Run all checks with `uno/lessons/03-automatic-barrier/run_tests.sh`.
