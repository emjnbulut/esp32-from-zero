"""Blender shots of the weather-station Short (vertical 1080x1920), driven by story.py. Language: env BREATHE_LANG.

    blender -b -P video/short3d/breathe/scene3d.py -- --lang en --shot cage          # all frames of one shot (resumable)
    blender -b -P video/short3d/breathe/scene3d.py -- --lang en --at 1.0,12.0        # stills at global times

One Blender process per shot (make.py does that). Output: build/<lang>/shots/<id>/f_0001.png ... + anchors.json
(projected OLED / DHT11 / phone / tags per frame).
Circuit + props = the Episode 13 shot script (video/ep13/b3d/ep13_3d.py): OLED B34-37 f (Ep 10 wires), DHT11 module
B43-45 h, B43j->r+ red, B45j->r- black, B8d (D4)->B44g yellow; props from video/b3d/parts_ep13.py (cut-away cage,
droplets, thermistor glow, pulses on the data wire, breath puff), the OLED card from video/ep13/b3d/weather_card.py and
the phone page images from video/ep13/b3d/phone_screens.py (all imported, not copied). No buzzer / RGB / button here.
"""
import json
import math
import os
import subprocess
import sys

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector


HERE = os.path.dirname(os.path.abspath(sys.argv[sys.argv.index("-P") + 1]))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
EP13 = os.path.join(ROOT, "video", "ep13", "b3d")
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(ROOT, "video", "b3d"))
sys.path.insert(0, EP13)
import parts_ep12 as p12  # noqa: E402
import parts_ep13 as p13  # noqa: E402
import pbl  # noqa: E402
import phone_screens as PS  # noqa: E402
from pbl import MM, smooth  # noqa: E402
from weather_card import card  # noqa: E402
import story as S  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


ST = S.Story(opt("--lang"))
FPS = S.FPS
OUT = ST.B
V = Vector

# phone page images (PIL, the Ep 13 script's own; generated in the venv only when missing - 600+ files, ep13's build)
PHONE_DIR = os.path.join(EP13, "build", "phone")
if not all(os.path.exists(os.path.join(PHONE_DIR, s + ".png")) for s in PS.STATES):
    subprocess.run([os.path.join(ROOT, ".venv", "Scripts", "python.exe"), os.path.join(EP13, "phone_screens.py")], check=True)

# ======================================================================= scene (= video/ep13/b3d/ep13_3d.py)
k = pbl.Kit(fps=FPS, res=(1080, 1920))
k.desk()
F, B = k.boards()
esp = k.esp32(hot={"3V3", "GND", "D4", "D25", "D26", "D27"})  # v3 (4 Dec): no OLED, comfort LED
usb = k.usb_cable()
cam, tgt = k.camera(lens=26, fstop=18.0)
dht = p13.dht11(k, B, (43, 44, 45), "h")
W = {}
W["pwr_red"] = k.wire(B.hole(4, "e"), B.rail(4, "r", "+"), "red", name="pwr_red")
W["pwr_blk"] = k.wire(B.hole(5, "d"), B.rail(5, "r", "-"), "black", name="pwr_blk")
rgb = k.rgb_led([F.hole(22, "b"), F.hole(23, "b"), F.hole(24, "b"), F.hole(25, "b")])  # Ep 13 v3 comfort light
RES = [k.resistor(F.hole(c, "e"), F.hole(c, "f"), name="res_%d" % c) for c in (22, 24, 25)]
W["led_gnd"] = k.wire(F.hole(5, "h"), F.rail(5, "l", "-"), "black", name="led_gnd")
W["rgb_k"] = k.wire(F.hole(23, "a"), F.rail(23, "l", "-"), "black", name="rgb_k")
W["rgb_r"] = k.wire(F.hole(11, "h"), F.hole(22, "h"), "red", h=6, name="rgb_r")
W["rgb_g"] = k.wire(F.hole(10, "g"), F.hole(24, "g"), "green", h=8, name="rgb_g")
W["rgb_b"] = k.wire(F.hole(9, "i"), F.hole(25, "i"), "blue", h=10, name="rgb_b")
W["dht_vcc"] = k.wire(B.hole(43, "j"), B.rail(43, "r", "+"), "red", name="dht_vcc")
W["dht_gnd"] = k.wire(B.hole(45, "j"), B.rail(45, "r", "-"), "black", name="dht_gnd")
W["dht_out"] = k.wire(B.hole(8, "d"), B.hole(44, "g"), "yellow", h=16, name="dht_out")
for w in W.values():
    w["draw"](1.0)
PULSE = p13.pulses(k, W["dht_out"], n=12)
PHONE = p12.phone(k, (96, -108, 0), tilt_deg=66.0, yaw_deg=-6.0)   # in front of the board's right half: phone + board stack up
BREATH = p13.breath(k, dht["center"] + V((60, -60, 16)), dht["center"] + V((2, -7, 0)))
k.lights(center=(0.03, 0.0, 0.0), key=2.2)
k.glare(threshold=2.5)
sc = k.scene
IMG = {}


def phone_img(state):
    if state not in IMG:
        IMG[state] = bpy.data.images.load(os.path.join(PHONE_DIR, state + ".png"), check_existing=True)
    return IMG[state]


OC = rgb["top"] + V((0, 0, -4))  # v3: the comfort light replaces the OLED card
MOOD_COL = {"NICE": (0, 1, 0), "HOT": (1, 0, 0), "COLD": (0, 0, 1), "DAMP": (0.63, 0, 1), "DRY": (1, 0.63, 0)}
DC = dht["center"]
D4 = B.hole(8, "d")
PTOP = PHONE["top"]()
SCRC = PHONE["world"](0.5, 0.5)
SN = (PHONE["group"].matrix_world.to_3x3() @ V((0, 0, 1))).normalized()  # screen normal
print("positions OC", tuple(OC), "DC", tuple(DC), "SCRC", tuple(SCRC), "D4", tuple(D4))
TAGAT = {"temp": dht["bead"] + V((0, 0, 0)), "hum": dht["plate"] + V((0, 0, 4))}
TAGCOL = {"temp": "#ff8a2a", "hum": "#5fb6e8"}
TAGLIFT = {"temp": 12, "hum": 12}


def vis(group, on):
    for o in [group] + list(group.children_recursive):
        o.hide_render = not on


def view(tgt_, dist, elev, az=0.0):
    """camera position at `dist` mm from tgt_, `elev` degrees above the desk, `az` degrees right of straight-on (-Y)"""
    e, z = math.radians(elev), math.radians(az)
    return V(tgt_) + V((dist * math.cos(e) * math.sin(z), -dist * math.cos(e) * math.cos(z), dist * math.sin(e)))


def lerp3(a, b, u):
    u = u * u * u * (u * (u * 6 - 15) + 10)
    return (V(a[0]).lerp(V(b[0]), u), V(a[1]).lerp(V(b[1]), u), a[2] + (b[2] - a[2]) * u)


def push(tg, d0, d1, elev, az, lens, tg1=None):
    """straight push-in on tg (camera keeps its direction, only the distance changes): f(u) -> (pos, target, lens)"""
    def f(u):
        return lerp3((view(tg, d0, elev, az), V(tg), lens), (view(tg1 or tg, d1, elev, az), V(tg1 or tg), lens), u)
    return f


SH = ST.S
SHOT_CAM = {}   # shot id -> f(u in 0..1, T) -> (pos, target, lens)


def cam_breathe(u, T):  # v3: close on the sensor, the breath rolls in from the right (the LED is far away now)
    subj = DC + V((4, 0, 4))
    return push(subj, 85, 70, 20, 34, 30)(u)


def cam_module(u, T):
    return push(DC + V((0, 0, 2)), 120, 90, 32, 18, 30)(u)


def cam_cage(u, T):
    # hard cuts inside the shot: plate + thermistor macro -> the chip -> pulses running down the yellow wire
    if T < ST.T_CHIP - 0.2:
        return push(DC + V((0, 0, 0)), 62, 52, 14, -8, 30)((T - SH["cage"]["start"]) / max(0.1, ST.T_CHIP - SH["cage"]["start"]), )
    if T < ST.T_NUM:
        return (view(DC + V((0, 0, 0)), 56, 30, 40), DC + V((0, 3, 0)), 30)
    mid = (DC + D4) / 2 + V((0, 0, 4))
    return (view(mid, 190, 52, 0), mid, 28)


def cam_card(u, T):  # v3: the comfort light, close
    return push(OC + V((0, -2, 0)), 95, 78, 40, 0, 32)(u)


def cam_face(u, T):
    return push(OC + V((0, -2, 0)), 85, 85, 40, 0, 32)(u)


def cam_phone(u, T):  # v3: the phone page in front, the purple/green light and the sensor behind it
    mid = OC * 0.25 + SCRC * 0.75
    return push(mid, 205, 190, 46, -6, 26)(u)


def cam_dry(u, T):
    return cam_phone(u, T)


def cam_cta(u, T):
    mid = OC * 0.3 + SCRC * 0.7
    return push(mid, 300, 270, 54, 0, 26)(u)


CAMF = {"breathe": cam_breathe, "module": cam_module, "cage": cam_cage, "card": cam_card, "face": cam_face,
        "phone": cam_phone, "dry": cam_dry, "cta": cam_cta}
FSTOP = {"breathe": 14.0, "module": 14.0, "cage": 16.0, "card": 16.0, "face": 16.0}


def apply(T):
    sid = ST.shot_at(T)["id"]
    sh = ST.S[sid]
    d = ST.dev(T)
    cut = smooth((T - sh["start"] - 0.2) / 0.8) if sid == "cage" else 0.0
    wet = smooth((T - ST.T_SOAK) / 2.5) if sid == "cage" else 0.0
    warm = 0.55 + 0.45 * math.sin(T * 2.4) ** 2 if sid == "cage" and T >= sh["start"] + 0.6 else 0.0
    chip = S.fade(T, ST.T_CHIP, sh["end"] + 1) if sid == "cage" else 0.0
    dht["power"](True)
    dht["cut"](cut)
    dht["wet"](wet)
    dht["warm"](warm)
    dht["chip"](chip)
    mood = S.comfort(d["temp"], d["oled"])  # the sketch's showComfort(): the LED color of the last read
    rgb["set"](MOOD_COL.get(mood, (0, 0, 0)), 1.0 if mood in MOOD_COL else 0.0)
    show_phone = sid in ("phone", "dry", "cta")
    vis(PHONE["group"], show_phone)
    PHONE["set_screen"](phone_img(PS.wstate(d["temp"], d["page"], reload=bool(d["reload"]))))
    PHONE["set_tap"](0.5, 0.5, 0.0, -1)
    BREATH["set"](*(d["breath"] or (0.0, 0.0)))
    on = sid == "cage" and T >= ST.T_NUM
    PULSE["set"](max(0.0, T - ST.T_NUM) % 2.4 if on else 0.0, 1.0 if on else 0.0)
    u = (T - sh["start"]) / max(1e-6, sh["end"] - sh["start"])
    p, q, lens = CAMF[sid](u, T)
    cam.location = V(p) * MM
    tgt.location = V(q) * MM
    cam.data.lens = lens
    cam.data.dof.aperture_fstop = FSTOP.get(sid, 18.0)


def proj(v):
    a = world_to_camera_view(sc, cam, V(v) * MM)
    return [round(a.x, 4), round(1 - a.y, 4)] if a.z > 0 else None


def anchors(T):
    d = {"oled": proj(OC), "dht": proj(DC), "plate": proj(dht["plate"]), "bead": proj(dht["bead"]),
         "phone": proj(PTOP), "screen": proj(SCRC)}
    tags = []
    for name, (on, text) in ST.tags(T).items():
        if on > 0.02:
            a, b = proj(TAGAT[name]), proj(TAGAT[name] + V((0, 0, TAGLIFT[name])))
            if a and b:
                tags.append({"text": text, "color": TAGCOL[name], "on": round(on, 3), "scale": 1.0, "a": a, "b": b})
    d["tags"] = tags
    return d


sc.render.image_settings.file_format = "PNG"
REDO = "--redo" in argv


def render_frame(T, path):
    apply(T)
    bpy.context.view_layer.update()
    a = anchors(T)
    if path and (REDO or not os.path.exists(path)):
        sc.render.filepath = path
        bpy.ops.render.render(write_still=True)
    return a


if opt("--at"):
    os.makedirs(os.path.join(OUT, "stills"), exist_ok=True)
    for x in opt("--at").split(","):
        T = float(x)
        p = os.path.join(OUT, "stills", f"at_{T:06.2f}.png")
        if os.path.exists(p):
            os.remove(p)
        render_frame(T, p)
else:
    sid = opt("--shot")
    sh = ST.S[sid]
    d = os.path.join(OUT, "shots", sid)
    os.makedirs(d, exist_ok=True)
    anc = {}
    ONLYF = {int(x) for x in opt("--frames").split(",")} if opt("--frames") else None  # re-render just these (broken files)
    for f in range(1, sh["n"] + 1):
        T = (sh["F0"] + f - 1) / FPS
        p = os.path.join(d, f"f_{f:04d}.png")
        if ONLYF and f not in ONLYF:
            continue
        if ONLYF:
            REDO = True
        anc[str(f)] = render_frame(T, p)
        print("frame", sid, f, "/", sh["n"], flush=True)
    if not ONLYF:
        json.dump({"F0": sh["F0"], "n": sh["n"], "frames": anc}, open(os.path.join(d, "anchors.json"), "w"))
    print("done", sid)
