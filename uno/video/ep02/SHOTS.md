# Arduino Made Simple #2 — shot list (draft v1, 30 Nov 2026)

Set: navy grid mat + UNO R3 (uno/b3d/uk.py), one half-size breadboard right of the Uno (pbl.Kit.breadboard reused),
HC-SR04 on the breadboard edge facing -y (toward a toy car / a wall card), passive buzzer, 3 LEDs + 220 ohm resistors,
jumper wires (pbl wire curves, colour code: red 5V, black GND, yellow trig, green echo, orange buzzer, LED colours).
Toy car = stylised low-detail but in the same material language (no low-poly toy look: bevels, PBR plastic).
Behaviour = ParkingSensor.ino simulated (uno/lessons/02-parking-sensor): zones >50 green silent, 20-50 yellow beeps
600->150 ms, <20 red continuous 1 kHz; beeps drawn as 2D sound rings at the buzzer (video/b3d/overlay.py waves).

| Seg | Tag | Picture | Camera |
|---|---|---|---|
| s01 | b3d:cold_car | toy car rolls toward the sensor; yellow LED, beep rings speed up | low tracking shot behind the car |
| s02 | b3d:cold_red | car stops close: red LED + continuous rings | push-in on the LEDs |
| s03 | b3d:cold_title | wide hero of the whole build; title composited | crane up |
| s04 | b3d:hc_intro | HC-SR04 macro, labels SPEAKER / MICROPHONE on the two cans | slow orbit |
| s05–06 | b3d:hc_echo / hc_burst | x-ray: 8 pulses leave the left can, bounce off a wall card, return to the right can; timer counts | side view |
| s07 | mc:formula | microseconds ÷ 58 = cm, there-and-back arrow | — |
| s08 | mc:limit | 15° cone, 2 cm .. 4 m range bar | — |
| s09–11 | b3d:wire_* | wires draw in one by one (VCC/GND/TRIG 9/ECHO 10, buzzer 8, LEDs 4/3/2 via 220 Ω), pin tags | top-down 3/4 |
| s12–13 | ide:step1_* | Step1Distance code highlights: trig pulse, pulseIn(…, 30000) | MC |
| s14 | mc:predict | predict card, 3 s | — |
| s15 | ide:step1_monitor | Serial Monitor: "Distance: 20 cm" changing with a hand | MC |
| s16–17 | mc:zones | three zones bar: green / yellow (beep rhythm) / red | — |
| s18–21 | ide:* | map(), tone()/noTone(), millis() "glance at your watch" with a clock icon | MC |
| s22–24 | b3d:test_* | car approaches in three steps: green → yellow (rings speed up) → red (continuous) | tracking |
| s25 | mc:mistake_soft | pillow absorbs rings vs wall reflects | — |
| s26 | mc:mistake_buzzer | passive vs active buzzer cards | — |
| s27–28 | mc:explain | explain + answer | — |
| s29 | mc:recap | 3 ability chips | — |
| s30 | b3d:next_teaser | SG90 servo lifts a small barrier arm | quick orbit |
| s31 | b3d:outro | wide hero, end-screen slots | static 20 s |

Assets to build: half breadboard placement for the Uno layout, detailed HC-SR04 (mesh grille, crystal, labels),
passive buzzer with "+" mark, toy car, wall card, SG90 + barrier arm (teaser), echo-pulse effect.

Layout (decided in uno/video/ep02/b3d/layout_test.py, 30 Nov): UNO rotated 180 deg behind the breadboard, digital header
facing it; HC-SR04 rows 45-48 letter a (TRIG/ECHO straight in front of D9/D10), buzzer rows 38/41, LEDs red/yellow/green
at rows 14/22/30 (+4 resistor, +5 cathode), all short non-crossing wires. Colour code: red/black power only, trig blue,
echo purple, buzzer orange, LED signals white/yellow/green.
