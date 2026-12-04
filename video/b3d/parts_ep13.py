"""Episode 13 props for the Pin by Pin Lab Blender kit (additive; pbl.py stays untouched).

    import pbl, parts_ep13 as p13
    d = p13.dht11(k, board, (25, 26, 27), "h")   # 3-pin DHT11 module standing in the breadboard, cage toward -Y
    d["cut"](u)        # 0 = closed cage, 1 = front half of the cage gone (humidity plate + thermistor visible)
    d["wet"](u)        # humidity plate darkens + droplets appear (0..1)
    d["warm"](u)       # thermistor bead glows orange (0..1)
    d["chip"](u)       # the tiny chip on the back lights up (0..1)
    br = p13.breath(k, start, end)   # br["set"](u, a): puff travels start -> end (u 0..1), opacity a
    pl = p13.pulses(k, wire, n=10)   # pl["set"](t, on): short/long dashes running along a kit wire (DHT -> ESP32)
    hz = p13.heat_shimmer(k, at)     # hz["set"](u): wavy warm column rising from the ESP32 chip

DHT11 3-pin module (common kit part): dark-blue PCB ~13 x 24 mm standing upright on a straight 3-pin header,
light-blue sensor cage 12 x 15.5 x 5.5 mm with a grid of square holes on the front, SMD pull-up resistor + power LED
under it, silkscreen "+ out -" next to the pins. All sizes in mm under the kit root.
"""
import math
import random

import bmesh
import bpy
from mathutils import Vector
from mathutils.geometry import interpolate_bezier

from pbl import TOP, lin
from parts_ep12 import _emit_val_mat


def dht11(k, board, rows, col="h", name="dht"):
    hs = [board.hole(r, col) for r in rows]
    cx = sum(h.x for h in hs) / len(hs)
    cy = hs[0].y
    g = k.empty(name)
    gold = k.mats.get("gold") or k.mat("gold", "#e9bd55", 0.25, metal=1.0)
    header = k.mats.get("header") or k.mat("header", "#14171c", 0.5)
    pcb = k.mat("dhtpcb", "#1d3f7a", 0.42, coat=0.3)
    silk = k.mats.get("silk") or k.mat("silk", "#eef2f6", 0.6)
    # header pins straight down into the holes + black plastic spacer
    for h in hs:
        k.box(name + "_pin", (0.64, 0.64, 9.0), (h.x, h.y, TOP + 1.5), gold, g)
    k.box(name + "_spacer", (3 * 2.54, 2.5, 2.5), (cx, cy, TOP + 1.25), header, g, bevel=0.2)
    # PCB standing upright (plane XZ), front face toward -Y
    pw, ph, pt = 13.0, 24.0, 1.6
    z0 = TOP + 2.5
    py = cy - 1.25 - pt / 2
    k.box(name + "_pcb", (pw, pt, ph), (cx, py, z0 + ph / 2), pcb, g, bevel=0.35)
    front = py - pt / 2
    # silkscreen + / out / - above each pin
    for h, lab in zip(hs, ("+", "out", "-")):
        t = k.text(name + "_silk_" + lab, lab, 1.25 if lab == "out" else 1.8, (h.x, front - 0.02, z0 + 1.6), silk, g)
        t.rotation_euler = (math.pi / 2, 0, 0)
    t = k.text(name + "_silk_name", "DHT11", 1.4, (cx, front - 0.02, z0 + ph - 1.4), silk, g)
    t.rotation_euler = (math.pi / 2, 0, 0)
    # SMD pull-up resistor + power LED
    k.box(name + "_res", (2.0, 0.6, 1.25), (cx - 2.6, front - 0.3, z0 + 4.2), k.mat("smdres", "#16181c", 0.45), g, bevel=0.1)
    for dx in (-1.0, 1.0):
        k.box(name + "_res_end", (0.35, 0.62, 1.27), (cx - 2.6 + dx, front - 0.3, z0 + 4.2), k.mat("tin", "#c8ced6", 0.3, metal=1.0), g)
    led_m = bpy.data.materials.new(name + "_ledmat")
    led_m.use_nodes = True
    lb = led_m.node_tree.nodes["Principled BSDF"]
    lb.inputs["Base Color"].default_value = (*lin("#5a1a1a"), 1)
    lb.inputs["Emission Color"].default_value = (*lin("#ff3030"), 1)
    lb.inputs["Emission Strength"].default_value = 0.0
    k.box(name + "_led", (1.6, 0.7, 0.8), (cx + 2.8, front - 0.35, z0 + 4.2), led_m, g, bevel=0.1)
    # sensor cage: back half (stays) + front half (hidden by cut); grid of square holes = dark inset squares
    cw, chh, cd = 12.0, 15.5, 5.5
    cz = z0 + 6.5 + chh / 2
    cage = k.mat("dhtcage", "#5fb6e8", 0.5, coat=0.1)
    inner = k.mat("dhtinner", "#e9eef3", 0.7)
    back = k.box(name + "_cage_back", (cw, cd / 2, chh), (cx, front - cd / 4, cz), cage, g, bevel=0.4)
    fg = k.empty(name + "_front", (0, 0, 0), g)
    k.box(name + "_cage_front", (cw, cd / 2, chh), (cx, front - cd * 0.75, cz), cage, fg, bevel=0.4)
    hole_m = k.mat("dhthole", "#0d1b2a", 0.8)
    bm = bmesh.new()
    nx, nz = 4, 5
    for i in range(nx):
        for j in range(nz):
            t = k.bm_box(1.55, 0.2, 1.55)
            bmesh.ops.translate(t, verts=t.verts, vec=(cx - cw / 2 + 1.7 + i * (cw - 3.4) / (nx - 1),
                                                       front - cd - 0.02, cz - chh / 2 + 2.0 + j * (chh - 4.0) / (nz - 1)))
            me = bpy.data.meshes.new("tmp")
            t.to_mesh(me)
            t.free()
            bm.from_mesh(me)
            bpy.data.meshes.remove(me)
    k.mesh(name + "_holes", bm, hole_m, (0, 0, 0), fg)
    # inside (visible when the front half is gone): humidity plate with comb electrodes, thermistor bead, chip
    ig = k.empty(name + "_inside", (0, 0, 0), g)
    plate_m = k.mat("dhtplate", "#3a6b8f", 0.35, coat=0.4)
    plate = k.box(name + "_plate", (7.0, 0.5, 9.0), (cx - 1.4, front - cd / 2 - 0.3, cz + 1.5), plate_m, ig, bevel=0.15)
    comb = k.mat("dhtcomb", "#e9bd55", 0.3, metal=1.0)
    for i in range(6):  # interleaved comb fingers
        x = cx - 1.4 - 2.8 + i * 1.12
        k.box(name + "_finger", (0.35, 0.1, 7.2), (x, front - cd / 2 - 0.58, cz + 1.5 + (0.6 if i % 2 else -0.6)), comb, ig)
    k.box(name + "_bus_top", (6.4, 0.1, 0.35), (cx - 1.4, front - cd / 2 - 0.58, cz + 5.6), comb, ig)
    k.box(name + "_bus_bot", (6.4, 0.1, 0.35), (cx - 1.4, front - cd / 2 - 0.58, cz - 2.6), comb, ig)
    therm_m = bpy.data.materials.new(name + "_therm")
    therm_m.use_nodes = True
    tb = therm_m.node_tree.nodes["Principled BSDF"]
    tb.inputs["Base Color"].default_value = (*lin("#2a1c14"), 1)
    tb.inputs["Roughness"].default_value = 0.35
    tb.inputs["Emission Color"].default_value = (*lin("#ff8a2a"), 1)
    tb.inputs["Emission Strength"].default_value = 0.0
    bead = k.mesh(name + "_bead", _uv_sphere(1.15), therm_m, (cx + 3.4, front - cd / 2 - 0.9, cz - 3.0), ig, smooth_shade=True)
    for dx in (-0.4, 0.4):
        k.box(name + "_bead_leg", (0.18, 0.18, 3.2), (cx + 3.4 + dx, front - cd / 2 - 0.9, cz - 4.7), comb, ig)
    k.box(name + "_floor", (cw - 1.0, cd - 1.0, 0.3), (cx, front - cd / 2, cz - chh / 2 + 0.5), inner, ig)
    chip_m = bpy.data.materials.new(name + "_chip")
    chip_m.use_nodes = True
    cb = chip_m.node_tree.nodes["Principled BSDF"]
    cb.inputs["Base Color"].default_value = (*lin("#111317"), 1)
    cb.inputs["Roughness"].default_value = 0.45
    cb.inputs["Emission Color"].default_value = (*lin("#7fe8de"), 1)
    cb.inputs["Emission Strength"].default_value = 0.0
    k.box(name + "_chip", (3.2, 0.5, 3.2), (cx + 3.0, front - cd / 2 + 0.6, cz + 3.0), chip_m, ig, bevel=0.1)
    # droplets on the plate (hidden until wet)
    drops = []
    rnd = random.Random(13)
    dm = k.mat("droplet", "#cfefff", 0.02, coat=1.0, alpha=0.55)
    for i in range(14):
        p = (cx - 1.4 + rnd.uniform(-3.0, 3.0), front - cd / 2 - 0.75, cz + 1.5 + rnd.uniform(-4.0, 4.0))
        d = k.mesh(name + "_drop", _uv_sphere(rnd.uniform(0.22, 0.42), 10, 6), dm, p, ig, smooth_shade=True)
        d.scale = (1, 0.55, 1)
        d.hide_render = True
        drops.append(d)
    vis_inside = [o for o in ig.children_recursive] + [ig]
    for o in vis_inside:
        o.hide_render = True
    front_objs = [fg] + list(fg.children_recursive)

    def cut(u):
        open_ = u > 0.5
        for o in front_objs:
            o.hide_render = open_
        for o in vis_inside:
            if o not in drops:
                o.hide_render = not open_
        fg.location.y = -12.0 * min(1.0, u * 2) if u <= 0.5 else 0.0

    def wet(u):
        c0, c1 = lin("#3a6b8f"), lin("#1c3a57")
        b = plate_m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = (*[a + (z - a) * u for a, z in zip(c0, c1)], 1)
        n = int(round(u * len(drops)))
        for i, d in enumerate(drops):
            d.hide_render = (i >= n) or front_objs[0].hide_render is False

    def warm(u):
        tb.inputs["Emission Strength"].default_value = 18.0 * u

    def chip(u):
        cb.inputs["Emission Strength"].default_value = 6.0 * u

    def power(on):
        lb.inputs["Emission Strength"].default_value = 25.0 if on else 0.0

    cut(0.0)
    return {"group": g, "front": Vector((cx, front - cd, cz)), "top": Vector((cx, cy, z0 + ph)),
            "center": Vector((cx, front - cd / 2, cz)), "plate": Vector((cx - 1.4, front - cd / 2 - 0.6, cz + 1.5)),
            "bead": Vector((cx + 3.4, front - cd / 2 - 0.9, cz - 3.0)), "res": Vector((cx - 2.6, front - 0.6, z0 + 4.2)),
            "pins": hs, "cut": cut, "wet": wet, "warm": warm, "chip": chip, "power": power}


def _uv_sphere(r, u=16, v=10):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=u, v_segments=v, radius=r)
    return bm


def _soft_puff_mat(name, color, strength):
    """emission fading out towards the silhouette (a soft cloud, not a solid ball); Value node = overall opacity"""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    for nd in list(nt.nodes):
        nt.nodes.remove(nd)
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*_lin_hex(color), 1)
    em.inputs["Strength"].default_value = strength
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mix = nt.nodes.new("ShaderNodeMixShader")
    val = nt.nodes.new("ShaderNodeValue")
    val.outputs[0].default_value = 0.0
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.5
    inv = nt.nodes.new("ShaderNodeMath")
    inv.operation = "SUBTRACT"
    inv.inputs[0].default_value = 1.0
    pw = nt.nodes.new("ShaderNodeMath")
    pw.operation = "POWER"
    pw.inputs[1].default_value = 2.5
    mul = nt.nodes.new("ShaderNodeMath")
    mul.operation = "MULTIPLY"
    nt.links.new(lw.outputs["Facing"], inv.inputs[1])
    nt.links.new(inv.outputs[0], pw.inputs[0])
    nt.links.new(pw.outputs[0], mul.inputs[0])
    nt.links.new(val.outputs[0], mul.inputs[1])
    nt.links.new(mul.outputs[0], mix.inputs["Fac"])
    nt.links.new(tr.outputs[0], mix.inputs[1])
    nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs["Surface"])
    if hasattr(m, "surface_render_method"):
        m.surface_render_method = "BLENDED"
    return m, val


def _lin_hex(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c]


def breath(k, start, end, n=7, name="breath"):
    """a soft puff of warm, wet air: several glowing translucent blobs that travel start -> end and spread"""
    start, end = Vector(start), Vector(end)
    rnd = random.Random(7)
    puffs = []
    for i in range(n):
        m, val = _soft_puff_mat(f"{name}_m{i}", "#c4e8ff", 3.0)  # 4 Dec: soft-edged, bluer, brighter (vanished on the teal desk)
        ob = k.mesh(f"{name}_{i}", _uv_sphere(1.0, 20, 12), m, (0, 0, 0), None, smooth_shade=True)
        off = Vector((rnd.uniform(-1, 1), rnd.uniform(-0.6, 0.6), rnd.uniform(-1, 1)))
        puffs.append((ob, val, off, rnd.uniform(0.0, 0.25)))

    def set(u, a=1.0):
        for ob, val, off, lag in puffs:
            w = max(0.0, min(1.0, (u - lag) / (1.0 - lag)))
            p = start.lerp(end, w) + off * (2.0 + 6.0 * w)
            ob.location = p
            s = 3.0 + 5.0 * w
            ob.scale = (s, s, s * 0.8)
            val.outputs[0].default_value = a * 0.8 * math.sin(math.pi * min(1.0, w * 1.15)) if 0 < w < 1 else 0.0
            ob.hide_render = val.outputs[0].default_value <= 0.002
    set(0.0, 0.0)
    return {"set": set}


def _wire_points(wire, n=80):
    cu = wire["curve"].data
    sp = cu.splines[0]
    pts = []
    bps = sp.bezier_points
    per = max(4, n // max(1, len(bps) - 1))
    for a, b in zip(bps, bps[1:]):
        seg = interpolate_bezier(a.co, a.handle_right, b.handle_left, b.co, per)
        pts += seg[:-1] if pts else seg
    pts = [wire["curve"].matrix_local @ p for p in pts]
    acc = [0.0]
    for p, q in zip(pts, pts[1:]):
        acc.append(acc[-1] + (q - p).length)
    return pts, acc


def pulses(k, wire, n=10, color="#7fe8de", name="pulse", speed=60.0, reverse=True):
    """short and long glowing dashes travelling along a kit wire (the DHT11's one-wire answer).
    reverse=True: dashes run from the wire's end b to its start a (the sensor is at b)."""
    pts, acc = _wire_points(wire)
    if reverse:
        pts = pts[::-1]
        L = acc[-1]
        acc = [L - x for x in acc[::-1]]
    L = acc[-1]
    rnd = random.Random(4)
    pattern = [rnd.choice((1.2, 3.0)) for _ in range(n)]  # short = 0, long = 1 bits
    dashes = []
    for i, ln in enumerate(pattern):
        m, val = _emit_val_mat(f"{name}_m{i}", color, 12.0)
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=0.85, radius2=0.85, depth=ln)
        ob = k.mesh(f"{name}_{i}", bm, m, (0, 0, 0), wire["group"], smooth_shade=True)
        dashes.append((ob, val, ln))

    def at(s):
        s = max(0.0, min(L, s))
        for j in range(1, len(acc)):
            if acc[j] >= s:
                u = (s - acc[j - 1]) / max(1e-6, acc[j] - acc[j - 1])
                p = pts[j - 1].lerp(pts[j], u)
                d = (pts[j] - pts[j - 1]).normalized()
                return p, d
        return pts[-1], (pts[-1] - pts[-2]).normalized()

    def set(t, on=1.0):
        gap = 4.2
        for i, (ob, val, ln) in enumerate(dashes):
            s = t * speed - i * gap
            vis = 0 <= s <= L and on > 0
            ob.hide_render = not vis
            if vis:
                p, d = at(s)
                ob.location = p
                ob.rotation_mode = "QUATERNION"
                ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d)
                val.outputs[0].default_value = on
            else:
                val.outputs[0].default_value = 0.0
    set(0.0, 0.0)
    return {"set": set, "length": L, "time": lambda: (L + len(dashes) * 4.2) / speed}


def heat_shimmer(k, at, name="heat", n=5):
    """warm translucent wisps rising from a point (the ESP32 warming the air)"""
    at = Vector(at)
    wisps = []
    for i in range(n):
        m, val = _emit_val_mat(f"{name}_m{i}", "#ff9a4a", 0.8)
        ob = k.mesh(f"{name}_{i}", _uv_sphere(1.0, 16, 10), m, (0, 0, 0), None, smooth_shade=True)
        wisps.append((ob, val, i / n))

    def set(u, a=1.0, t=0.0):
        for ob, val, ph in wisps:
            w = (t * 0.45 + ph) % 1.0
            ob.location = at + Vector((math.sin(w * 6.0 + ph * 9) * 2.5, 0, 4 + w * 26))
            s = 2.0 + 3.5 * w
            ob.scale = (s * 0.7, s * 0.5, s * 2.0)
            val.outputs[0].default_value = a * u * 0.16 * math.sin(math.pi * w)
            ob.hide_render = val.outputs[0].default_value <= 0.002
    set(0.0, 0.0)
    return {"set": set}
