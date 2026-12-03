"""Arduino Made Simple #1 - every Blender shot, timed to the narration (draft v1, 30 Nov 2026).

    blender -b -P uno/video/ep01/b3d/ep01_3d.py -- [--shots cold_heartbeat,plug_in] [--frames 1,40] [--stills]

Timing: uno/video/ep01/build/schedule.json (EN narration word times) when it exists, otherwise an estimate from
script.json (same rule as the ESP32 shot scripts). A shot = consecutive segments with vis "b3d:<id>".
Output: uno/video/ep01/b3d/build/shots/<id>/f_0001.png ... + overlay.json (2D labels for video/b3d/overlay.py)
+ shots.json (start, frames, sfx events). --stills renders the first/middle/last frame of each shot to build/stills.

Behaviour shown on the boards is the simulated sketch behaviour (uno/lessons/01-setup, all PASS in uno/sim):
  Blink: LED_BUILTIN (pin 13, LED "L") 1 s on / 1 s off.  MyPattern: on 100, off 150, on 100, off 650 ms (1 s).
  HelloSerial: one line per second -> the TX LED blinks briefly each second (data to the computer).
  Upload: TX/RX LEDs flicker while the sketch is sent; ON LED is lit whenever USB is plugged in.
"""
import json
import math
import os
import random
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
from pbl import MM, smooth, lin  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def opt(name, default=None):
    return argv[argv.index(name) + 1] if name in argv else default


ONLY = opt("--shots", "").split(",") if opt("--shots") else None
FRAMES = [int(x) for x in opt("--frames").split(",")] if opt("--frames") else None
STILLS = "--stills" in argv
FPS = 30
OUT = os.path.join(HERE, "build")
V = Vector


# ======================================================================= timing (same rule as video/ep15/b3d)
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
        nxt = segs[order[i + 1]]["start"] if i + 1 < len(order) else segs[sid]["end"] + 20.0  # outro holds 20 s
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


# ======================================================================= scene
k = uk.UnoKit(tone="navy")
k.mat_desk(size=(520.0, 360.0), center=(20.0, 40.0))
orig = k.uno_r3(loc=(0, 0, 0), variant="original", name="orig")
clone = k.uno_r3(loc=(90, 0, 0), variant="clone", name="clone")
plug = k.usb_b_cable(orig, out=0.0, name="usbo", end=(-118.0, 70.0))
k.studio_lights(target=(0.034, 0.027, 0.004))
k.glare(threshold=2.0)
sc = k.scene
cam, tgt = pbl.Kit.camera(k, lens=50, fstop=12.0)
PCBZ = 1.2 + uk.PCB_T  # world z of the PCB top surface (board group sits 1.2 mm up on its feet)


def vis(group, on):
    for o in [group] + list(group.children_recursive):
        o.hide_render = not on


def emit(name, color, strength):
    return k._emit_mat(name, color, strength)


# ---- LEDs: emissive SMD body + a tiny point light that spills the colour onto the PCB
LED_POS = {"ON": (61.0, 31.0), "L": (27.5, 41.5), "TX": (27.5, 39.2), "RX": (27.5, 37.0)}
LED_COL = {"ON": "#3cff7a", "L": "#ffb02e", "TX": "#ffb02e", "RX": "#ffb02e"}
LED_LIGHT = {}
for _b, _x0 in (("orig", 0.0), ("clone", 90.0)):
    for _n, (_x, _y) in LED_POS.items():
        _ld = bpy.data.lights.new(f"ledl_{_b}_{_n}", "POINT")
        _ld.color = lin(LED_COL[_n])
        _ld.shadow_soft_size = 0.0008
        _ob = bpy.data.objects.new(f"ledl_{_b}_{_n}", _ld)
        k.scene.collection.objects.link(_ob)
        _ob.location = V((_x0 + _x, _y, 1.2 + uk.PCB_T + 1.2)) * MM
        LED_LIGHT[(_b, _n)] = _ld


def led(board, name, on, s=7.0):
    m = k.board_leds[board][name]
    m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = (s * 5.0) if on else 0.0
    LED_LIGHT[(board, name)].energy = ((0.0005 if name == "ON" else 0.0012) * s) if on else 0.0


def heartbeat(t):
    ph = t % 1.0
    return ph < 0.10 or 0.25 <= ph < 0.35


def blink(t):
    return (t % 2.0) < 1.0


def tx_burst(t, period=1.0, width=0.06):
    return (t % period) < width


# ---- laptop (stylised, no brand) behind the board, cable runs to it
lap = k.empty("laptop", (-250, 170, 0))
# polish pass 2 Dec (quality bar): lighter brushed aluminium that catches the rim light, real key grid, trackpad,
# hinge, glass bezel around the panel - the old laptop was a dark slab that vanished on the navy mat
alu = k.mat("lap_alu", "#5b6472", 0.28, metal=0.85)
k.box("lap_base", (300, 210, 12), (0, 0, 6), alu, lap, bevel=6)
k.box("lap_well", (262, 104, 0.8), (0, 22, 12.1), k.mat("lap_well", "#1a1e25", 0.55), lap, bevel=2)
_keym = k.mat("lap_key", "#262b33", 0.45)
_bm = bmesh.new()
for _r, (_n, _w) in enumerate(((14, 16.0), (14, 16.0), (13, 17.4), (12, 18.9), (11, 20.6))):
    _x0 = -(_n * _w) / 2 + _w / 2
    for _i in range(_n):
        _t = k.bm_box(_w - 2.4, 15.0, 1.4)
        bmesh.ops.translate(_t, verts=_t.verts, vec=(_x0 + _i * _w, 62 - _r * 19.0, 12.9))
        _me = bpy.data.meshes.new("tmp")
        _t.to_mesh(_me)
        _t.free()
        _bm.from_mesh(_me)
        bpy.data.meshes.remove(_me)
_t = k.bm_box(120, 15.0, 1.4)
bmesh.ops.translate(_t, verts=_t.verts, vec=(0, 62 - 5 * 19.0, 12.9))
_me = bpy.data.meshes.new("tmp")
_t.to_mesh(_me)
_t.free()
_bm.from_mesh(_me)
bpy.data.meshes.remove(_me)
k.mesh("lap_keys", _bm, _keym, (0, 0, 0), lap, bevel=0.6)
k.box("lap_pad", (110, 62, 0.4), (0, -64, 12.2), k.mat("lap_pad", "#4a525e", 0.22, metal=0.7), lap, bevel=3)
k.cyl("lap_hinge", 5.5, 250, (0, 104, 12), k.mat("lap_hinge", "#1b1f25", 0.4), lap, segs=24).rotation_euler = (0, math.radians(90), 0)
scr = k.empty("lap_scr", (0, 105, 12), lap)
scr.rotation_euler = (math.radians(105), 0, 0)
k.box("lap_lid", (300, 200, 6), (0, 100, 0), alu, scr, bevel=6)
k.box("lap_bezel", (292, 192, 0.6), (0, 100, 3.2), k.mat("lap_bezel", "#07090c", 0.12, coat=0.6), scr, bevel=4)
k.box("lap_panel", (280, 172, 0.5), (0, 104, 3.3), emit("lap_screen", "#1a2333", 2.2), scr, bevel=2)
# need_pc: the three systems, big enough to read in a wide shot (no logos: text only)
OS_UI = []
for _i, (_a, _b) in enumerate((("Windows", "10 or newer"), ("macOS", "Catalina or newer"), ("Linux", "64-bit"))):
    _y = 150 - _i * 50
    OS_UI.append(k.box(f"os_card{_i}", (236, 40, 0.4), (0, _y, 3.6), emit(f"os_card{_i}", "#243044", 2.0), scr, bevel=3))
    OS_UI.append(k.text(f"os_name{_i}", _a, 19.0, (-104, _y, 3.9), emit(f"os_name{_i}", "#ffffff", 5.0), scr, align="LEFT", bold=True))
    OS_UI.append(k.text(f"os_req{_i}", _b, 14.0, (104, _y, 3.9), emit(f"os_req{_i}", "#7fe8de", 5.0), scr, align="RIGHT", bold=False))
OS_ALL = k.text("os_all", "all 64-bit", 13.0, (0, 14, 3.9), emit("os_all", "#ffb547", 5.0), scr, bold=True)
OS_UI.append(OS_ALL)
lap.rotation_euler = (0, 0, math.radians(-25))
# laptop screen = a small Serial Monitor (cold_talk): readable lines appear one by one, like the real sketch output
LAP_UI = [k.box("lap_bar", (280, 18, 0.4), (0, 181, 3.6), emit("lap_bar", "#232935", 1.6), scr, bevel=1)]
LAP_UI.append(k.text("lap_title", "Serial Monitor", 9.5, (-128, 181, 3.9), emit("lap_title", "#c8d2e0", 4.0), scr, align="LEFT", bold=True))
SERIAL_TXT = ["Hello! I am your Arduino.", "Seconds awake: 1", "Seconds awake: 2", "Seconds awake: 3",
              "Seconds awake: 4", "Seconds awake: 5", "Seconds awake: 6"]
LINES = []
for i, body in enumerate(SERIAL_TXT):
    b = k.text(f"lap_line{i}", body, 14.0 if i == 0 else 12.5, (-126, 156 - i * 19.5, 3.8),
               emit(f"lap_line{i}", "#ffd08a" if i == 0 else "#9ff3ea", 7.0), scr, align="LEFT", bold=(i == 0))
    LINES.append(b)


def screen_frame():
    """World (mm) centre of the laptop screen and its facing direction."""
    bpy.context.view_layer.update()
    mw = scr.matrix_world
    c = (mw @ V((0, 110, 3.3))) / MM
    n = (mw.to_3x3() @ V((0, 0, 1))).normalized()
    return c, n


# ---- loose USB cable (need_cable): a second plug lying on the mat, rotating toward the camera
loose = k.empty("loose", (40, -70, 7))
k.box("loose_shell", (9.0, 8.0, 7.3), (4.5, 0, 0), k.mat("usbsteel", "#d7dde4", 0.18, metal=1.0), loose, bevel=0.6)
k.box("loose_face", (0.3, 5.0, 3.6), (9.0, 0, 0.1), k.mat("hole", "#05070a", 0.9), loose, bevel=0.2)
k.box("loose_body", (22.0, 15.5, 12.0), (-11.0, 0, 0), k.mat("usbo_mold", "#1b1d22", 0.5), loose, bevel=2.2)

# ---- cable cutaway (need_cable_xray): data cable (4 wires) vs charge-only (2 wires)
XR = {}


def cut_cable(name, at, wires):
    g = k.empty(name, at)
    jm = bpy.data.materials.new(name + "_jacket")
    jm.use_nodes = True
    b = jm.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin("#1b1d22"), 1)
    b.inputs["Roughness"].default_value = 0.45
    if hasattr(jm, "surface_render_method"):
        jm.surface_render_method = "BLENDED"
    jk = k.cyl(name + "_jk", 5.0, 140.0, (0, 0, 0), jm, g, segs=48)
    jk.rotation_euler = (0, math.radians(90), 0)
    offs = [(-1.6, 1.6), (1.6, 1.6), (-1.6, -1.6), (1.6, -1.6)]
    fan = [(-3.2, 3.0), (3.2, 3.0), (-3.2, -3.0), (3.2, -3.0)]   # stripped ends spread apart
    copper = k.mat("copper", "#c87533", 0.25, metal=1.0)
    ws = []
    for (col, nm), (dy, dz), (fy, fz) in zip(wires, offs, fan):
        wm = k.mat("wire_" + nm, col, 0.4, coat=0.2)
        w = k.cyl(f"{name}_{nm}", 1.05, 138.0, (0, dy, dz), wm, g, segs=24)
        w.rotation_euler = (0, math.radians(90), 0)
        # the insulated wire leaves the jacket at x=+70 and bends out to its fanned position
        cu = bpy.data.curves.new(f"{name}_{nm}_tail", "CURVE")
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution = "3D", 1.05, 4
        sp = cu.splines.new("BEZIER"); sp.bezier_points.add(1)
        for bp, co in zip(sp.bezier_points, [(69, dy, dz), (86, fy, fz)]):
            bp.co = co; bp.handle_left_type = bp.handle_right_type = "AUTO"
        cu.materials.append(wm)
        tail = bpy.data.objects.new(f"{name}_{nm}_tail", cu); k._link(tail, g)
        tip = k.cyl(f"{name}_{nm}_cu", 0.55, 5.0, (88.5, fy, fz), copper, g, segs=16)
        tip.rotation_euler = (0, math.radians(90), 0)
        ws.append(w)
    XR[name] = {"group": g, "jacket": b, "wires": ws}
    return g


cut_cable("xr_data", (0, -60, 6), [("#e5484d", "VBUS"), ("#202227", "GND"), ("#2fbf71", "Dplus"), ("#e9edf2", "Dminus")])
cut_cable("xr_charge", (0, -95, 6), [("#e5484d", "VBUS2"), ("#202227", "GND2")])


def xray(name, a):
    XR[name]["jacket"].inputs["Alpha"].default_value = 1.0 - 0.7 * a


# ---- HC-SR04 teaser (next episode)
hc = k.empty("hcsr04", (34, -38, 0))
k.box("hc_pcb", (45, 20, 1.6), (0, 0, 9), k.mat("hc_pcb", "#1d5fa8", 0.42, coat=0.3), hc, bevel=0.3)
for sx in (-13, 13):
    c = k.cyl(f"hc_can{sx}", 8.0, 12.0, (sx, -3, 10), k.mat("hc_can", "#c9cfd6", 0.3, metal=1.0), hc, segs=48, bevel=0.6)
    c.rotation_euler = (math.radians(90), 0, 0)
    m = k.cyl(f"hc_mesh{sx}", 6.6, 0.4, (sx, -9.2, 10), k.mat("hc_mesh", "#3a3f46", 0.8), hc, segs=48)
    m.rotation_euler = (math.radians(90), 0, 0)
for i in range(4):
    k.box(f"hc_pin{i}", (0.64, 0.64, 8), (-3.81 + i * 2.54, 8, 4.5), k.mat("pinmetal", "#c9b27a", 0.25, metal=1.0), hc)
hc.rotation_euler = (math.radians(-90), 0, 0)
hc.location = (34, -40, 10)

# ---- data pulses (upload_xray): glowing beads along USB -> translator chip -> trace -> ATmega328P
PATH = [V((-14, 37.7, PCBZ + 5.6)), V((-2, 37.7, PCBZ + 3)), V((10, 36.6, PCBZ + 0.6)), V((22.5, 36.0, PCBZ + 1.2)),
        V((25.0, 36.0, PCBZ + 0.2)), V((26.5, 34.5, PCBZ + 0.2)), V((26.5, 24.0, PCBZ + 0.2)), V((31.99, 24.0, PCBZ + 0.2)),
        V((31.99, 22.2, PCBZ + 0.2)), V((40.0, 18.0, PCBZ + 5.2)), V((48.5, 17.0, PCBZ + 6.0))]
PLEN = [0.0]
for a_, b_ in zip(PATH, PATH[1:]):
    PLEN.append(PLEN[-1] + (b_ - a_).length)


def path_at(u):
    d = u * PLEN[-1]
    for i in range(len(PATH) - 1):
        if d <= PLEN[i + 1]:
            f = (d - PLEN[i]) / max(1e-6, PLEN[i + 1] - PLEN[i])
            return PATH[i].lerp(PATH[i + 1], f)
    return PATH[-1]


BEADS = []
bm_ = bmesh.new()
bmesh.ops.create_uvsphere(bm_, u_segments=16, v_segments=10, radius=0.9)
for i in range(7):
    me = bpy.data.meshes.new(f"bead{i}")
    bm_.to_mesh(me)
    ob = bpy.data.objects.new(f"bead{i}", me)
    me.materials.append(emit("bead", "#7fe8de", 18.0))
    k._link(ob)
    BEADS.append(ob)
bm_.free()

# ---- translator chip highlight rings (clone_vs_orig)
GLOW = {}
for nm, (x, y, w, h) in {"o16u2": (22.5, 36.0, 7.0, 7.0), "cch340": (90 + 21.0, 35.5, 13.0, 7.5)}.items():
    g = k.empty("glow_" + nm, (x, y, PCBZ + 0.08))
    fr = k.box("glow_frame_" + nm, (w, h, 0.05), (0, 0, 0), emit("glowc", "#ffb02e", 6.0), g)
    wf = fr.modifiers.new("w", "WIREFRAME")
    wf.thickness, wf.use_relative_offset = 0.35, False
    GLOW[nm] = g

# ---- 2D labels (drawn crisp by video/b3d/overlay.py)
TAGS = {}


def tag(name, text, at, color="#ffb547", lift=12.0):
    TAGS[name] = k.tag(text, at, color, lift)
    TAGS[name]["text0"] = text
    return TAGS[name]


tag("original", "ORIGINAL", (34, 27, PCBZ + 9), "#e9edf2", lift=22)
tag("clone", "CLONE", (124, 27, PCBZ + 9), "#ffb547", lift=22)
tag("usbb", "USB-B", (40, -70, 14), "#7fe8de", lift=16)
tag("data4", "DATA CABLE: 4 WIRES", (86, -60, 6), "#2fbf71", lift=16)
tag("charge2", "CHARGE ONLY: 2 WIRES", (86, -95, 6), "#ff6b6b", lift=16)
tag("on", "ON = POWER", (61.0, 31.0, PCBZ + 0.6), "#3cff7a", lift=12)
tag("translator_o", "TRANSLATOR CHIP", (22.5, 36.0, PCBZ + 1.0), "#ffb547", lift=14)
tag("ch340", "CH340", (111.0, 35.5, PCBZ + 1.5), "#ffb547", lift=14)
tag("main", "ATmega328P", (48.5, 17.0, PCBZ + 6.8), "#7fe8de", lift=10)
tag("l_led", "LED  L  (pin 13)", (27.5, 41.5, PCBZ + 0.6), "#ffb02e", lift=10)
tag("txrx", "TX / RX", (27.5, 38.1, PCBZ + 0.6), "#ffb02e", lift=12)
tag("next", "NEXT: PARKING SENSOR", (34, -40, 22), "#ffb547", lift=10)


def reset_tags():
    for tg in TAGS.values():
        tg["set"](0.0)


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


BC = V((34, 27, 4))       # board centre
LED_L = V((27.5, 41.5, PCBZ))
USBM = V((-6.35, 37.7, PCBZ + 5.6))


def base(t, plugged=True, on=True, lapon=False, clone_on=False, hc_on=False, xr=False, beads=False, glow=()):
    reset_tags()
    vis(orig, True)
    vis(clone, clone_on)
    vis(plug, plugged is not False)
    vis(lap, lapon)
    vis(loose, False)
    vis(hc, hc_on)
    for nm in XR:
        vis(XR[nm]["group"], xr)
    for b in BEADS:
        b.hide_render = not beads
    for nm, g in GLOW.items():
        vis(g, nm in glow)
    plug.location.x = -6.35 - (0.0 if plugged is True else float(plugged or 0))
    for nm in ("L", "TX", "RX"):
        led("orig", nm, False)
        led("clone", nm, False)
    led("orig", "ON", on, 9.0)
    led("clone", "ON", clone_on, 9.0)
    for i, ln in enumerate(LINES):
        ln.hide_render = True
    for ob in LAP_UI + OS_UI:
        ob.hide_render = True


# ======================================================================= shots
def shot_spec(sh):
    sid, dur = sh["id"], sh["end"] - sh["start"]
    wt = lambda w, n=0: word_t(sh, w, n)  # noqa: E731
    sfx = []

    if sid == "cold_heartbeat":   # open ON the beating L LED (macro), hold two beats, then pull back to the whole board
        hold = min(2.6, dur * 0.4)
        camf = cam_path([(0, LED_L + V((-16, -34, 26)), LED_L), (hold, LED_L + V((-20, -42, 32)), LED_L),
                         (dur, BC + V((-120, -170, 150)), BC)])

        def st(t):
            base(t)
            led("orig", "L", heartbeat(t), 13.0)
        return camf, st, sfx

    if sid == "cold_talk":        # close on the laptop screen: serial lines appear; on "just the board..." pull back wide
        c, n = screen_frame()
        mid = (c + BC) * 0.5
        side = V((n.y, -n.x, 0)).normalized()
        close0 = c + n * 470 + side * 30 + V((0, 0, 20))
        close1 = c + n * 400 + side * 10 + V((0, 0, 14))
        tj = min(max(1.5, wt("just") - 0.5), dur - 2.0)
        aim = mid * 0.6 + BC * 0.4 + V((0, 0, 45))      # board + cable + laptop all in frame
        wide = aim + V((230, -600, 360))
        camf = cam_path([(0, close0, c), (tj, close1, c), (min(dur, tj + 1.8), wide, aim),
                         (dur, wide + V((-40, 25, -15)), aim)])

        def st(t):
            base(t, lapon=True)
            for ob in LAP_UI:
                ob.hide_render = False
            led("orig", "TX", tx_burst(t, 0.8), 9.0)
            for i, ln in enumerate(LINES):
                ln.hide_render = t < 0.25 + i * 0.8
        return camf, st, sfx

    if sid == "cold_title":       # crane up to a clean top view; the title is composited in 2D
        camf = cam_path([(0, BC + V((-90, -150, 120)), BC), (dur, BC + V((0, -6, 260)), BC)])

        def st(t):
            base(t)
            led("orig", "L", heartbeat(t), 9.0)
        return camf, st, sfx

    if sid == "need_uno":         # close on the original, glide to the clone, pull back to both on "Both work"
        mid = V((79, 27, 4))
        oc, cc = BC, mid * 2 - BC
        to, tc = wt("original"), wt("clone")
        tb = min(max(tc + 1.2, wt("Both") - 0.3), dur - 0.8)
        camf = cam_path([(0, oc + V((-50, -150, 120)), oc), (to + 0.6, oc + V((-30, -125, 100)), oc),
                         (tc + 0.5, cc + V((-30, -125, 100)), cc), (tb, cc + V((-20, -135, 105)), cc),
                         (min(dur, tb + 1.4), mid + V((-10, -230, 185)), mid), (dur, mid + V((10, -220, 175)), mid)])

        def st(t):
            base(t, plugged=False, on=False, clone_on=True)
            led("clone", "ON", False)
            TAGS["original"]["set"](fade(t, to - 0.1, dur + 1), pop(t, to - 0.1))
            TAGS["clone"]["set"](fade(t, tc - 0.1, dur + 1), pop(t, tc - 0.1))
        return camf, st, sfx

    if sid == "need_cable":       # a loose plug turns toward the camera
        p0 = V((40, -70, 7))
        camf = cam_path([(0, p0 + V((-30, -80, 45)), p0), (dur, p0 + V((10, -60, 30)), p0)])
        tu = wt("square")

        def st(t):
            base(t, plugged=False, on=False)
            vis(loose, True)
            loose.rotation_euler = (0, 0, math.radians(-160 + 140 * smooth(t / dur)))
            TAGS["usbb"]["set"](fade(t, tu - 0.1, dur + 1), pop(t, tu - 0.1))
        return camf, st, sfx

    if sid == "need_cable_xray":  # jackets turn transparent: 4 wires vs 2 wires
        c = V((76, -78, 6))
        tx = wt("Inside") if any(_norm(w["w"]).startswith("inside") for s in sh["segs"] for w in SEGS[s]["words"]) else dur * 0.4
        # wide side view -> push in as the jackets turn clear -> slow dolly along the wires (never a still frame)
        camf = cam_path([(0, c + V((95, -150, 95)), c + V((-10, 0, 0))), (tx, c + V((55, -105, 62)), c + V((-4, 0, 0))),
                         (dur, c + V((-45, -82, 46)), c + V((12, 0, 0)))])

        def st(t):
            base(t, plugged=False, on=False, xr=True)
            vis(orig, False)
            a = smooth((t - tx + 0.3) / 1.0)
            xray("xr_data", a)
            xray("xr_charge", a)
            TAGS["data4"]["set"](fade(t, tx + 0.6, dur + 1), pop(t, tx + 0.6))
            TAGS["charge2"]["set"](fade(t, tx + 1.4, dur + 1), pop(t, tx + 1.4))
        return camf, st, sfx

    if sid == "need_pc":          # the computer: straight push-in on the laptop, the three systems appear as named
        c, n = screen_frame()
        aim = c * 0.8 + BC * 0.2
        # 4 Dec: the old start (n * 900) sat outside the lit area -> ~5 s of black at the start of the shot
        camf = cam_path([(0, aim + n * 700 + V((0, 0, 95)), aim), (dur, aim + n * 540 + V((0, 0, 66)), aim)])
        tw, tm, tl, ta = wt("windows"), wt("mac"), wt("linux"), wt("sixty")

        def st(t):
            base(t, plugged=False, on=False, lapon=True)
            for ob in LAP_UI + LINES:
                ob.hide_render = True
            for i, ob in enumerate(OS_UI[:-1]):
                ob.hide_render = t < (tw, tm, tl)[i // 3] - 0.15
            OS_ALL.hide_render = t < ta - 0.15
        return camf, st, sfx

    if sid == "plug_in":          # the plug slides in (click), the ON light turns green
        tin = min(1.6, dur * 0.3)
        camf = cam_path([(0, USBM + V((-70, -90, 55)), USBM + V((10, 0, 0))), (tin + 0.4, USBM + V((-55, -75, 45)), USBM + V((14, 0, 0))),
                         (dur, V((61, 31, PCBZ)) + V((-40, -60, 55)), V((61, 31, PCBZ)))])
        ton = wt("green")
        sfx.append((tin, "click"))

        def st(t):
            out = 30.0 * (1 - smooth(t / tin)) if t < tin else 0.0
            base(t, plugged=out, on=t >= tin + 0.15)
            TAGS["on"]["set"](fade(t, ton - 0.1, dur + 1), pop(t, ton - 0.1))
        return camf, st, sfx

    if sid == "clone_vs_orig":    # top-down split: the two translator chips glow
        mid = V((79, 30, 4))
        camf = cam_path([(0, mid + V((0, -40, 280)), mid), (dur, mid + V((0, -20, 240)), mid)])
        tt, tch = wt("translator"), wt("forty")

        def st(t):
            base(t, clone_on=True, glow=("o16u2",) if t < tch else ("o16u2", "cch340"))
            TAGS["translator_o"]["set"](fade(t, tt - 0.1, dur + 1), pop(t, tt - 0.1))
            TAGS["ch340"]["set"](fade(t, tch - 0.1, dur + 1), pop(t, tch - 0.1))
        return camf, st, sfx

    if sid == "upload_xray":      # beads travel cable -> translator -> main chip; TX/RX flicker
        mid = V((24, 30, 4))
        tm, ttx = wt("main"), wt("TX")
        chip = V((61, 31, 4))
        # follow the data: USB socket -> translator chip -> main chip
        camf = cam_path([(0, USBM + V((-45, -95, 95)), USBM + V((18, -6, -4))), (tm, mid + V((-15, -100, 110)), mid),
                         (dur, chip + V((15, -85, 100)), chip)])
        rnd = random.Random(3)
        flick = [rnd.random() < 0.5 for _ in range(int(dur * 25) + 2)]

        def st(t):
            base(t, beads=True)
            for i, b in enumerate(BEADS):
                u = ((t * 0.55) + i / len(BEADS)) % 1.0
                b.location = path_at(u) * MM
            fi = int(t * 25)
            led("orig", "TX", flick[fi], 9.0)
            led("orig", "RX", flick[fi + 1], 9.0)
            TAGS["translator_o"]["set"](fade(t, 0.6, tm - 0.4), 1.0)
            TAGS["main"]["set"](fade(t, tm - 0.1, dur + 1), pop(t, tm - 0.1))
            TAGS["txrx"]["set"](fade(t, ttx - 0.1, dur + 1), pop(t, ttx - 0.1))
        return camf, st, sfx

    if sid == "blink_result":     # Blink: 1 s on / 1 s off, macro on the L LED
        camf = cam_path([(0, LED_L + V((-30, -55, 45)), LED_L), (dur, LED_L + V((-18, -42, 34)), LED_L)])

        def st(t):
            base(t)
            led("orig", "L", blink(t), 9.0)
            TAGS["l_led"]["set"](fade(t, 0.4, dur + 1), 1.0)
        return camf, st, sfx

    if sid == "heartbeat":        # MyPattern heartbeat, a different angle
        camf = cam_path([(0, LED_L + V((25, -50, 40)), LED_L), (dur, LED_L + V((10, -38, 30)), LED_L)])

        def st(t):
            base(t)
            led("orig", "L", heartbeat(t), 9.0)
        return camf, st, sfx

    if sid == "next_teaser":      # HC-SR04 appears in front of the board
        c = V((34, -10, 8))
        camf = orbit(c, 160, 90, -120, -75, dur)

        def st(t):
            base(t, hc_on=True)
            hc.location = (34, -40, 10 + 30 * (1 - smooth(t / 0.8)))
            TAGS["next"]["set"](fade(t, 0.8, dur + 1), pop(t, 0.8))
        return camf, st, sfx

    if sid == "outro":            # wide hero, slow orbit (end-screen slots are composited later)
        camf = orbit(BC, 300, 210, -110, -70, dur)

        def st(t):
            base(t)
            led("orig", "L", heartbeat(t), 9.0)
        return camf, st, sfx

    raise KeyError("no spec for shot " + sid)


# ======================================================================= render
os.makedirs(OUT, exist_ok=True)
sc.render.image_settings.file_format = "PNG"
FSTOP = {"cold_heartbeat": 10.0, "need_cable": 9.0, "blink_result": 9.0, "heartbeat": 9.0, "need_pc": 16.0, "outro": 14.0}
index, OVL = [], {}
for sh in SHOTS:
    if ONLY and sh["id"] not in ONLY:
        continue
    camf, st, sfx = shot_spec(sh)
    cam.data.dof.aperture_fstop = FSTOP.get(sh["id"], 12.0)
    n = max(1, round((sh["end"] - sh["start"]) * FPS))
    index.append({"id": sh["id"], "segs": sh["segs"], "start": sh["start"], "frames": n,
                  "sfx": [{"t": round(sh["start"] + t, 3), "kind": kd} for t, kd in sorted(sfx)], "beeps": []})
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
ip = os.path.join(OUT, "shots.json")
prev = []
if os.path.exists(ip) and (ONLY or STILLS or FRAMES):
    prev = [x for x in json.load(open(ip)) if x["id"] not in {i["id"] for i in index}]
json.dump(sorted(prev + index, key=lambda x: x["start"]), open(ip, "w"), indent=1)
print("SHOTS_DONE", len(index))
