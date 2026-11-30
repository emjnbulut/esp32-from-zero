"""Ep2 circuit layout look test (parking sensor): UNO behind a breadboard, HC-SR04 at the front edge, buzzer, 3 LEDs.

    blender -b -P uno/video/ep02/b3d/layout_test.py -- <outdir>
Wiring = uno/lessons/02-parking-sensor/parking_sensor (TRIG 9, ECHO 10, buzzer 8, LEDs green 4 / yellow 3 / red 2
through 220 ohm, VCC 5 V, GND). Renders a top-down check (_top.png) and a hero frame (hero.png).
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "b3d"))
import uk  # noqa: E402
import pbl  # noqa: E402
from pbl import MM  # noqa: E402
from mathutils import Vector as V  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = os.path.abspath(argv[0]) if argv else os.path.join(HERE, "build")
os.makedirs(out, exist_ok=True)

k = uk.UnoKit(tone="navy")
k.mat_desk(size=(420.0, 320.0), center=(40.0, 40.0))
F = k.breadboard("F", 20.0)                      # rows along x, letters a (front, y=4.8) .. j (back, y=35.2)
uno = k.uno_r3(loc=(110, 105, 0), name="orig")    # rotated 180 deg: digital header faces the breadboard
uno.rotation_euler = (0, 0, math.radians(180))
k.led("ON", True, 9.0, board="orig")

# HC-SR04 standing in rows 45..48 (VCC TRIG ECHO GND), letter a, cans toward the front (-y): TRIG/ECHO sit right in
# front of the Uno's D9/D10, so those two wires run straight back
HC0 = 45
k.hcsr04(loc=(F.hole(HC0 + 1, "a").x + 1.27, F.hole(HC0, "a").y, pbl.TOP + 6.4), name="hc")

# buzzer: + row 20 c, - row 23 c
bz = k.buzzer(F.hole(38, "c"), F.hole(41, "c"))
# LEDs: wire from the Uno pin -> row R (letter j); 220 ohm from R i to R+4 i; LED anode R+4 h, cathode R+5 h; R+5 j -> GND rail
LEDS = {"red": (14, "D2", "#e5484d"), "yellow": (22, "D3", "#f2c037"), "green": (30, "D4", "#2fbf71")}
LEDO = {}
for nm, (r, pin, col) in LEDS.items():
    k.resistor(F.hole(r, "i"), F.hole(r + 4, "i"), name="res_" + nm)
    LEDO[nm] = k.led5mm(F.hole(r + 4, "g"), F.hole(r + 5, "g"), col, name="led_" + nm)

C = pbl.COL
def R(n, side, sign):
    return F.rail(n + 1 if n % 6 == 0 else n, side, sign)
W = []
def wire(a, b, col, name, h=None):
    W.append(k.wire(a, b, col, name=name, h=h))
# power: Uno 5V (power header, behind the Uno) -> + rail; Uno GND (next to pin 13) -> - rail
wire(k.uno_pin(uno, "5V"), R(57, "r", "+"), C["red"], "w_5v", h=16)
wire(k.uno_pin(uno, "GND_D"), R(51, "r", "-"), C["black"], "w_gnd")
# colour code: red/black = power only; trig blue, echo purple, buzzer orange, LED signals white/yellow/green
# HC-SR04: VCC row 8 -> + rail, TRIG row 9 -> D9, ECHO row 10 -> D10, GND row 11 -> - rail
wire(F.hole(HC0, "e"), R(HC0, "r", "+"), C["red"], "w_hc_vcc")
wire(F.hole(HC0 + 1, "e"), k.uno_pin(uno, "D9"), C["blue"], "w_trig")
wire(F.hole(HC0 + 2, "e"), k.uno_pin(uno, "D10"), C["purple"], "w_echo")
wire(F.hole(HC0 + 3, "e"), R(HC0 + 3, "r", "-"), C["black"], "w_hc_gnd")
# buzzer: + row 20 -> D8, - row 23 -> - rail
wire(F.hole(38, "e"), k.uno_pin(uno, "D8"), C["orange"], "w_bz")
wire(F.hole(41, "e"), R(41, "r", "-"), C["black"], "w_bz_gnd")
for nm, (r, pin, col) in LEDS.items():
    wire(k.uno_pin(uno, pin), F.hole(r, "j"), {"red": C["white"], "yellow": C["yellow"], "green": C["green"]}[nm], "w_" + nm)
    wire(F.hole(r + 5, "j"), R(r + 5, "r", "-"), C["black"], "w_k_" + nm)
for w in W:
    w["draw"](1.0)
for nm, o in LEDO.items():
    o["set"](1.0 if nm == "yellow" else 0.0)

k.studio_lights(target=(0.050, 0.040, 0.006))
cam, tgt = pbl.Kit.camera(k, lens=50, fstop=16.0)
sc = k.scene
cam.data.dof.use_dof = False
cam.location = V((40, 45, 520)) * MM
tgt.location = V((40, 45.1, 0)) * MM
k.render_still(os.path.join(out, "_top.png"), samples=24)
cam.data.dof.use_dof = True
cam.location = V((-70, -150, 150)) * MM
tgt.location = V((50, 40, 8)) * MM
k.render_still(os.path.join(out, "hero.png"), samples=48)
print("LAYOUT_DONE")
