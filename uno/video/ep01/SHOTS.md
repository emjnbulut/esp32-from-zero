# Arduino Made Simple #1 — shot list (draft v1, 30 Nov 2026)

Set: navy blue grid mat, studio lights (uno/b3d/uk.py). Quality bar: uno/research/bench/BENCHMARK.md
(detail + bevel, DOF, motivated camera moves, big 2–3 word labels max 2 on screen, visual change every 2–4 s).
`ide:` = Arduino IDE 2 window re-drawn in Motion Canvas (dark IDE theme, crisp, localisable labels), `mc:` = 2D cards.

| Seg | Tag | Picture | Camera / motion |
|---|---|---|---|
| s01 | b3d:cold_heartbeat | Uno hero, L LED beating (100/150/100/650 ms), soft glow pulse on PCB | slow push-in 50 mm, rack focus from LED to board |
| s02 | b3d:cold_talk | laptop screen edge in BG shows "Seconds awake: 3" lines appearing; USB cable in | orbit 20° |
| s03 | b3d:cold_title | board settles; title "ARDUINO MADE SIMPLE · #1 SETUP" slides in (no pause) | crane up to top view |
| s04 | b3d:need_uno | original vs clone side by side, label "ORIGINAL" / "CLONE" | dolly across |
| s05 | b3d:need_cable | USB-B plug turns in, label "USB-B" | macro 100 mm |
| s06–07 | b3d:need_cable_xray | cable goes transparent: 4 wires (red/black power, green/white data) vs charge-only (2 wires) | split screen, x-ray fade |
| s08 | b3d:need_pc | laptop on mat (stylised, no brand), three OS cards | wide |
| s09–13 | ide:* | browser at arduino.cc/en/software → installer → IDE first look; callouts ✓ / → / board box | MC zooms |
| s14 | b3d:plug_in | cable plugs in (snap + click sfx), ON LED lights green | macro on USB, then ON LED |
| s15 | ide:board_known | board selector: **Arduino Uno · COM3** bold | MC |
| s16 | b3d:clone_vs_orig | x-ray: 16U2 (original) vs CH340 (clone) chip glow, labels "TRANSLATOR CHIP" | top-down split |
| s17–19 | ide:* | "Unknown" → Select other board and port dialog → port list unplug/replug → WCH page | MC |
| s20–21 | mc:quiz1 | question card + 3 s think timer; answer card (cable + driver icons) | — |
| s22–25 | ide:* | File › Examples › 01.Basics › Blink; code highlights: setup / loop / pinMode / digitalWrite / delay | MC line highlights |
| s26 | mc:predict | predict card, 3 s | — |
| s27 | ide:verify_upload | ✓ then → pressed, progress text | MC |
| s28 | b3d:upload_xray | data pulses travel cable → translator chip → ATmega328P; TX/RX flicker | top-down, follow the pulse |
| s29 | b3d:blink_result | L LED 1 s on/off, "Done uploading" toast composited | macro on L LED |
| s30 | ide:heartbeat_code | numbers 1000 → 100/150/100/650 morph | MC |
| s31 | mc:predict2 | sum 100+150+100+650 = 1000 ms bar, 3 s | — |
| s32 | b3d:heartbeat | heartbeat blink + ECG-like trace overlay (2D) | macro |
| s33–34 | mc:explain | explain card + answer | — |
| s35–38 | ide:serial_* | Serial.begin(9600) highlight, Serial Monitor button (top right), 9600 baud box, lines appear | MC |
| s39–43 | mc:trouble_* | four problem cards with icon + 2–3 word fix chips; pins 0/1 highlighted on a small 3D still | MC + 3D still |
| s44 | mc:recap | 3 ability chips | — |
| s45 | b3d:next_teaser | HC-SR04 on the board, sound rings, beep speeds up (5 s) | quick orbit |
| s46 | b3d:outro | wide hero, end-screen slots (subscribe circle, next video, playlist) | static, 20 s |

Assets still to build: USB-B cable + plug (data vs charge-only cutaway), clone UNO variant (CH340G SOIC-16, SMD ATmega328P
or DIP), stylised laptop, HC-SR04 (teaser), data-pulse effect, IDE theme in Motion Canvas.
