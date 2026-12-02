# Episode 13 (DRAFT, not reviewed) — shot plan

Script: `make_script.py` (27 segments, ~4.3 min narration + 28 s code pages, 3D share 62 % by words). Pipeline =
Episode 10-12 v2 (HANDOFF.md): narration -> schedule -> `b3d/ep13_3d.py` (ep12_3d.py structure, one Blender process
per shot, PBL_SAMPLES=16) -> Motion Canvas (`node video/mc/tools/timing.mjs ep13`, scenes prefixed `ep13_`) ->
`video/b3d/assemble.py video/ep13` -> build.py audio/subs/compose -> ffprobe + Whisper on the ending.

## Circuit

OLED on 21/22 (Ep 10 position). New: DHT11 three-pin module (blue cage on a small PCB, pins `+`, `out`, `-`) on the
breadboard, `+` -> 3V3, `-` -> GND, `out` -> GPIO 4. Sketch: lessons/13-weather-station. Phone = Ep 12 phone prop.

## New 3D parts (additive module `video/b3d/parts_ep13.py`)

- **DHT11 module**: blue perforated cage (grid of square holes) on a small dark PCB with 3 header pins + SMD resistor
  + power LED; labels `+ out -` as overlay tags (not baked text).
- **Cut-away cage**: front half of the cage hidden to show the humidity plate (substrate with two comb electrodes) and
  a small bead thermistor; a tiny black chip on the back.
- **Breath cloud**: soft volumetric/sprite puff from the left, tiny droplets landing on the humidity plate (plate
  darkens, droplet glints).
- **Pulse train**: emissive short/long dashes running along the data wire to GPIO 4 (reuse the Ep 11 signal-dash
  helper if present).
- **OLED weather card**: overlay texture: big "23", "C", "45 %", face (smile / flat) — matches drawCard() layout.
- **Phone page**: overlay texture of the dark page ("My room", big °C and %, comfort word), reuse the Ep 12 phone.

## Shots (b3d)

| id | seg | what |
|---|---|---|
| open_breathe | s01 | macro on DHT11, breath cloud rolls in, OLED humidity counts 40 -> 90 |
| open_phone | s02 | phone next to the OLED, both values tick together (page reload flash every 5 s) |
| open_orbit | s03 | orbit: board, one data wire glowing pulses, sensor |
| open_title | s04 | OLED tagged "episode 10", phone tagged "episode 12", DHT11 tagged "new" |
| dht_cage | s05 | slow push-in on the cage, two tags: "temperature" / "humidity" |
| dht_humid | s06 | cut-away: humidity plate soaks droplets, value meter rises |
| dht_therm | s07 | cut-away: thermistor bead glows warm orange as a heat shimmer passes |
| dht_pulses | s08 | chip lights, short/long pulses travel the wire to GPIO 4 |
| wire_keep | s11 | OLED + its wires tagged "stays" |
| wire_dht | s12 | three wires go in one by one: + to 3V3, - to GND, out to GPIO 4 (pin tags) |
| wire_board | s13 | macro on the module's SMD resistor, tag "pull-up already here" |
| oled_card | s18 | OLED close-up: card draws in, face smiles |
| phone_side | s20 | phone joins "PinByPin-Weather", page opens at 192.168.4.1, same values as OLED |
| breathe_test | s22 | breath again, humidity 40 -> 60 -> 90 on both screens, then slow drift down (time-lapse clock icon) |
| trouble_nan | s23 | data wire moved to the wrong hole, OLED "no answer", red X; wire back to 4, numbers return |
| trouble_heat | s24 | heat shimmer rising from the ESP32 chip toward the sensor; sensor slides a few cm away, value drops 2 degrees |
| challenge | s25 | phone page with an extra "max / min" line, question-mark tags |
| outro | s27 | orbit, OLED "see you in" / "ep 14" |

## Motion Canvas (prefix `ep13_`)

library_phrasebook (pulse dashes -> phrase book -> "23.0 C"), ide_library (Library Manager search + Install all
dialog, IDE 2 look from uno01_* scenes), code_create, code_read, code_timer (2 s clock ring, millis), code_isnan (NAN
badge -> "no answer"), code_comfort (if-ladder lighting the matching word), code_refresh (meta line + reload arrow),
code_full (24-line pages of weather_station.ino).
