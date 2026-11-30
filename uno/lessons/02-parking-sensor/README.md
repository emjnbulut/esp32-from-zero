# Arduino Made Simple #2 — parking sensor

| Sketch | What it shows | Simulated test |
|---|---|---|
| `step1_distance/Step1Distance` | HC-SR04 on pins 9/10, `pulseIn()` with 30 ms timeout, prints distance in cm over Serial every ~200 ms | PASS (`node uno/sim/run.mjs uno/lessons/02-parking-sensor/step1_distance/Step1Distance --scenario uno/lessons/02-parking-sensor/step1_distance/scenario.json`) |
| `parking_sensor/ParkingSensor` | ~15 Hz HC-SR04 polling + `millis()` beep rhythm on passive buzzer (pin 8) + green/yellow/red LEDs (pins 4/3/2) | PASS (`node uno/sim/run.mjs uno/lessons/02-parking-sensor/parking_sensor/ParkingSensor --scenario uno/lessons/02-parking-sensor/parking_sensor/scenario.json`) |

Tested in the avr8js simulator (ATmega328P, 16 MHz), not on a physical board. Run all checks with `uno/lessons/02-parking-sensor/run_tests.sh`.
