"""Arduino Made Simple #2 (parking sensor) - Blender shots, timed to the narration (draft v1, 30 Nov 2026).

    blender -b -P uno/video/ep02/b3d/ep02_3d.py -- [--shots cold_car,test_mid] [--frames 1,40] [--stills]

Timing: uno/video/ep02/build/schedule.json when narrated, else an estimate from script.json (as ep01_3d.py).
Circuit = uno/video/ep02/b3d/layout_test.py (UNO behind the breadboard, HC-SR04 rows 45-48 letter a, buzzer 38/41,
LEDs red/yellow/green rows 14/22/30). Behaviour = uno/lessons/02-parking-sensor/parking_sensor (PASS in uno/sim):
  measure every 65 ms; d > 50 cm: green, silent; 20 <= d <= 50: yellow, a 70 ms beep every map(d, 50, 20, 600, 150)
  ms; d < 20: red, continuous 1 kHz tone. Beeps -> shots.json "beeps" + anchors.json (buzzer on screen) so
  video/b3d/overlay.py draws the 2D sound rings, exactly like the ESP32 episodes.
"""
import json
import math
import os
import re
import sys

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
EP = os.path.dirname(HERE)
UNO = os.path.dirname(os.path.dirname(EP))
sys.path.insert(0, os.path.join(UNO, "b3d"))
import uk  # noqa: E402
import pbl  # noqa: E402
from pbl import MM, smooth  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


ONLY = opt("--shots", "").split(",") if opt("--shots") else None
FRAMES = [int(x) for x in opt("--frames").split(",")] if opt("--frames") else None
STILLS = "--stills" in argv
FPS = 30
OUT = os.path.join(HERE, "build")
V = Vector


# ======================================================================= timing (same rule as ep01_3d.py)
def load_timing():
    script = json.load(open(os.path.join(EP, "script.json"), encoding="utf-8"))
    sched_p = os.path.join(EP, "build", "schedule.json")
    segs = {}
    if os.path.exists(sched_p):
        sch = json.load(open(sched_p, encoding="utf-8"))["segments"]
        for d in script["segments"]:
            x = sch[d["id"]]
            segs[d["id"]] = {"start": x["start"], "end": x["end"], "words": x["words"], "vis": d["vis"]}
    else:
        t = script.get("lead_in", 0.4)
        for d in script["segments"]:
            ws = d["text"].split()
            dur = len(ws) / 2.45 + 0.25 * d["text"].count(",") + 0.35 * len(re.findall(r"[.!?]", d["text"]))
            segs[d["id"]] = {"start": t, "end": t + dur, "words": [{"w": w, "t": dur * i / len(ws)} for i, w in enumerate(ws)],
                             "vis": d["vis"]}
            t += dur + d.get("pad", 0.35)
    order = [d["id"] for d in script["segments"]]
    shots = []
    for i, sid in enumerate(order):
        v = segs[sid]["vis"]
        if not v.startswith("b3d:"):
            continue
        name = v[4:]
        nxt = segs[order[i + 1]]["start"] if i + 1 < len(order) else segs[sid]["end"] + 20.0
        if shots and shots[-1]["id"] == name and shots[-1]["segs"][-1] == order[i - 1]:
            shots[-1]["segs"].append(sid)
            shots[-1]["end"] = nxt
        else:
            shots.append({"id": name, "segs": [sid], "start": segs[sid]["start"], "end": nxt})
    return segs, shots


SEGS, SHOTS = load_timing()


def _norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def word_t(shot, word, nth=0, default=None):
    want, k_ = _norm(word), 0
    for sid in shot["segs"]:
        for w in SEGS[sid]["words"]:
            if _norm(w["w"]).startswith(want):
                if k_ == nth:
                    return SEGS[sid]["start"] + w["t"] - shot["start"]
                k_ += 1
    if default is not None:
        return default
    raise KeyError(f"{shot['id']}: word {word!r} not found")


# ======================================================================= the sketch, simulated
FAR_CM, CLOSE_CM, BEEP_ON = 50, 20, 0.070


def simulate(dist, t0, t1):
    """ParkingSensor.ino logic on a distance function dist(t) [cm]; returns state(t) -> (zone, buzzer_on) and the
    beep start times. Measurements every 65 ms, beep timer from millis, exactly like the sketch."""
    meas, t = [], t0
    while t <= t1 + 0.07:
        meas.append((t, dist(t)))
        t += 0.065
    beeps, events, last_beep, on, cont = [], [], -9.0, False, False
    tt, i = t0, 0
    d = meas[0][1]
    while tt <= t1:
        while i + 1 < len(meas) and meas[i + 1][0] <= tt:
            i += 1
            d = meas[i][1]
        if d > FAR_CM:
            zone, on, cont = "green", False, False
        elif d >= CLOSE_CM:
            zone, cont = "yellow", False
            interval = (600 + (d - FAR_CM) * (150 - 600) / (CLOSE_CM - FAR_CM)) / 1000.0
            if on and tt - last_beep >= BEEP_ON:
                on = False
            if not on and tt - last_beep >= interval:
                last_beep, on = tt, True
                beeps.append(tt)
        else:
            zone = "red"
            if not cont:
                beeps.append(tt)
                last_cont = tt
            cont, on = True, True
            if tt - beeps[-1] >= 0.22:   # continuous tone: draw a ring every 0.22 s so it reads as one long sound
                beeps.append(tt)
        events.append((tt, zone, on))
        tt += 0.005

    def state(t):
        j = min(len(events) - 1, max(0, int((t - t0) / 0.005)))
        return events[j][1], events[j][2]
    return state, beeps


# ======================================================================= scene
k = uk.UnoKit(tone="navy")
k.mat_desk(size=(1500.0, 1700.0), center=(40.0, -520.0))
F = k.breadboard("F", 20.0)
uno = k.uno_r3(loc=(110, 105, 0), name="orig")
uno.rotation_euler = (0, 0, math.radians(180))
k.led("ON", True, 9.0, board="orig")
k.board_leds["orig"]  # noqa: B018
HC0 = 45
hcg = k.hcsr04(loc=(F.hole(HC0 + 1, "a").x + 1.27, F.hole(HC0, "a").y, pbl.TOP + 6.4), name="hc")
bz = k.buzzer(F.hole(38, "c"), F.hole(41, "c"))
LEDS = {"red": (14, "D2", "#e5484d"), "yellow": (22, "D3", "#f2c037"), "green": (30, "D4", "#2fbf71")}
LEDO = {}
for nm, (r, pin, col) in LEDS.items():
    k.resistor(F.hole(r, "i"), F.hole(r + 4, "i"), name="res_" + nm)
    LEDO[nm] = k.led5mm(F.hole(r + 4, "g"), F.hole(r + 5, "g"), col, name="led_" + nm)
C = pbl.COL


def R(n, side, sign):
    return F.rail(n + 1 if n % 6 == 0 else n, side, sign)


W = {}


def wire(a, b, col, name, h=None):
    W[name] = k.wire(a, b, col, name=name, h=h)


wire(k.uno_pin(uno, "5V"), R(57, "r", "+"), C["red"], "w_5v", h=16)
wire(k.uno_pin(uno, "GND_D"), R(51, "r", "-"), C["black"], "w_gnd")
wire(F.hole(HC0, "e"), R(HC0, "r", "+"), C["red"], "w_hc_vcc")
wire(F.hole(HC0 + 1, "e"), k.uno_pin(uno, "D9"), C["blue"], "w_trig")
wire(F.hole(HC0 + 2, "e"), k.uno_pin(uno, "D10"), C["purple"], "w_echo")
wire(F.hole(HC0 + 3, "e"), R(HC0 + 3, "r", "-"), C["black"], "w_hc_gnd")
wire(F.hole(38, "e"), k.uno_pin(uno, "D8"), C["orange"], "w_bz")
wire(F.hole(41, "e"), R(41, "r", "-"), C["black"], "w_bz_gnd")
for nm, (r, pin, col) in LEDS.items():
    wire(k.uno_pin(uno, pin), F.hole(r, "j"), {"red": C["white"], "yellow": C["yellow"], "green": C["green"]}[nm], "w_" + nm)
    wire(F.hole(r + 5, "j"), R(r + 5, "r", "-"), C["black"], "w_k_" + nm)
GROUPS = {"hc": ["w_hc_vcc", "w_trig", "w_echo", "w_hc_gnd", "w_5v", "w_gnd"], "buzzer": ["w_bz", "w_bz_gnd"],
          "leds": [n for n in W if n.startswith("w_") and any(c in n for c in ("red", "yellow", "green"))]}

# sensor face (front of the cans) and the lane the car drives in
HCX = F.hole(HC0 + 1, "a").x + 1.27
FACE_Y = F.hole(HC0, "a").y - 12.3
CAN_Z = pbl.TOP + 6.4 + 13.0


def y_at(cm):
    return FACE_Y - cm * 10.0


# ---- toy car (rounded PBR plastic, same material language as the parts)
car = k.empty("car", (HCX, y_at(80), 0))
body = k.mat("car_body", "#c8432e", 0.5, coat=0.15, spec=0.35)
glass = k.mat("car_glass", "#1a2433", 0.15, coat=0.8)
tyre = k.mat("car_tyre", "#15171b", 0.8)
hub = k.mat("car_hub", "#c9cfd6", 0.3, metal=1.0)
k.box("car_lower", (46, 80, 16), (0, -40, 13), body, car, bevel=6)
k.box("car_cabin", (38, 40, 15), (0, -46, 27), body, car, bevel=6)
k.box("car_win", (38.6, 30, 10), (0, -46, 28), glass, car, bevel=4)
for sx in (-23.5, 23.5):
    for sy in (-16, -64):
        w = k.cyl(f"car_w{sx}{sy}", 9.0, 7.0, (sx, sy, 9), tyre, car, segs=48, bevel=1.2)
        w.rotation_euler = (0, math.radians(90), 0)
        hb = k.cyl(f"car_h{sx}{sy}", 4.5, 7.4, (sx, sy, 9), hub, car, segs=32)
        hb.rotation_euler = (0, math.radians(90), 0)
car.rotation_euler = (0, 0, math.radians(180))   # front (local y=0) faces the sensor (+y world)


def set_car(cm):
    car.location = (HCX, y_at(cm), 0)


# ---- wall card (hc_echo / hc_burst)
wall = k.empty("wall", (HCX, y_at(25), 0))
k.box("wall_card", (90, 3, 60), (0, -1.5, 30), k.mat("wall_card", "#e9edf2", 0.6), wall, bevel=1)

# ---- echo pulses: thin glowing arcs travelling out from the T can and back to the R can
PULSE = []
pm = k._emit_mat("pulse", "#7fe8de", 9.0)
for i in range(8):
    me = bpy.data.meshes.new(f"pulse{i}")
    bm_ = bmesh.new()
    bmesh.ops.create_circle(bm_, cap_ends=False, segments=48, radius=1.0)
    bm_.to_mesh(me)
    bm_.free()
    ob = bpy.data.objects.new(f"pulse{i}", me)
    me.materials.append(pm)
    wf = ob.modifiers.new("w", "WIREFRAME")
    wf.thickness, wf.use_relative_offset = 0.5, False
    k._link(ob)
    ob.rotation_euler = (math.radians(90), 0, 0)
    PULSE.append(ob)
CAN_T = V((HCX - 13.0, FACE_Y, CAN_Z))
CAN_R = V((HCX + 13.0, FACE_Y, CAN_Z))

# ---- SG90 + barrier arm (next-episode teaser)
sg = k.empty("sg90", (HCX + 60, y_at(5), 0))
k.box("sg_body", (23, 12, 22), (0, 0, 11), k.mat("sg_blue", "#2c6fd1", 0.4, coat=0.3), sg, bevel=1)
k.box("sg_tab", (32, 12, 2.5), (0, 0, 16), k.mat("sg_blue", "#2c6fd1", 0.4), sg, bevel=0.5)
k.cyl("sg_shaft", 2.4, 4, (6, 0, 24), k.mat("sg_white", "#f2f2ee", 0.4), sg, segs=24)
arm = k.empty("sg_arm", (6, 0, 26.5), sg)
k.box("sg_armbar", (90, 5, 3), (-45, 0, 0), k.mat("barrier", "#f2f2ee", 0.4, coat=0.3), arm, bevel=1)
for i in range(4):
    k.box(f"sg_stripe{i}", (8, 5.2, 3.2), (-14 - i * 20, 0, 0), k.mat("stripe", "#e5484d", 0.4), arm)

k.studio_lights(target=(0.030, 0.000, 0.006), key=3.0)
# soft light over the car's lane (the studio lights are aimed at the circuit)
_ld = bpy.data.lights.new("lane", "AREA")
_ld.energy, _ld.shape, _ld.size, _ld.size_y = 9.0, "RECTANGLE", 0.45, 1.1
_ld.color = pbl.lin("#fff3e6")
_lo = bpy.data.objects.new("lane", _ld)
bpy.context.scene.collection.objects.link(_lo)
_lo.location = (HCX * MM - 0.08, -0.45, 0.42)
_lo.rotation_euler = (0.25, -0.18, 0)
k.glare(threshold=2.0)
sc = k.scene
cam, tgt = pbl.Kit.camera(k, lens=50, fstop=14.0)
BZ = bz["top"]

TAGS = {}


def tag(name, text, at, color="#ffb547", lift=12.0):
    TAGS[name] = k.tag(text, at, color, lift)


tag("speaker", "SPEAKER", CAN_T + V((0, -2, 9)), "#7fe8de", 10)
tag("mic", "MICROPHONE", CAN_R + V((0, -2, 9)), "#ffb547", 10)
tag("t_vcc", "VCC → 5V", F.hole(HC0, "e"), "#ff6b6b", 14)
tag("t_trig", "TRIG → 9", F.hole(HC0 + 1, "e"), "#7fa8ff", 22)
tag("t_echo", "ECHO → 10", F.hole(HC0 + 2, "e"), "#c4a5ff", 30)
tag("t_gnd", "GND", F.hole(HC0 + 3, "e"), "#e9edf2", 38)
tag("t_bz", "+ → 8", F.hole(38, "e"), "#ff8a2a", 14)
tag("t_red", "2", F.hole(14, "j"), "#e9edf2", 14)
tag("t_yel", "3", F.hole(22, "j"), "#f2c037", 14)
tag("t_grn", "4", F.hole(30, "j"), "#2fbf71", 14)
tag("t_res", "220 Ω", F.hole(24, "i"), "#ffb547", 18)
tag("next", "NEXT: AUTOMATIC BARRIER", V((HCX + 60, y_at(5), 30)), "#ffb547", 12)


def vis(group, on):
    for o in [group] + list(group.children_recursive):
        o.hide_render = not on


def fade(t, t0, t1, ramp=0.25):
    return smooth((t - t0) / ramp) * (1 - smooth((t - t1) / ramp))


def pop(t, t0):
    return 1.0 + 0.3 * max(0.0, 1 - (t - t0) / 0.3) * (t >= t0)


def cam_path(keys):
    def f(t):
        if t <= keys[0][0]:
            return keys[0][1], keys[0][2]
        for (t0, p0, q0), (t1, p1, q1) in zip(keys, keys[1:]):
            if t <= t1:
                u = (t - t0) / max(1e-6, t1 - t0)
                u = u * u * u * (u * (u * 6 - 15) + 10)
                return p0.lerp(p1, u), q0.lerp(q1, u)
        return keys[-1][1], keys[-1][2]
    return f


def orbit(center, radius, height, a0, a1, dur):
    def f(t):
        u = smooth(t / dur) * 0.6 + 0.4 * (t / dur)
        a = math.radians(a0 + (a1 - a0) * u)
        return center + V((radius * math.cos(a), radius * math.sin(a), height)), center
    return f


def side_cam(cm_f, lift=70.0, dist=300.0):
    """side-on tracking camera: follows the car (distance function cm_f(t)); the sensor enters the frame as the car
    gets within ~35 cm, so near the end both are in view"""
    def f(t):
        cy = y_at(cm_f(t)) - 40                      # car centre (its front is at y_at(cm))
        ty = min(FACE_Y - 60, cy + 180)              # look a little ahead of the car, never past the sensor
        mid = (cy + ty) / 2
        return V((HCX + dist, mid - 0.2 * dist, lift + 0.15 * dist)), V((HCX, mid, 16))
    return f


def set_zone(zone):
    for nm, o in LEDO.items():
        o["set"](1.0 if nm == zone else 0.0)


def base(t, car_cm=None, wires=1.0, wall_on=False, pulses=False, teaser=False, zone=None):
    for tg in TAGS.values():
        tg["set"](0.0)
    for w in W.values():
        w["draw"](1.0)
    vis(car, car_cm is not None)
    if car_cm is not None:
        set_car(car_cm)
    vis(wall, wall_on)
    for p in PULSE:
        p.hide_render = not pulses
    vis(sg, teaser)
    set_zone(zone)


def draw_wires(groups_t):
    """groups_t: {wire name: 0..1}; wires not listed are fully drawn"""
    for nm, w in W.items():
        w["draw"](groups_t.get(nm, 1.0))


HCV = V((HCX, F.hole(HC0, "a").y, CAN_Z))
LEDC = (LEDO["red"]["top"] + LEDO["green"]["top"]) / 2
WIDE = V((40, 30, 10))


# ======================================================================= shots
def shot_spec(sh):
    sid, dur = sh["id"], sh["end"] - sh["start"]
    wt = lambda w, n=0, d=None: word_t(sh, w, n, d)  # noqa: E731
    sfx, beeps = [], []

    def drive(cm_f):
        st_, bp = simulate(cm_f, 0.0, dur)
        beeps.extend(bp)
        return st_

    if sid == "cold_car":         # car rolls in from 80 cm to ~22 cm; yellow beeps speed up
        cm = lambda t: 80 - 58 * smooth(t / dur)  # noqa: E731
        state = drive(cm)
        camf = side_cam(cm)

        def st(t):
            base(t, car_cm=cm(t), zone=state(t)[0])
        return camf, st, sfx, beeps

    if sid == "cold_red":         # last stretch to 12 cm: red + continuous tone
        cm = lambda t: 22 - 10 * smooth(t / (dur * 0.5))  # noqa: E731
        state = drive(cm)
        camf = cam_path([(0, *side_cam(lambda t: 22)(0)), (dur, LEDC + V((-40, -90, 60)), LEDC)])

        def st(t):
            base(t, car_cm=cm(t), zone=state(t)[0])
        return camf, st, sfx, beeps

    if sid == "cold_title":
        camf = cam_path([(0, WIDE + V((-120, -220, 170)), WIDE), (dur, WIDE + V((0, -40, 330)), WIDE)])

        def st(t):
            base(t, car_cm=12, zone="red")
        return camf, st, sfx, beeps

    if sid == "hc_intro":         # macro orbit on the sensor; SPEAKER / MICROPHONE labels
        ts, tm = wt("speaker"), wt("microphone")
        camf = orbit(HCV, 75, 25, -125, -65, dur)

        def st(t):
            base(t, zone=None)
            TAGS["speaker"]["set"](fade(t, ts - 0.1, dur + 1), pop(t, ts - 0.1))
            TAGS["mic"]["set"](fade(t, tm - 0.1, dur + 1), pop(t, tm - 0.1))
        return camf, st, sfx, beeps

    if sid in ("hc_echo", "hc_burst"):   # pulses travel out to the wall card and back
        wall_cm = 25
        mid = (FACE_Y + y_at(wall_cm)) / 2
        camf = cam_path([(0, V((HCX - 360, mid - 40, 120)), V((HCX, mid, CAN_Z))),
                         (dur, V((HCX - 320, mid + 10, 95)), V((HCX, mid, CAN_Z)))])
        travel = (FACE_Y - y_at(wall_cm))

        def st(t):
            base(t, wall_on=True, pulses=True)
            wall.location = (HCX, y_at(wall_cm), 0)
            period = 2.4 if sid == "hc_echo" else 1.6
            for i, p in enumerate(PULSE):
                u = ((t - i * 0.06) % period) / period          # 0..1 round trip
                if u < 0.5:
                    d_ = travel * (u / 0.5)
                    c = CAN_T + V((0, -d_, 0))
                else:
                    d_ = travel * (1 - (u - 0.5) / 0.5)
                    c = CAN_R + V((0, -d_, 0))
                r = 4 + 0.25 * min(d_, travel)
                p.location = c * MM
                p.scale = (r * MM,) * 3
            TAGS["speaker"]["set"](1.0, 1.0)
            TAGS["mic"]["set"](1.0, 1.0)
        return camf, st, sfx, beeps

    if sid in ("wire_hc", "wire_buzzer", "wire_leds"):
        grp = {"wire_hc": "hc", "wire_buzzer": "buzzer", "wire_leds": "leds"}[sid]
        names = GROUPS[grp]
        camf = cam_path([(0, WIDE + V((-40, -170, 190)), WIDE + V((0, -10, 0))), (dur, WIDE + V((10, -140, 170)), WIDE)])
        prior = {"hc": [], "buzzer": GROUPS["hc"], "leds": GROUPS["hc"] + GROUPS["buzzer"]}[grp]

        def st(t):
            base(t, zone=None)
            gt = {}
            for nm in W:
                gt[nm] = 0.0
            for nm in prior:
                gt[nm] = 1.0
            for i, nm in enumerate(names):
                gt[nm] = smooth((t - 0.4 - i * 0.7) / 0.6)
            draw_wires(gt)
            if grp == "hc":
                for i, tn in enumerate(["t_vcc", "t_trig", "t_echo", "t_gnd"]):
                    TAGS[tn]["set"](fade(t, 0.4 + i * 0.7, dur + 1), pop(t, 0.4 + i * 0.7))
            elif grp == "buzzer":
                TAGS["t_bz"]["set"](fade(t, 0.4, dur + 1), pop(t, 0.4))
            else:
                for i, tn in enumerate(["t_red", "t_yel", "t_grn"]):
                    TAGS[tn]["set"](fade(t, 0.6 + i * 0.7, dur + 1), 1.0)
                TAGS["t_res"]["set"](fade(t, 0.3, dur + 1), 1.0)
        return camf, st, sfx, beeps

    if sid in ("test_far", "test_mid", "test_close"):
        a, b = {"test_far": (110, 70), "test_mid": (60, 24), "test_close": (24, 12)}[sid]
        cm = lambda t: a + (b - a) * smooth(t / (dur * 0.85))  # noqa: E731
        state = drive(cm)
        camf = side_cam(cm)

        def st(t):
            base(t, car_cm=cm(t), zone=state(t)[0])
        return camf, st, sfx, beeps

    if sid == "next_teaser":
        c = V((HCX + 60, y_at(5), 15))
        camf = orbit(c, 160, 90, -120, -70, dur)

        def st(t):
            base(t, teaser=True, zone="green")
            arm.rotation_euler = (0, math.radians(-90 * smooth((t - 0.8) / 1.0)), 0)
            TAGS["next"]["set"](fade(t, 0.6, dur + 1), pop(t, 0.6))
        return camf, st, sfx, beeps

    if sid == "outro":
        camf = orbit(WIDE, 330, 230, -115, -75, dur)

        def st(t):
            base(t, zone="green")
        return camf, st, sfx, beeps

    raise KeyError("no spec for shot " + sid)


# ======================================================================= render
os.makedirs(OUT, exist_ok=True)
sc.render.image_settings.file_format = "PNG"
FSTOP = {"hc_intro": 9.0, "hc_echo": 12.0, "hc_burst": 12.0}
index, OVL, ANCH = [], {}, {}
for sh in SHOTS:
    if ONLY and sh["id"] not in ONLY:
        continue
    camf, st, sfx, beeps = shot_spec(sh)
    cam.data.dof.aperture_fstop = FSTOP.get(sh["id"], 14.0)
    n = max(1, round((sh["end"] - sh["start"]) * FPS))
    index.append({"id": sh["id"], "segs": sh["segs"], "start": sh["start"], "frames": n,
                  "sfx": [{"t": round(sh["start"] + t, 3), "kind": kd} for t, kd in sorted(sfx)],
                  "beeps": [{"t": round(b, 3), "kind": "hi", "freq": 1000, "note": ""} for b in sorted(beeps)]})
    if STILLS:
        frames = [f for f in FRAMES if f <= n] if FRAMES else sorted({1, n // 2 + 1, n})
        outdir = os.path.join(OUT, "stills")
    else:
        frames = FRAMES or list(range(1, n + 1))
        outdir = os.path.join(OUT, "shots", sh["id"])
    os.makedirs(outdir, exist_ok=True)
    for f in frames:
        path = os.path.join(outdir, (sh["id"] + "_" if STILLS else "") + f"f_{f:04d}.png")
        skip = os.path.exists(path) and not (STILLS or FRAMES)
        t = (f - 1) / FPS
        p, q = camf(t)
        cam.location = p * MM
        tgt.location = q * MM
        st(t)
        bpy.context.view_layer.update()
        ov = []
        for tg in TAGS.values():
            if tg["on"] > 0.02:
                a2 = world_to_camera_view(sc, cam, tg["at"] * MM)
                b2 = world_to_camera_view(sc, cam, tg["top"] * MM)
                if a2.z > 0:
                    ov.append({"text": tg["text"], "color": tg["color"], "on": round(tg["on"], 3), "scale": tg["scale"],
                               "a": [round(a2.x, 4), round(1 - a2.y, 4)], "b": [round(b2.x, 4), round(1 - b2.y, 4)]})
        OVL.setdefault(sh["id"], {})[str(f)] = ov
        bp = world_to_camera_view(sc, cam, BZ * MM)
        ANCH.setdefault(sh["id"], {})[str(f)] = [round(bp.x, 4), round(1 - bp.y, 4)] if bp.z > 0 else None
        if skip:
            continue
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print("frame", sh["id"], f, "/", n, flush=True)
if STILLS:
    for sid, fo in OVL.items():
        json.dump(fo, open(os.path.join(OUT, "stills", sid + "_overlay.json"), "w"))
elif not FRAMES:
    for sid, fo in OVL.items():
        json.dump(fo, open(os.path.join(OUT, "shots", sid, "overlay.json"), "w"))
        json.dump(ANCH.get(sid, {}), open(os.path.join(OUT, "shots", sid, "anchors.json"), "w"))
ip = os.path.join(OUT, "shots.json")
prev = []
if os.path.exists(ip) and (ONLY or STILLS or FRAMES):
    prev = [x for x in json.load(open(ip)) if x["id"] not in {i["id"] for i in index}]
json.dump(sorted(prev + index, key=lambda x: x["start"]), open(ip, "w"), indent=1)
print("SHOTS_DONE", len(index))
