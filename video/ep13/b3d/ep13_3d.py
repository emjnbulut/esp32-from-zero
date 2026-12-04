"""Episode 13 (DRAFT) - every Blender 3D shot of "A Weather Station You Can Check from Your Phone", timed to the narration.

    blender -b -P video/ep13/b3d/ep13_3d.py -- [--shots open_breathe,dht_cage] [--frames 1,40] [--stills] [--cycles]

Same pipeline as video/ep12/b3d/ep12_3d.py (timing from video/ep13/build/schedule.json, else estimated from the
script; one Blender process per shot for the full render). Output: build/shots/<id>/f_0001.png ... + overlay.json /
anchors.json + build/shots.json. Camera grammar (creator 2 Dec 2026): one distinct move per shot (STYLE), orbit only
for the opener and the outro.
Behaviour = lessons/13-weather-station/code/weather_station/weather_station.ino:
  the sketch reads the DHT11 every 2 s (READ_EVERY_MS) -> the OLED card (weather_card.py) changes only on reads;
  the phone page reloads every 5 s (<meta refresh>) -> the phone shows the value of its last reload;
  comfort(): >27 HOT, <18 COLD, >65 % DAMP, <30 % DRY, else NICE (face smiles only on NICE).
v3 (4 Dec 2026, creator: the kit's OLED came unsoldered and broke; wiring must be readable): NO OLED. The RGB LED of
Ep 12 on the front breadboard (F22-25 b, 220 ohm F22/24/25 e-f, F11h D25 / F10g D26 / F9i D27, F23a + F5h -> F l-)
shows comfort(): green NICE, red HOT, blue COLD, purple DAMP, yellow DRY, off = no answer. Numbers: live tags (the
values the page / Serial Monitor would show). Wiring: b3d:wire_top, straight down, wires drawn on the spoken words.
Old circuit notes (OLED part no longer built): OLED Ep 10 position (B34-37 f: GND VCC SCL SDA; B34j->r- black, B35j->r+ red, B17e->B36h green SCL (D22),
B14e->B37g blue SDA (D21)), power B4e->B r+ 4 (3V3, red), B5d->B r- 5 (GND, black);
DHT11 module pins in B43h (+) / B44h (out) / B45h (-) (right of the OLED, so the OLED wires never pass in front of
the cage): B43j->B r+ 43 red, B45j->B r- 45 black, B8d (D4)->B44g yellow.
"""
import json
import math
import os
import re
import subprocess
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
EP = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(EP))
sys.path.insert(0, os.path.join(EP, "..", "b3d"))
sys.path.insert(0, HERE)
import parts_ep12 as p12  # noqa: E402
import parts_ep13 as p13  # noqa: E402
import pbl  # noqa: E402
from camgrammar import restyle  # noqa: E402
from pbl import MM, smooth  # noqa: E402
from weather_card import card  # noqa: E402
import phone_screens as PS  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


ONLY = opt("--shots", "").split(",") if opt("--shots") else None
FRAMES = [int(x) for x in opt("--frames").split(",")] if opt("--frames") else None
STILLS = "--stills" in argv
FPS = 30
OUT = os.path.join(HERE, "build")
V = Vector


# ======================================================================= timing (same rules as ep12_3d.py)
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
        t = 0.8
        for d in script["segments"]:
            ws = d["text"].split()
            dur = len(ws) / 2.45 + 0.25 * d["text"].count(",") + 0.35 * len(re.findall(r"[.!?]", d["text"]))
            words = [{"w": w, "t": dur * i / len(ws)} for i, w in enumerate(ws)]
            segs[d["id"]] = {"start": t, "end": t + dur, "words": words, "vis": d["vis"]}
            t += dur + d.get("pad", 0.35)
    order = [d["id"] for d in script["segments"]]
    shots = []
    for i, sid in enumerate(order):
        v = segs[sid]["vis"]
        if not v.startswith("b3d:"):
            continue
        name = v[4:]
        nxt = segs[order[i + 1]]["start"] if i + 1 < len(order) else segs[sid]["end"] + 1.5
        if shots and shots[-1]["id"] == name and shots[-1]["segs"][-1] == order[i - 1]:
            shots[-1]["segs"].append(sid)
            shots[-1]["end"] = nxt
        else:
            shots.append({"id": name, "segs": [sid], "start": segs[sid]["start"], "end": nxt})
    return segs, shots


SEGS, SHOTS = load_timing()


def _norm(w):
    return re.sub(r"[^a-z0-9]", "", w.lower())


def word_t(shot, word, nth=0):
    want = _norm(word)
    k_ = 0
    for sid in shot["segs"]:
        s = SEGS[sid]
        for w in s["words"]:
            if _norm(w["w"]).startswith(want):
                if k_ == nth:
                    return s["start"] + w["t"] - shot["start"]
                k_ += 1
    raise KeyError(f"{shot['id']}: word {word!r} #{nth} not found")


# ======================================================================= phone screens (PIL runs in the venv)
PHONE_DIR = os.path.join(OUT, "phone")


def ensure_phone_screens():
    src = os.path.join(HERE, "phone_screens.py")
    pngs = [os.path.join(PHONE_DIR, s + ".png") for s in PS.STATES]
    if all(os.path.exists(p) and os.path.getmtime(p) >= os.path.getmtime(src) for p in pngs):
        return
    py = os.path.join(ROOT, ".venv", "Scripts", "python.exe")
    subprocess.run([py if os.path.exists(py) else "python", src], check=True)


ensure_phone_screens()
_IMG = {}


def phone_img(state):
    if state not in _IMG:
        _IMG[state] = bpy.data.images.load(os.path.join(PHONE_DIR, state + ".png"), check_existing=True)
    return _IMG[state]


# ======================================================================= scene
k = pbl.Kit(fps=FPS, engine="CYCLES" if ("--cycles" in argv or os.environ.get("PBL_CYCLES")) else "EEVEE")  # PBL_CYCLES=1: blender itself grabs --cycles
k.desk()
F, B = k.boards()
esp = k.esp32(hot={"3V3", "GND", "D4", "D25", "D26", "D27"})
usb = k.usb_cable()
cam, tgt = k.camera(lens=50, fstop=10.0)
dht = p13.dht11(k, B, (43, 44, 45), "h")
rgb = k.rgb_led([F.hole(22, "b"), F.hole(23, "b"), F.hole(24, "b"), F.hole(25, "b")])  # v3: the comfort light
RES = [k.resistor(F.hole(c, "e"), F.hole(c, "f"), name="res_%d" % c) for c in (22, 24, 25)]
W = {}
W["pwr_red"] = k.wire(B.hole(4, "e"), B.rail(4, "r", "+"), "red", name="pwr_red")
W["pwr_blk"] = k.wire(B.hole(5, "d"), B.rail(5, "r", "-"), "black", name="pwr_blk")
W["led_gnd"] = k.wire(F.hole(5, "h"), F.rail(5, "l", "-"), "black", name="led_gnd")
W["rgb_k"] = k.wire(F.hole(23, "a"), F.rail(23, "l", "-"), "black", name="rgb_k")
W["rgb_r"] = k.wire(F.hole(11, "h"), F.hole(22, "h"), "red", h=6, name="rgb_r")
W["rgb_g"] = k.wire(F.hole(10, "g"), F.hole(24, "g"), "green", h=8, name="rgb_g")
W["rgb_b"] = k.wire(F.hole(9, "i"), F.hole(25, "i"), "blue", h=10, name="rgb_b")
LEDW = ("led_gnd", "rgb_k", "rgb_r", "rgb_g", "rgb_b")
W["dht_vcc"] = k.wire(B.hole(43, "j"), B.rail(43, "r", "+"), "red", name="dht_vcc")
W["dht_gnd"] = k.wire(B.hole(45, "j"), B.rail(45, "r", "-"), "black", name="dht_gnd")
W["dht_out"] = k.wire(B.hole(8, "d"), B.hole(44, "g"), "yellow", h=16, name="dht_out")
W["dht_out_bad"] = k.wire(B.hole(8, "d"), B.hole(47, "g"), "yellow", h=16, name="dht_out_bad")  # trouble: wrong hole
PULSE = p13.pulses(k, W["dht_out"], n=12)
PHONE = p12.phone(k, (152, -66, 0), tilt_deg=68.0, yaw_deg=-28.0)
DC = dht["center"]
BREATH = p13.breath(k, DC + V((60, -60, 16)), DC + V((2, -7, 0)))
SHX = 8.94 - 0.4 - 6.3 - 17.8 / 2
HEAT = p13.heat_shimmer(k, V((SHX, 0, esp["pcb_top"] + 3.0)))
k.lights(center=(0.03, 0.0, 0.0), key=2.2)
k.glare(threshold=2.5)
sc = k.scene

OC = rgb["top"] + V((0, 0, -4))  # v3: shots that framed the OLED now frame the comfort light
ESPC = V((-17, 0, 14))
D4 = B.hole(8, "d")
PTOP = PHONE["top"]()
SCRC = PHONE["world"](0.5, 0.5)
SN = (PHONE["group"].matrix_world.to_3x3() @ V((0, 0, 1))).normalized()
DESK_Q = V((84, -30, 24))
DESK_P = V((72, -372, 218))
BOARD_Q = V((12, 12, 12))
BOARD_P = V((0, -230, 190))
DHT_P = DC + V((18, -78, 30))    # macro on the cage, a little from the right (OLED stays out of the way) and above

TAGS = {}
STATE = {"mood": "NICE"}


def tag(name, text, at, color="#ffb547", lift=9.0):
    TAGS[name] = k.tag(text, at, color, lift)
    TAGS[name]["text0"] = text
    return TAGS[name]


tag("new", "new: DHT11", dht["top"], "#5fb6e8", lift=10)
tag("temp", "temperature", dht["bead"], "#ff8a2a", lift=12)
tag("hum", "humidity", dht["plate"] + V((0, 0, 4)), "#5fb6e8", lift=12)
tag("ep10", "Ep 6", rgb["top"], "#ff6b8b", lift=12)
tag("ep12", "Ep 12", PTOP, "#ffd166", lift=8)
tag("plus", "+  3V3", dht["pins"][0] + V((0, 4, 0)), "#e5484d", lift=16)
tag("out", "out  GPIO 4", dht["pins"][1] + V((0, 4, 0)), "#f2c037", lift=24)
tag("minus", "-  GND", dht["pins"][2] + V((0, 4, 0)), "#c3cbd7", lift=16)
tag("d4", "GPIO 4", D4, "#f2c037", lift=12)
tag("stays", "stays: 25 / 26 / 27", rgb["top"], "#ff6b8b", lift=14)
tag("hval", "humidity 40 %", DC + V((0, 2, 6)), "#5fb6e8", lift=18)
tag("tval", "23.4 °C", DC + V((-3, 2, 6)), "#ff8a2a", lift=26)
tag("mood", "NICE", rgb["top"], "#2fbf71", lift=10)
tag("noans", "page: no answer", rgb["top"], "#e5484d", lift=12)
tag("fm", "bent or short pins? 3 female-to-male wires", DC, "#ffd166", lift=0)


def top_tag(name, text, at, color, dx=0.0, dy=-14.0):
    """a label seen from straight above: the leader goes sideways on the board, not up into the camera"""
    tg = tag(name, text, at, color, lift=0.0)
    tg["top"] = V(at) + V((dx, dy, 0))
    return tg


top_tag("p_d25", "D25", F.hole(11, "j"), "#ff6b6b", dx=-2, dy=-16)
top_tag("p_d26", "D26", F.hole(10, "j"), "#2fbf71", dx=-10, dy=-24)
top_tag("p_d27", "D27", F.hole(9, "j"), "#5b9cff", dx=-18, dy=-32)
top_tag("p_d4", "D4", B.hole(8, "a"), "#f2c037", dx=-6, dy=18)
top_tag("p_3v3", "3V3", B.hole(4, "a"), "#e5484d", dx=-14, dy=18)
top_tag("p_gnd", "GND", B.hole(5, "a"), "#cbd5e1", dx=-2, dy=26)
top_tag("t_plus", "+ → 3V3 line", dht["pins"][0], "#e5484d", dx=-30, dy=6)
top_tag("t_out", "out → D4", dht["pins"][1], "#f2c037", dx=4, dy=-18)
top_tag("t_minus", "− → GND line", dht["pins"][2], "#cbd5e1", dx=28, dy=4)
TAGS["fm"]["top"] = DC + V((6, -46, 0))  # into the empty board area below the sensor

# ---- v3 comfort light: comfort() of the sketch -> the LED color
MOOD_COL = {"NICE": (0, 1, 0), "HOT": (1, 0, 0), "COLD": (0, 0, 1), "DAMP": (0.63, 0, 1), "DRY": (1, 0.63, 0)}
MOOD_HEX = {"NICE": "#2fbf71", "HOT": "#ff6b6b", "COLD": "#5b9cff", "DAMP": "#b77dff", "DRY": "#ffd166"}


def comfort(temp, hum):
    if temp is None:
        return None
    if temp > 27:
        return "HOT"
    if temp < 18:
        return "COLD"
    if hum > 65:
        return "DAMP"
    if hum < 30:
        return "DRY"
    return "NICE"
tag("res", "pull-up already here", dht["res"], "#e9bd55", lift=14)
tag("wrong", "wrong hole", B.hole(47, "g"), "#e5484d", lift=10)
tag("warm", "warm air", V((SHX, 0, esp["pcb_top"] + 3.0)), "#ff9a4a", lift=22)
tag("minmax", "max / min?", PTOP, "#ffd166", lift=8)
tag("chip", "tiny chip", DC + V((3, 3, 3)), "#7fe8de", lift=12)


def vis(group, on):
    for o in [group] + list(group.children_recursive):
        o.hide_render = not on


def fade(t, t0, t1, ramp=0.25):
    return smooth((t - t0) / ramp) * (1 - smooth((t - t1) / ramp))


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


def orbit(center, radius, height, a0, a1, dur, lift_target=0.0):
    def f(t):
        u = smooth(t / dur) * 0.6 + 0.4 * (t / dur)
        a = math.radians(a0 + (a1 - a0) * u)
        return center + V((radius * math.cos(a), radius * math.sin(a), height)), center + V((0, 0, lift_target))
    return f


def phone_cam(dist=225.0, side=-18.0, up=8.0):
    return SCRC + SN * dist + V((side, 0, up)), SCRC + V((0, 0, 1.0))


# ---- the weather model: what the sensor "feels", what the sketch shows
T0, H0 = 23.4, 45


def breath_h(t, tb, peak=90.0, base=40.0, rise=2.2, hold=1.5, fall=12.0):
    """humidity at the sensor after a breath at tb: quick rise, short hold, slow drying"""
    if t < tb:
        return base
    u = t - tb
    if u < rise:
        return base + (peak - base) * smooth(u / rise)
    if u < rise + hold:
        return peak
    return base + (peak - base) * math.exp(-(u - rise - hold) / fall)


def read_at(t, period=2.0, phase=0.0):
    """time of the sketch's last read (every 2 s)"""
    return math.floor((t - phase) / period) * period + phase


def base(t, temp=T0, hum=H0, phone=None, show_phone=True, wires=None, power=True, cut=0.0, wet=0.0, warm=0.0,
         chip=0.0, breath=None, pulses=None, heat=0.0, scr=None, bad_wire=False):
    for n, w in W.items():
        w["draw"](0.0 if n == "dht_out_bad" else 1.0)
    if wires is not None:
        for n, w in W.items():
            w["draw"](wires.get(n, 0.0))
    if bad_wire:
        W["dht_out"]["draw"](0.0)
        W["dht_out_bad"]["draw"](1.0)
    k.pwr_mat.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 30.0 if power else 0.0
    dht["power"](power)
    dht["cut"](cut)
    dht["wet"](wet)
    dht["warm"](warm)
    dht["chip"](chip)
    # v3: no OLED object in the scene, so no k.set_screen()
    for n in LEDW:
        if wires is None:
            W[n]["draw"](1.0)
    for r_ in RES:
        vis(r_["group"], True)
    mood = None if (scr == "noanswer" or not power) else comfort(temp, hum)
    rgb["set"](MOOD_COL[mood] if mood else (0, 0, 0), 1.0 if mood else 0.0)
    STATE["mood"] = mood
    vis(PHONE["group"], show_phone)
    if show_phone:  # hidden phone: no screen image needed (led_comfort uses values the page images do not cover)
        PHONE["set_screen"](phone_img(phone or PS.wstate(temp, hum)))
    PHONE["set_tap"](0.5, 0.5, 0.0, -1)
    BREATH["set"](*(breath or (0.0, 0.0)))
    PULSE["set"](*(pulses or (0.0, 0.0)))
    HEAT["set"](heat, 1.0, t)
    for tg in TAGS.values():
        tg["set"](0.0)
        tg["text"] = tg["text0"]


def hum_shown(t, tb, **kw):
    """the OLED value: the last 2-second read of the breath curve, rounded like print(h, 0)"""
    return breath_h(read_at(t, phase=0.3), tb, **kw)


def page_state(t, tb, temp=T0, **kw):
    """the phone page: value of the last 5-second reload; *_r while the reload is in flight (0.35 s)"""
    tr = math.floor((t - 0.2) / 5.0) * 5.0 + 0.2
    h = round(breath_h(read_at(tr, phase=0.3), tb, **kw))
    h = max(38, min(92, h))
    reloading = 0 <= t - (tr + 5.0) + 0.35 < 0.35
    return PS.wstate(temp, h, reload=reloading)


# ======================================================================= shots
def shot_spec(sh):
    sid, dur = sh["id"], sh["end"] - sh["start"]
    wt = lambda w, n=0: word_t(sh, w, n)  # noqa: E731
    sfx = []

    if sid == "open_breathe":     # macro: a breath rolls in, the plate drinks it, the OLED counts 40 -> 90
        tb = 0.6
        sfx.append((tb, "whoosh"))
        camf = cam_path([(0, DHT_P + V((-30, -20, 10)), DC), (dur, DHT_P, DC)])

        def st(t):
            h = hum_shown(t, tb)
            base(t, hum=h, breath=((t - tb) / 1.6, 1.0), show_phone=False)
            TAGS["hval"]["text"] = "humidity %d %%" % round(h)
            TAGS["hval"]["set"](1.0, 1.5)
        return camf, st, sfx

    if sid == "open_phone":       # phone + comfort LED side by side, both follow the same values
        tb = -3.0
        # v3: frame the comfort LED (front-left) together with the phone page
        camf = cam_path([(0, DESK_P + V((-14, 20, -10)), DESK_Q + V((4, -24, 0))), (dur, DESK_P + V((-14, 20, -10)), DESK_Q + V((4, -24, 0)))])

        def st(t):
            base(t, hum=hum_shown(t, tb), phone=page_state(t, tb))
        return camf, st, sfx

    if sid == "open_orbit":       # hero orbit: board, glowing one data wire, the sensor
        camf = orbit(V((25, 12, 0)), 310, 210, -112, -72, dur, lift_target=12.0)

        def st(t):
            base(t, show_phone=False, pulses=(t % 2.0, 1.0))
        return camf, st, sfx

    if sid == "open_title":       # OLED "Ep 10", phone "Ep 12", DHT11 "new"
        t1, t2, t3 = 0.2, wt("LED"), wt("phone")
        camf = cam_path([(0, DESK_P, DESK_Q), (dur, DESK_P + V((0, 40, -20)), DESK_Q)])

        def st(t):
            base(t)
            TAGS["new"]["set"](fade(t, t1, dur + 1))
            TAGS["ep10"]["set"](fade(t, t2, dur + 1))
            TAGS["ep12"]["set"](fade(t, t3, dur + 1))
        return camf, st, sfx

    if sid == "dht_cage":         # the blue cage, two tags
        camf = cam_path([(0, DHT_P + V((-6, -40, 14)), DC), (dur, DHT_P + V((4, 8, -4)), DC)])
        tt, th = wt("temperature"), wt("humidity")

        def st(t):
            base(t, show_phone=False)
            TAGS["temp"]["set"](fade(t, tt, dur + 1))
            TAGS["hum"]["set"](fade(t, th, dur + 1))
        return camf, st, sfx

    if sid == "dht_humid":        # cut-away: the plate soaks up droplets
        tc = 0.4
        tw = wt("wetter")
        camf = cam_path([(0, DC + V((-10, -48, 16)), dht["plate"]), (dur, DC + V((-8, -40, 12)), dht["plate"])])

        def st(t):
            base(t, show_phone=False, cut=smooth((t - tc) / 0.8), wet=smooth((t - tw) / 2.5),
                 breath=((t - tw + 0.6) / 1.8, 0.6))
            TAGS["hum"]["set"](fade(t, tc + 0.6, dur + 1))
        return camf, st, sfx

    if sid == "dht_therm":        # cut-away: thermistor bead glows as heat passes
        camf = cam_path([(0, dht["bead"] + V((14, -36, 14)), dht["bead"]), (dur, dht["bead"] + V((12, -30, 10)), dht["bead"])])

        def st(t):
            base(t, show_phone=False, cut=1.0, warm=0.55 + 0.45 * math.sin(t * 2.4) ** 2)
            TAGS["temp"]["set"](fade(t, 0.3, dur + 1))
        return camf, st, sfx

    if sid == "dht_pulses":       # the chip lights, pulses run down the yellow wire to GPIO 4
        tc = wt("chip")
        tp = wt("pulses") - 0.6
        camf = cam_path([(0, V((14, -150, 120)), (DC + D4) / 2 + V((0, 0, 4))), (dur, V((-6, -140, 112)), (DC + D4) / 2 + V((-10, 0, 4)))])

        def st(t):
            base(t, show_phone=False, cut=1.0, chip=fade(t, tc, dur + 1))
            PULSE["set"](max(0.0, t - tp) % 2.4, 1.0 if t >= tp else 0.0)
            TAGS["chip"]["set"](fade(t, tc, tp + 0.4))
            TAGS["d4"]["set"](fade(t, tp + 0.6, dur + 1))
        return camf, st, sfx

    if sid == "wire_top":         # v3: straight down; the LED wiring stays, then the DHT11 wires one by one
        tp, tm, to = wt("plus"), wt("minus"), wt("out")
        tbent = wt("Bent")
        mid = (F.hole(23, "a") + B.rail(43, "r", "-")) / 2 + V((14, 0, 0))  # both boards incl. the back power rails
        camf = cam_path([(0, mid + V((0, -1.0, 330)), mid), (dur, mid + V((0, -1.0, 315)), mid)])

        def st(t):
            w = {n: 1.0 for n in LEDW + ("pwr_red", "pwr_blk")}
            w["dht_vcc"] = smooth((t - tp) / 0.7)
            w["dht_gnd"] = smooth((t - tm) / 0.7)
            w["dht_out"] = smooth((t - to) / 1.0)
            base(t, show_phone=False, wires=w, power=t >= to + 1.0)
            on = lambda t0: smooth((t - t0 + 0.1) / 0.3)  # noqa: E731
            for n in ("p_d25", "p_d26", "p_d27"):
                TAGS[n]["set"](on(0.3) * (1 - smooth((t - tp + 1.2) / 0.3)), 1.3)
            TAGS["stays"]["set"](on(0.6) * (1 - smooth((t - tp + 1.2) / 0.3)), 1.2)
            TAGS["p_3v3"]["set"](on(tp), 1.3)
            TAGS["t_plus"]["set"](on(tp), 1.2)
            TAGS["p_gnd"]["set"](on(tm), 1.3)
            TAGS["t_minus"]["set"](on(tm), 1.2)
            TAGS["p_d4"]["set"](on(to), 1.3)
            TAGS["t_out"]["set"](on(to), 1.2)
            TAGS["fm"]["set"](on(tbent), 1.2)
        return camf, st, sfx

    if sid == "led_comfort":      # v3: the light cycles through the comfort colors on the spoken words
        ws = [("green", "NICE", (T0, H0)), ("red", "HOT", (29.0, H0)), ("blue", "COLD", (16.0, H0)),
              ("purple", "DAMP", (T0, 80)), ("yellow", "DRY", (T0, 25))]
        times = [(wt(w), m, v) for w, m, v in ws]
        camf = cam_path([(0, OC + V((-10, -70, 56)), OC), (dur, OC + V((-6, -54, 44)), OC)])

        def st(t):
            temp, hum, mood = T0, H0, "NICE"
            for t0, m, v in times:
                if t >= t0 - 0.15:
                    temp, hum, mood = v[0], v[1], m
            base(t, temp=temp, hum=hum, show_phone=False)
            TAGS["mood"]["text"] = mood
            TAGS["mood"]["color"] = MOOD_HEX[mood]
            TAGS["mood"]["set"](1.0, 1.6)
        return camf, st, sfx

    if sid == "wire_keep":        # (v2, unused) the OLED and its four wires stay
        camf = cam_path([(0, OC + V((-30, -110, 90)), OC + V((-14, 6, 0))), (dur, OC + V((-30, -110, 90)), OC + V((-14, 6, 0)))])

        def st(t):
            base(t, show_phone=False, wires={n: 1.0 for n in ("pwr_red", "pwr_blk", "oled_gnd", "oled_vcc", "scl", "sda")})
            TAGS["stays"]["set"](fade(t, 0.3, dur + 1))
        return camf, st, sfx

    if sid == "wire_dht":         # three wires go in one by one: + / - / out
        tp, tm, to = wt("plus"), wt("minus"), wt("out")
        keep = {n: 1.0 for n in ("pwr_red", "pwr_blk", "oled_gnd", "oled_vcc", "scl", "sda")}
        sfx += [(tp + 0.7, "click"), (tm + 0.7, "click"), (to + 1.0, "click")]
        camf = cam_path([(0, DC + V((30, -95, 66)), DC + V((0, 4, -8))), (to - 0.3, DC + V((36, -100, 70)), DC + V((-4, 4, -8))),
                         (dur, V((0, -175, 150)), (DC + D4) / 2)])

        def st(t):
            w = dict(keep)
            w["dht_vcc"] = smooth((t - tp) / 0.7)
            w["dht_gnd"] = smooth((t - tm) / 0.7)
            w["dht_out"] = smooth((t - to) / 1.0)
            base(t, show_phone=False, wires=w, power=t >= to + 1.0)
            TAGS["plus"]["set"](fade(t, tp, dur + 1))
            TAGS["minus"]["set"](fade(t, tm, dur + 1))
            TAGS["out"]["set"](fade(t, to, dur + 1))
        return camf, st, sfx

    if sid == "wire_board":       # macro on the module's resistor
        camf = cam_path([(0, dht["res"] + V((-10, -48, 16)), dht["res"]), (dur, dht["res"] + V((-8, -36, 12)), dht["res"])])

        def st(t):
            base(t, show_phone=False)
            TAGS["res"]["set"](fade(t, 0.4, dur + 1))
        return camf, st, sfx

    if sid == "oled_card":        # (v2, unused) OLED close-up
        camf = cam_path([(0, OC + V((-6, -64, 52)), OC), (dur, OC + V((-4, -50, 40)), OC)])
        tf = wt("face")

        def st(t):
            s = card(T0, H0) if t >= tf - 0.3 else card(T0, 72)   # DAMP (flat face) -> NICE (smile) as the room airs
            base(t, show_phone=False, scr=s)
        return camf, st, sfx

    if sid == "phone_side":       # join the Wi-Fi, page opens, same values as the OLED
        tj = wt("opens")
        tn = wt("house")
        camf = cam_path([(0, *phone_cam(240, -14, 8)), (tn - 0.2, *phone_cam(230, -10, 6)), (dur, DESK_P + V((20, 40, -30)), DESK_Q + V((30, -20, 0)))])

        def st(t):
            ph = "wifi_tap" if t < tj else ("wifi_connected" if t < tn - 0.6 else PS.wstate(T0, H0))
            base(t, phone=ph)
            PHONE["set_tap"](*PS.TAPS["wifi_net"], fade(t, tj - 0.5, tj + 0.2), -1)
        return camf, st, sfx

    if sid == "breathe_test":     # breath again, both screens climb, then dry slowly (time-lapse)
        tb = wt("breathe") + 0.2
        sfx.append((tb, "whoosh"))
        tl = wt("minute")
        # three framings with hard cuts: OLED close while the number climbs, phone close once its page has reloaded
        # with the high value, wide for the slow drying (time-lapse)
        t_ph = min(tl - 0.4, tb + 6.4)
        oled_q = (OC + DC) * 0.5                     # v3: sensor + comfort light together
        oled_p = oled_q + V((-10, -150, 110))
        ph_p, ph_q = phone_cam(230, -14, 8)
        mid = (OC + SCRC) * 0.5 + V((0, 0, -6))
        wide_p, wide_q = mid + V((-20, -270, 150)), mid

        def camf(t):
            if t < t_ph:
                u = t / max(0.1, t_ph)
                return oled_q + (oled_p - oled_q) * (1 - 0.04 * u), oled_q
            if t < tl:
                u = (t - t_ph) / max(0.1, tl - t_ph)
                return ph_q + (ph_p - ph_q) * (1 - 0.04 * u), ph_q
            u = (t - tl) / max(0.1, dur - tl)
            return wide_q + (wide_p - wide_q) * (1 - 0.03 * u), wide_q

        def clock(t):   # after "minute" the drying runs 8x faster (time-lapse)
            return t if t < tl else tl + (t - tl) * 8.0

        def st(t):
            c = clock(t)
            h = hum_shown(c, tb)
            base(t, hum=h, phone=page_state(c, tb), breath=((t - tb) / 1.6, 1.0))
            if t < t_ph:  # close on sensor + light: the reading as a live label, the light turns purple above 65 %
                TAGS["hval"]["text"] = "humidity %d %%" % round(h)
                TAGS["hval"]["set"](1.0, 1.5)
                TAGS["mood"]["text"] = STATE["mood"] or ""
                TAGS["mood"]["color"] = MOOD_HEX.get(STATE["mood"], "#ffffff")
                TAGS["mood"]["set"](1.0, 1.4)
        return camf, st, sfx

    if sid == "trouble_nan":      # data wire in the wrong hole -> "no answer"; back in 4 -> numbers return
        tfix = dur * 0.68
        aim = (OC + DC) * 0.5 + V((0, 4, 0))
        camf = cam_path([(0, aim + V((-10, -120, 92)), aim), (tfix, aim + V((-10, -120, 92)), aim),
                         (dur, OC + V((-6, -60, 48)), OC)])
        sfx.append((tfix, "click"))

        def st(t):
            bad = t < tfix
            base(t, show_phone=False, bad_wire=bad, scr="noanswer" if bad else None)
            TAGS["wrong"]["set"](fade(t, 0.4, tfix - 0.2))
            TAGS["noans"]["set"](fade(t, 0.6, tfix - 0.1), 1.2)
        return camf, st, sfx

    if sid == "trouble_heat":     # warm air rises from the ESP32 chip; the reading drops when the sensor gets room
        ta = wt("distance") - 0.4
        temps = [25.6, 25.1, 24.6, 24.1, 23.6]
        camf = cam_path([(0, V((-10, -165, 120)), (ESPC + DC) / 2), (dur, V((20, -165, 120)), (ESPC + DC) / 2 + V((30, 0, 0)))])

        def st(t):
            i = 0 if t < ta else min(len(temps) - 1, int((t - ta) / 1.0) + 1)
            base(t, temp=temps[i], show_phone=False, heat=1.0 - 0.7 * smooth((t - ta) / 1.5))
            TAGS["tval"]["text"] = "%.1f °C" % temps[i]
            TAGS["tval"]["set"](1.0, 1.4)
            TAGS["warm"]["set"](fade(t, 0.4, ta + 0.6))
        return camf, st, sfx

    if sid == "challenge":        # phone page with an extra max / min line
        camf = cam_path([(0, *phone_cam(250, -18, 10)), (dur, *phone_cam(205, -10, 6))])

        def st(t):
            base(t, phone=PS.wstate(T0, H0, mm=True))
            TAGS["minmax"]["set"](fade(t, 0.5, dur + 1))
        return camf, st, sfx

    if sid == "outro":            # orbit, the card
        camf = orbit(V((70, -20, 0)), 380, 230, -72, -108, dur, lift_target=14.0)

        def st(t):
            base(t)
        return camf, st, sfx

    raise KeyError(sid)


# camera grammar (video/b3d/camgrammar.py): one distinct move per shot, orbit only for the opener and the outro
STYLE = {"open_breathe": "push", "open_phone": "lock", "open_orbit": "orbit", "open_title": "cut", "dht_cage": "push",
         "dht_humid": "lock", "dht_therm": "lock", "dht_pulses": "truck", "wire_keep": "lock", "wire_dht": "keep",
         "wire_board": "push", "oled_card": "push", "wire_top": "lock", "led_comfort": "push", "phone_side": "keep", "breathe_test": "keep", "trouble_nan": "keep",
         "trouble_heat": "truck", "challenge": "push", "outro": "orbit"}

# ======================================================================= thumbnail hero frame
if "--hero" in argv or "--hero2" in argv:
    # --hero  -> ep13_hero.png  : DHT11 + OLED at 90 %, the breath rolling in (thumbnail C)
    # --hero2 -> ep13_hero2.png : OLED + the phone page showing the same values (thumbnail D)
    two = "--hero2" in argv
    if not two:
        subj = DC + V((0, 0, 4))                # v3: the sensor and the breath (the LED sits far away now)
        aim = subj + V((-30, 0, 0))            # subject on the right half, the title goes on the left
        base(0.0, hum=90, breath=(0.82, 1.0), show_phone=False)  # v3: the light is purple (DAMP)
        cam.location = (subj + V((34, -142, 74))) * MM
    else:
        subj = SCRC * 0.8 + DC * 0.2            # v3: phone page + sensor on the right half
        aim = subj + V((-55, 0, 0))
        base(0.0, hum=62, phone=PS.wstate(T0, 62))
        cam.location = (subj + V((-10, -330, 160))) * MM
    tgt.location = aim * MM
    cam.data.dof.aperture_fstop = 9.0
    sc.render.image_settings.file_format = "PNG"
    sc.render.filepath = os.path.join(ROOT, "video", "thumbs", "build", "ep13_hero2.png" if two else "ep13_hero.png")
    bpy.ops.render.render(write_still=True)
    print("hero ->", sc.render.filepath)
    sys.exit(0)

# ======================================================================= render
os.makedirs(OUT, exist_ok=True)
sc.render.image_settings.file_format = "PNG"
FSTOP = {"wire_top": 40.0, "led_comfort": 16.0, "open_breathe": 14.0, "dht_humid": 16.0, "dht_therm": 16.0, "wire_board": 14.0, "oled_card": 16.0}
DEFAULT_FSTOP = 18.0
index = []
OVL = {}
ANCH = {}
for sh in SHOTS:
    if ONLY and sh["id"] not in ONLY:
        continue
    camf, st, sfx = shot_spec(sh)
    camf = restyle(STYLE.get(sh["id"], "push"), camf, sh["end"] - sh["start"])
    cam.data.dof.aperture_fstop = FSTOP.get(sh["id"], DEFAULT_FSTOP)
    n = max(1, round((sh["end"] - sh["start"]) * FPS))
    index.append({"id": sh["id"], "segs": sh["segs"], "start": sh["start"], "frames": n,
                  "sfx": [{"t": round(sh["start"] + t, 3), "kind": kd} for t, kd in sorted(sfx)], "beeps": []})
    if STILLS:
        frames = sorted({1, n // 2 + 1, n})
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
        ANCH.setdefault(sh["id"], {})[str(f)] = None
        if skip:
            continue
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
        print("frame", sh["id"], f, "/", n, flush=True)
if not STILLS and not FRAMES:
    for sid, frames_ov in OVL.items():
        json.dump(frames_ov, open(os.path.join(OUT, "shots", sid, "overlay.json"), "w"))
        json.dump(ANCH.get(sid, {}), open(os.path.join(OUT, "shots", sid, "anchors.json"), "w"))
elif STILLS:
    for sid, frames_ov in OVL.items():
        json.dump(frames_ov, open(os.path.join(OUT, "stills", sid + "_overlay.json"), "w"))
prev = []
ip = os.path.join(OUT, "shots.json")
if os.path.exists(ip) and (ONLY or STILLS or FRAMES):
    prev = [x for x in json.load(open(ip)) if x["id"] not in {i["id"] for i in index}
            and x["id"] in {sh["id"] for sh in SHOTS}]  # drop shots the script no longer has
json.dump(sorted(prev + index, key=lambda x: x["start"]), open(ip, "w"), indent=1)
print("shots:", len(index))
