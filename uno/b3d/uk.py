"""Uno Kit: Arduino Made Simple 3D set (Blender 5.x). Builds on video/b3d/pbl.py (scene, materials, AgX).

Coordinates: millimetres under the kit root (scaled 0.001). The UNO R3 board origin is its lower-left corner,
x along the 68.6 mm length (USB/power jack on the left, x<0 overhang), y along the 53.4 mm width (digital header
at the top edge, power/analog at the bottom). Board outline, header and hole positions follow the published
UNO R3 dimensions (68.6 x 53.4 mm, holes at (14.0,2.5) (15.3,50.7) (66.1,7.6) (66.1,35.5), the 160 mil gap
between D7 and D8). No Arduino logo or wordmark: only pin labels.

    import uk; k = uk.UnoKit(tone="navy"); k.mat_desk(); uno = k.uno_r3(); k.studio_lights(); k.camera(...)
"""
import math
import os
import sys

import bmesh
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "video", "b3d"))
import pbl  # noqa: E402
from pbl import lin  # noqa: E402

UNO_L, UNO_W, PCB_T = 68.6, 53.34, 1.6
HOLES = [(14.0, 2.54), (15.24, 50.8), (66.04, 7.62), (66.04, 35.56)]
TOP_Y, BOT_Y = 50.8, 2.54
# digital header: 10 pins SCL..D8 then (160 mil gap) 8 pins D7..D0
TOP10 = ["SCL", "SDA", "AREF", "GND", "13", "12", "~11", "~10", "~9", "8"]
TOP8 = ["7", "~6", "~5", "4", "~3", "2", "TX→1", "RX←0"]
POW8 = ["", "IOREF", "RESET", "3.3V", "5V", "GND", "GND", "Vin"]
ANA6 = ["A0", "A1", "A2", "A3", "A4", "A5"]
X_TOP10, X_TOP8, X_POW8, X_ANA6 = 18.796, 45.72, 27.94, 50.8

TONES = {  # mat base, grid line, major line
    "classic": ("#2a5fbf", "#9fb9ea", "#c9d8f5"),
    "navy": ("#1e2a40", "#5d7396", "#8ea3c4"),
}


class UnoKit(pbl.Kit):
    def __init__(self, tone="navy", **kw):
        super().__init__(**kw)
        self.tone = tone
        self.scene.view_settings.exposure = 0.0

    # ------------------------------------------------------------------ helpers
    def box_at(self, name, size, center, material, parent=None, bevel=0.0):
        return self.box(name, size, center, material, parent, bevel)

    def silk(self, name, body, size, loc, parent, rot_z=0.0, align="CENTER", bold=True):
        ob = self.text(name, body, size, loc, self.mat("silk", "#f4f6f8", 0.6), parent, rot_z, align, bold)
        ob.data.extrude = 0.02
        return ob

    # ------------------------------------------------------------------ desk: blue grid mat
    def mat_desk(self, size=(330.0, 230.0), center=(30.0, 25.0)):
        base, line, major = TONES[self.tone]
        m = bpy.data.materials.new("gridmat")
        m.use_nodes = True
        nt = m.node_tree
        b = nt.nodes["Principled BSDF"]
        b.inputs["Roughness"].default_value = 0.78
        if "Specular IOR Level" in b.inputs:
            b.inputs["Specular IOR Level"].default_value = 0.25
        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])

        def grid(period, width):
            """1 where a grid line of `width` (object units = mm) repeats every `period`."""
            out = None
            for ax in ("X", "Y"):
                d = nt.nodes.new("ShaderNodeMath"); d.operation = "DIVIDE"; d.inputs[1].default_value = period
                nt.links.new(sep.outputs[ax], d.inputs[0])
                fr = nt.nodes.new("ShaderNodeMath"); fr.operation = "FRACT"
                nt.links.new(d.outputs[0], fr.inputs[0])
                sub = nt.nodes.new("ShaderNodeMath"); sub.operation = "SUBTRACT"; sub.inputs[1].default_value = 0.5
                nt.links.new(fr.outputs[0], sub.inputs[0])
                ab = nt.nodes.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"
                nt.links.new(sub.outputs[0], ab.inputs[0])
                gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5 - width / period / 2
                nt.links.new(ab.outputs[0], gt.inputs[0])
                if out is None:
                    out = gt
                else:
                    mx = nt.nodes.new("ShaderNodeMath"); mx.operation = "MAXIMUM"
                    nt.links.new(out.outputs[0], mx.inputs[0]); nt.links.new(gt.outputs[0], mx.inputs[1])
                    out = mx
            return out

        minor, majorg = grid(10.0, 0.25), grid(50.0, 0.5)
        mix1 = nt.nodes.new("ShaderNodeMix"); mix1.data_type = "RGBA"
        mix1.inputs[6].default_value = (*lin(base), 1); mix1.inputs[7].default_value = (*lin(line), 1)
        f1 = nt.nodes.new("ShaderNodeMath"); f1.operation = "MULTIPLY"; f1.inputs[1].default_value = 0.6
        nt.links.new(minor.outputs[0], f1.inputs[0]); nt.links.new(f1.outputs[0], mix1.inputs[0])
        mix2 = nt.nodes.new("ShaderNodeMix"); mix2.data_type = "RGBA"
        nt.links.new(mix1.outputs[2], mix2.inputs[6]); mix2.inputs[7].default_value = (*lin(major), 1)
        f2 = nt.nodes.new("ShaderNodeMath"); f2.operation = "MULTIPLY"; f2.inputs[1].default_value = 0.75
        nt.links.new(majorg.outputs[0], f2.inputs[0]); nt.links.new(f2.outputs[0], mix2.inputs[0])
        nt.links.new(mix2.outputs[2], b.inputs["Base Color"])
        # silicone micro texture
        noise = nt.nodes.new("ShaderNodeTexNoise"); noise.inputs["Scale"].default_value = 0.9
        bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.04
        nt.links.new(noise.outputs["Fac"], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
        sx, sy = size
        ob = self.box("gridmat", (sx, sy, 2.0), (center[0], center[1], -1.0), m, bevel=3.0)
        # ruler ticks along the near edge (every 10 mm, numbered every 50 mm)
        tick = self.mat("tick", line, 0.7)
        x0 = center[0] - sx / 2 + 10
        for i in range(int((sx - 20) // 10) + 1):
            x = x0 + i * 10
            long = (i % 5 == 0)
            self.box(f"tick{i}", (0.5, 6.0 if long else 3.0, 0.05), (x, center[1] - sy / 2 + 6 + (1.5 if long else 0), 0.03), tick)
            if long:
                t = self.text(f"tickn{i}", str(i * 10 // 10), 3.2, (x, center[1] - sy / 2 + 13, 0.03), tick, bold=False)
                t.data.extrude = 0.01
        # the dark studio floor around the mat
        floor = self.mat("floor", "#0b0f17", 0.85)
        self.box("floor", (2000, 2000, 1), (center[0], center[1], -2.6), floor)
        return ob

    # ------------------------------------------------------------------ PCB artwork (traces, vias, pads)
    def pcb_material(self, ppm=24, seed=11):
        """Solder-mask material with copper traces under the mask, tinned vias and pads (procedural image)."""
        import random
        import numpy as np
        W, H = int(UNO_L * ppm), int(UNO_W * ppm)
        val = np.zeros((H, W), np.uint8)   # 0 mask, 1 trace, 2 tin ring/pad, 3 hole

        def px(x, y):
            return int(x * ppm), int(y * ppm)

        def seg(a, b, w, v=1):
            (x0, y0), (x1, y1) = px(*a), px(*b)
            r = max(1, int(w * ppm / 2))
            if x0 == x1:
                ya, yb = sorted((y0, y1)); val[max(0, ya - r):yb + r, max(0, x0 - r):x0 + r] = np.maximum(val[max(0, ya - r):yb + r, max(0, x0 - r):x0 + r], v)
            elif y0 == y1:
                xa, xb = sorted((x0, x1)); val[max(0, y0 - r):y0 + r, max(0, xa - r):xb + r] = np.maximum(val[max(0, y0 - r):y0 + r, max(0, xa - r):xb + r], v)
            else:  # 45 degree segment
                n = max(abs(x1 - x0), abs(y1 - y0))
                for i in range(n + 1):
                    x = x0 + (x1 - x0) * i // n; y = y0 + (y1 - y0) * i // n
                    val[max(0, y - r):y + r, max(0, x - r):x + r] = np.maximum(val[max(0, y - r):y + r, max(0, x - r):x + r], v)

        def route(pts, w=0.3):
            for a, b in zip(pts, pts[1:]):
                seg(a, b, w)

        def disc(x, y, rad, v):
            cx, cy = px(x, y); r = int(rad * ppm)
            yy, xx = np.ogrid[-r:r + 1, -r:r + 1]
            m = xx * xx + yy * yy <= r * r
            ys, xs = slice(max(0, cy - r), cy + r + 1), slice(max(0, cx - r), cx + r + 1)
            sub = val[ys, xs]; mm = m[:sub.shape[0], :sub.shape[1]]
            sub[mm] = np.maximum(sub[mm], v) if v != 3 else v

        def via(x, y):
            disc(x, y, 0.45, 2); disc(x, y, 0.18, 3)

        rnd = random.Random(seed)
        cx, cy = 48.5, 17.0
        legs_top = [cx - 16.51 + i * 2.54 for i in range(14)]
        # digital header pins -> ATmega top legs (a bus that jogs down with a 45-degree bend)
        hdr = [X_TOP10 + i * 2.54 for i in range(4, 10)] + [X_TOP8 + i * 2.54 for i in range(8)]
        # monotonic pin->leg mapping, and pins further right turn higher: the L-shaped routes nest, none cross
        for i, hx in enumerate(hdr[:14]):
            lx = legs_top[i]
            ylane = 30.5 + i * 0.75
            route([(hx, TOP_Y - 1.5), (hx, ylane + 1.0), (hx - 1.0 if lx < hx else hx + 1.0, ylane), (lx, ylane), (lx, cy + 5.2)], 0.28)
        # analog header -> bottom legs
        for i in range(6):
            ax = X_ANA6 + i * 2.54; lx = legs_top[8 + i]
            route([(ax, BOT_Y + 1.5), (ax, 9.0 + i * 0.6), (lx, 9.0 + i * 0.6), (lx, cy - 5.2)], 0.28)
        # power rails (wide)
        route([(X_POW8 + 4 * 2.54, BOT_Y + 1.5), (X_POW8 + 4 * 2.54, 6.0), (13.0, 6.0), (13.0, 12.0)], 0.9)
        route([(X_POW8 + 5 * 2.54, BOT_Y + 1.5), (X_POW8 + 5 * 2.54, 4.6), (30.0, 4.6)], 0.9)
        route([(2.0, 7.6), (9.0, 7.6), (9.0, 12.0), (13.0, 12.0)], 0.9)
        # USB data -> 16U2 -> TX/RX -> ATmega
        route([(3.0, 36.9), (17.0, 36.9), (20.0, 36.0)], 0.3); route([(3.0, 38.5), (17.5, 38.5), (20.0, 37.0)], 0.3)
        route([(25.0, 36.0), (26.5, 34.5), (26.5, 24.0), (legs_top[0], 24.0), (legs_top[0], cy + 5.2)], 0.28)
        route([(25.0, 37.2), (27.8, 34.4), (27.8, 25.2), (legs_top[1], 25.2), (legs_top[1], cy + 5.2)], 0.28)
        # random short local traces + vias
        for _ in range(28):
            x, y = rnd.uniform(8, 64), rnd.uniform(8, 46)
            if 30 < x < 67 and 11 < y < 23:
                continue
            dx = rnd.choice([-1, 1]) * rnd.uniform(2, 7); dy = rnd.choice([-1, 1]) * rnd.uniform(2, 6)
            route([(x, y), (x + dx, y), (x + dx, y + dy)], rnd.choice([0.25, 0.3, 0.4]))
            via(x, y); via(x + dx, y + dy)
        for _ in range(24):
            via(rnd.uniform(5, 65), rnd.uniform(5, 48))
        # header pads (visible ring between the socket holes is hidden by plastic; pads where SMD parts sit)
        rgb = np.zeros((H, W, 4), np.float32)
        cols = {0: (0.055, 0.43, 0.64), 1: (0.11, 0.53, 0.74), 2: (0.80, 0.82, 0.84), 3: (0.02, 0.025, 0.03)}
        for k, c in cols.items():
            rgb[val == k] = (*c, 1.0)
        img = bpy.data.images.new("uno_pcb_art", W, H, alpha=False)
        img.pixels.foreach_set(rgb.ravel())
        img.pack()
        hgt = bpy.data.images.new("uno_pcb_height", W, H, alpha=False)
        hmap = np.zeros((H, W, 4), np.float32); hv = (val == 1) * 0.5 + (val == 2) * 1.0
        hmap[..., 0] = hmap[..., 1] = hmap[..., 2] = hv; hmap[..., 3] = 1
        hgt.pixels.foreach_set(hmap.ravel()); hgt.pack()
        hgt.colorspace_settings.name = "Non-Color"

        m = bpy.data.materials.new("unopcb_art")
        m.use_nodes = True
        nt = m.node_tree
        b = nt.nodes["Principled BSDF"]
        b.inputs["Roughness"].default_value = 0.38
        b.inputs["Coat Weight"].default_value = 0.35
        tc = nt.nodes.new("ShaderNodeTexCoord")
        mp = nt.nodes.new("ShaderNodeMapping")
        mp.inputs["Scale"].default_value = (1 / UNO_L, 1 / UNO_W, 1)
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"])
        tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = img; tx.interpolation = "Cubic"
        nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
        nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
        th = nt.nodes.new("ShaderNodeTexImage"); th.image = hgt; th.interpolation = "Cubic"
        nt.links.new(mp.outputs["Vector"], th.inputs["Vector"])
        bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.25; bump.inputs["Distance"].default_value = 0.05
        nt.links.new(th.outputs["Color"], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
        # tinned pads/vias are metallic
        sep = nt.nodes.new("ShaderNodeSeparateColor"); nt.links.new(th.outputs["Color"], sep.inputs["Color"])
        gt = nt.nodes.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.75
        nt.links.new(sep.outputs[0], gt.inputs[0]); nt.links.new(gt.outputs[0], b.inputs["Metallic"])
        return m

    # ------------------------------------------------------------------ UNO R3
    def uno_r3(self, loc=(0, 0, 0), variant="original", name="uno"):
        """variant: "original" (ATmega16U2 USB chip, DIP ATmega328P) or "clone" (CH340G + 12 MHz crystal, TQFP 328P)."""
        g = self.empty(name, loc)
        pcb_m = self.pcb_material()
        z = PCB_T
        # PCB outline: rectangle with the angled upper-right corner of the UNO
        bm = bmesh.new()
        pts = [(0, 0), (UNO_L - 2.5, 0), (UNO_L - 2.5, 3.0), (UNO_L, 5.5), (UNO_L, 37.0), (UNO_L - 2.5, 39.5),
               (UNO_L - 2.5, 50.0), (UNO_L - 5.0, UNO_W), (0, UNO_W)]
        vs = [bm.verts.new((x, y, 0)) for x, y in pts]
        f = bm.faces.new(vs)
        bmesh.ops.extrude_face_region(bm, geom=[f])
        for v in bm.verts:
            if v.co.z == 0 and v not in vs:
                pass
        bm.verts.ensure_lookup_table()
        for v in bm.verts[len(pts):]:
            v.co.z = PCB_T
        bm.normal_update()
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        pcb = self.mesh("uno_pcb", bm, pcb_m, (0, 0, 0), g, bevel=0.25)
        # mounting holes: copper ring + dark hole
        ring = self.mat("tin", "#cfd4da", 0.28, metal=1.0)
        hole = self.mat("hole", "#05070a", 0.9)
        for i, (x, y) in enumerate(HOLES):
            self.cyl(f"uno_ring{i}", 2.6, 0.06, (x, y, z + 0.03), ring, g, segs=40)
            self.cyl(f"uno_hole{i}", 1.6, 0.08, (x, y, z + 0.05), hole, g, segs=32)

        black = self.mat("hdrblack", "#121418", 0.55)
        gold = self.mat("pinmetal", "#c9b27a", 0.25, metal=1.0)

        def female_header(name, x0, y, n):
            L = n * 2.54
            self.box(f"{name}_body", (L, 2.54, 8.5), (x0 - 1.27 + L / 2, y, z + 4.25), black, g, bevel=0.25)
            for i in range(n):
                self.box(f"{name}_sock{i}", (1.0, 1.0, 0.2), (x0 + i * 2.54, y, z + 8.45), hole, g)
        female_header("hdr_top10", X_TOP10, TOP_Y, 10)
        female_header("hdr_top8", X_TOP8, TOP_Y, 8)
        female_header("hdr_pow8", X_POW8, BOT_Y, 8)
        female_header("hdr_ana6", X_ANA6, BOT_Y, 6)

        def male_2x3(name, cx, cy, vertical=True):
            self.box(f"{name}_base", (5.08, 7.62, 2.5) if vertical else (7.62, 5.08, 2.5), (cx, cy, z + 1.25), black, g, bevel=0.2)
            for i in range(3):
                for j in range(2):
                    dx, dy = ((j - 0.5) * 2.54, (i - 1) * 2.54) if vertical else ((i - 1) * 2.54, (j - 0.5) * 2.54)
                    self.box(f"{name}_p{i}{j}", (0.64, 0.64, 6.0), (cx + dx, cy + dy, z + 3.0), gold, g, bevel=0.1)
        male_2x3("icsp", 64.8, 27.94)
        male_2x3("icsp2", 17.9, 44.6, vertical=False)

        # USB-B receptacle (overhangs the left edge)
        steel = self.mat("usbsteel", "#d7dde4", 0.18, metal=1.0)
        self.box("usb_shell", (16.0, 12.0, 10.9), (-6.35 + 8.0, 37.7, z + 5.45), steel, g, bevel=0.5)
        self.box("usb_mouth", (0.6, 8.3, 7.4), (-6.35 - 0.05, 37.7, z + 5.6), hole, g, bevel=0.3)
        self.box("usb_tongue", (0.8, 4.6, 3.2), (-6.0, 37.7, z + 5.6), self.mat("usbwhite", "#e8e8e3", 0.5), g, bevel=0.2)
        # DC barrel jack
        jack = self.mat("jack", "#141518", 0.45, coat=0.2)
        self.box("dc_body", (14.0, 9.0, 11.0), (-1.9 + 7.0, 7.6, z + 5.5), jack, g, bevel=0.6)
        self.cyl("dc_mouth", 3.1, 1.0, (-2.0, 7.6, z + 6.2), hole, g, segs=40).rotation_euler = (0, math.radians(90), 0)
        self.cyl("dc_pin", 1.0, 2.5, (-1.4, 7.6, z + 6.2), steel, g, segs=24).rotation_euler = (0, math.radians(90), 0)

        sock = self.mat("socket", "#1a1c20", 0.6)
        chip = self.mat("chip", "#17181b", 0.38, coat=0.1, spec=0.4)
        leg = self.mat("leg", "#c6ccd3", 0.25, metal=1.0)
        chiptext = self.mat("chipink", "#8b9096", 0.6)
        cx, cy = 48.5, 17.0
        if variant == "original":
            self.box("dip_socket", (36.4, 10.2, 3.2), (cx, cy, z + 1.6), sock, g, bevel=0.3)
            self.box("dip_chip", (35.0, 7.4, 3.4), (cx, cy, z + 3.2 + 1.7), chip, g, bevel=0.35)
            self.cyl("dip_notch", 1.1, 0.3, (cx - 16.6, cy, z + 6.75), sock, g, segs=24)
            for i in range(14):
                for s in (-1, 1):
                    self.box(f"dip_leg{i}{s}", (0.5, 1.4, 1.6), (cx - 16.51 + i * 2.54, cy + s * 4.1, z + 3.6), leg, g, bevel=0.08)
            self.text("dip_mark", "ATMEGA328P-PU", 2.2, (cx + 1.0, cy + 0.6, z + 6.62), chiptext, g, bold=True).data.extrude = 0.01
            self.text("dip_mark2", "AU 2547", 1.6, (cx + 1.0, cy - 1.8, z + 6.62), chiptext, g, bold=False).data.extrude = 0.01

        else:  # clone: ATmega328P-AU (TQFP-32, 7x7 mm) soldered flat, empty DIP footprint holes left
            self.box("tqfp_body", (7.0, 7.0, 1.0), (cx, cy, z + 0.5), chip, g, bevel=0.12)
            for side in range(4):
                for i in range(8):
                    o = -2.8 + i * 0.8
                    if side == 0: p, sz = (cx + o, cy - 3.9), (0.3, 0.9)
                    elif side == 1: p, sz = (cx + o, cy + 3.9), (0.3, 0.9)
                    elif side == 2: p, sz = (cx - 3.9, cy + o), (0.9, 0.3)
                    else: p, sz = (cx + 3.9, cy + o), (0.9, 0.3)
                    self.box(f"tqfp_leg{side}_{i}", (*sz, 0.18), (p[0], p[1], z + 0.09), leg, g)
            self.text("tqfp_mark", "MEGA328P", 1.0, (cx, cy + 0.6, z + 1.01), chiptext, g).data.extrude = 0.01
            self.text("tqfp_mark2", "U-TH", 0.8, (cx, cy - 0.9, z + 1.01), chiptext, g, bold=False).data.extrude = 0.01
            self.cyl("tqfp_dot", 0.35, 0.05, (cx - 2.6, cy - 2.6, z + 1.02), self.mat("dotmark", "#2a2c30", 0.7), g, segs=16)
            ring = self.mat("tin", "#cfd4da", 0.28, metal=1.0)
            for i in range(14):
                for sgn in (-1, 1):
                    self.cyl(f"dipfp{i}{sgn}", 0.75, 0.05, (cx - 16.51 + i * 2.54, cy + sgn * 3.81, z + 0.03), ring, g, segs=16)
                    self.cyl(f"dipfph{i}{sgn}", 0.4, 0.07, (cx - 16.51 + i * 2.54, cy + sgn * 3.81, z + 0.04), self.mat("hole", "#05070a", 0.9), g, segs=12)
        # USB-serial chip (ATmega16U2, QFN-32) + 16 MHz crystal
        if variant == "original":
            self.box("u16u2", (5.0, 5.0, 0.9), (22.5, 36.0, z + 0.45), chip, g, bevel=0.15)
            self.text("u16u2_mark", "16U2", 0.9, (22.5, 36.0, z + 0.91), chiptext, g).data.extrude = 0.01
            self.box("xtal_can", (11.0, 4.6, 3.6), (12.0, 29.0, z + 1.8), steel, g, bevel=1.4)
        else:  # CH340G, SOIC-16 (10 x 4 mm body) + its 12 MHz crystal
            self.box("ch340_body", (10.0, 4.0, 1.5), (21.0, 35.5, z + 0.75), chip, g, bevel=0.15)
            for i in range(8):
                for sgn in (-1, 1):
                    self.box(f"ch340_leg{i}{sgn}", (0.42, 1.1, 0.3), (21.0 - 4.445 + i * 1.27, 35.5 + sgn * 2.4, z + 0.3), leg, g)
            self.text("ch340_mark", "CH340G", 1.25, (21.0, 35.5, z + 1.51), chiptext, g).data.extrude = 0.01
            self.box("xtal_can", (11.0, 4.6, 3.6), (12.0, 29.0, z + 1.8), steel, g, bevel=1.4)
            self.text("xtal_mark", "12.000", 1.2, (12.0, 29.0, z + 3.61), chiptext, g, bold=False).data.extrude = 0.01
        self.box("reson", (7.0, 2.2, 3.4), (40.0, 27.0, z + 1.7), self.mat("reson", "#3d6f9a", 0.4), g, bevel=0.7)
        # regulator, electrolytic caps, small SMD parts
        self.box("reg_body", (6.5, 3.5, 1.6), (15.0, 12.0, z + 0.8), chip, g, bevel=0.2)
        self.box("reg_tab", (3.0, 1.0, 0.25), (15.0, 14.2, z + 0.13), leg, g)
        cap = self.mat("ecap", "#1f2328", 0.35, coat=0.3)
        captop = self.mat("ecaptop", "#c4cad1", 0.25, metal=1.0)
        for i, (x, y) in enumerate([(20.5, 7.0), (27.0, 7.0)]):
            self.cyl(f"ecap{i}", 3.15, 6.5, (x, y, z + 3.25), cap, g, segs=48, bevel=0.4)
            self.cyl(f"ecapt{i}", 2.9, 0.15, (x, y, z + 6.55), captop, g, segs=48)
            self.box(f"ecapstripe{i}", (0.3, 2.2, 6.0), (x - 3.1, y, z + 3.2), self.mat("capstripe", "#9aa3ad", 0.4), g)
        smd_b = self.mat("smd", "#2a2620", 0.5)
        smd_e = self.mat("smdend", "#cfd4da", 0.3, metal=1.0)
        import random
        rnd = random.Random(7)
        spots = [(30, 30), (32, 33), (34, 30), (27, 25), (29, 22), (55, 30), (58, 33), (52, 34), (20, 20), (24, 24),
                 (10, 22), (8, 26), (36, 38), (40, 40), (44, 36), (60, 40), (58, 26), (25, 44), (31, 44), (12, 40)]
        for i, (x, y) in enumerate(spots):
            rot = rnd.choice([0, 90])
            w, h = (1.6, 0.8) if rot == 0 else (0.8, 1.6)
            self.box(f"smd{i}", (w, h, 0.5), (x, y, z + 0.25), smd_b, g, bevel=0.05)
            for s in (-1, 1):
                ex, ey = ((s * 0.65, 0) if rot == 0 else (0, s * 0.65))
                self.box(f"smde{i}{s}", (0.32 if rot == 0 else 0.82, 0.82 if rot == 0 else 0.32, 0.52), (x + ex, y + ey, z + 0.26), smd_e, g)
        # reset button
        self.box("rst_base", (6.0, 6.0, 1.8), (6.5, 48.0, z + 0.9), self.mat("rstmetal", "#b9c0c8", 0.3, metal=1.0), g, bevel=0.2)
        self.cyl("rst_cap", 1.8, 1.4, (6.5, 48.0, z + 2.4), self.mat("rstcap", "#d62f2f", 0.4), g, segs=32, bevel=0.3)
        # LEDs: ON (green) and L / TX / RX (amber)
        self.leds = leds = {}
        for name_, (x, y), col in [("ON", (61.0, 31.0), "#3cff7a"), ("L", (27.5, 41.5), "#ffb02e"),
                                  ("TX", (27.5, 39.2), "#ffb02e"), ("RX", (27.5, 37.0), "#ffb02e")]:
            mm = self.mat(f"led_{name}_{name_}", "#f0e6c8", 0.2, emit=col, strength=0.0)
            self.box(f"led_{name_}", (1.6, 0.8, 0.6), (x, y, z + 0.3), mm, g, bevel=0.1)
            leds[name_] = mm
            self.silk(f"silk_led_{name_}", name_, 1.3, (x + 2.0, y, z + 0.02), g, align="LEFT")

        # silkscreen labels (pin names along the headers, section titles)
        for i, lab in enumerate(TOP10):
            self.silk(f"s_t10_{i}", lab, 1.15, (X_TOP10 + i * 2.54, TOP_Y - 3.0, z + 0.02), g, rot_z=math.radians(90), align="RIGHT")
        for i, lab in enumerate(TOP8):
            self.silk(f"s_t8_{i}", lab, 1.15, (X_TOP8 + i * 2.54, TOP_Y - 3.0, z + 0.02), g, rot_z=math.radians(90), align="RIGHT")
        for i, lab in enumerate(POW8):
            if lab:
                self.silk(f"s_p8_{i}", lab, 1.15, (X_POW8 + i * 2.54, BOT_Y + 3.0, z + 0.02), g, rot_z=math.radians(90), align="LEFT")
        for i, lab in enumerate(ANA6):
            self.silk(f"s_a6_{i}", lab, 1.15, (X_ANA6 + i * 2.54, BOT_Y + 3.0, z + 0.02), g, rot_z=math.radians(90), align="LEFT")
        self.silk("s_digital", "DIGITAL (PWM~)", 1.6, (52.0, TOP_Y - 11.8, z + 0.02), g)
        self.silk("s_power", "POWER", 1.5, (36.8, BOT_Y + 10.6, z + 0.02), g)
        self.silk("s_analog", "ANALOG IN", 1.5, (57.2, BOT_Y + 10.6, z + 0.02), g)
        self.silk("s_name", "UNO R3", 4.2, (50.0, 32.5, z + 0.02), g)
        self.silk("s_reset", "RESET", 1.2, (6.5, 44.0, z + 0.02), g)
        self.silk("s_icsp", "ICSP", 1.2, (64.8, 22.6, z + 0.02), g, rot_z=math.radians(90))
        # under-board shadow catcher feet (the board sits on 4 tiny standoffs)
        foot = self.mat("foot", "#0a0c10", 0.9)
        for i, (x, y) in enumerate(HOLES):
            self.cyl(f"uno_foot{i}", 2.2, 1.2, (x, y, -0.6), foot, g, segs=24)
        g.location = (loc[0], loc[1], loc[2] + 1.2)
        g["leds"] = list(leds)
        self.board_leds = getattr(self, "board_leds", {})
        self.board_leds[name] = leds
        return g

    def usb_b_cable(self, board, out=0.0, color="#1b1d22", length=180.0, name="usbcab", end=None):
        """USB-B plug + cable for `board` (group from uno_r3). out = mm the plug is pulled back (0 = fully in).
        Returns the plug group; animate plug.location.x (board-local mm) for the insertion."""
        mx, my, mz = -6.35, 37.7, PCB_T + 5.6          # receptacle mouth, board-local
        p = self.empty(name + "_plug", (mx - out, my, mz), board)
        mold = self.mat(name + "_mold", color, 0.5, coat=0.15)
        steel = self.mat("usbsteel", "#d7dde4", 0.18, metal=1.0)
        # metal shell that goes into the receptacle (8.0 x 7.3 mm USB-B plug face, 9 mm deep)
        self.box(name + "_shell", (9.0, 8.0, 7.3), (4.5, 0, 0), steel, p, bevel=0.6)
        self.box(name + "_face", (0.3, 5.0, 3.6), (9.0, 0, 0.1), self.mat("hole", "#05070a", 0.9), p, bevel=0.2)
        # overmould body + strain relief
        self.box(name + "_body", (22.0, 15.5, 12.0), (-11.0, 0, 0), mold, p, bevel=2.2)
        self.box(name + "_grip", (0.6, 15.6, 12.1), (-6.0, 0, 0), self.mat(name + "_grip", "#2a2d34", 0.7), p)
        relief = self.cyl(name + "_relief", 3.6, 12.0, (-27.5, 0, 0), mold, p, segs=32, r2=2.4)
        relief.rotation_euler = (0, math.radians(-90), 0)
        # cable: smooth curve leaving to the left and down onto the mat
        cu = bpy.data.curves.new(name + "_wire", "CURVE")
        cu.dimensions = "3D"
        cu.bevel_depth, cu.bevel_resolution = 2.1, 6
        sp = cu.splines.new("BEZIER")
        zf = -mz - 1.2 + 2.1                            # cable lying on the mat
        pts = [(-33.5, 0, 0), (-60, -4, zf), (-length, -40, zf)] if end is None else               [(-33.5, 0, 0), (-55, -2, zf), (end[0] * 0.6, end[1] * 0.35, zf), (end[0], end[1], zf + 4)]
        sp.bezier_points.add(len(pts) - 1)
        for bp, co in zip(sp.bezier_points, pts):
            bp.co = co
            bp.handle_left_type = bp.handle_right_type = "AUTO"
        ob = bpy.data.objects.new(name + "_wire", cu)
        cu.materials.append(mold)
        self._link(ob, p)
        return p

    def hcsr04(self, loc=(0, 0, 0), name="hc", upright=True):
        """HC-SR04 ultrasonic module (45 x 20 mm PCB, two 16 mm transducer cans, 12 MHz crystal, 4-pin header
        VCC TRIG ECHO GND). Local frame: PCB in the x/z plane facing -y (cans point to -y) when upright, header pins
        going down (-z) so it can stand in a breadboard. Returns the group; info in self.hc[name] (can centres, pins)."""
        g = self.empty(name, loc)
        pcb = self.mat("hc_pcb", "#1d5fa8", 0.42, coat=0.3)
        steel = self.mat("hc_can", "#c9cfd6", 0.28, metal=1.0)
        mesh = self.mat("hc_mesh", "#2c3138", 0.85)
        if "hc_mesh_done" not in self.mats:
            nt = mesh.node_tree; bsdf = nt.nodes["Principled BSDF"]
            tc = nt.nodes.new("ShaderNodeTexCoord"); br = nt.nodes.new("ShaderNodeTexChecker")
            br.inputs["Scale"].default_value = 900.0
            nt.links.new(tc.outputs["Object"], br.inputs["Vector"])
            bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.6
            nt.links.new(br.outputs["Fac"], bump.inputs["Height"]); nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
            self.mats["hc_mesh_done"] = mesh
        ring = self.mat("hc_ring", "#14171c", 0.6)
        gold = self.mat("pinmetal", "#c9b27a", 0.25, metal=1.0)
        black = self.mat("hdrblack", "#121418", 0.55)
        silk = self.mat("silk", "#f4f6f8", 0.6)
        # PCB stands up: 45 (x) wide, 20 (z) tall, 1.6 (y) thick; its front face at y = 0
        self.box(name + "_pcb", (45.0, 1.6, 20.0), (0, 0.8, 12.0), pcb, g, bevel=0.3)
        cans = {}
        for side, sx in (("T", -13.0), ("R", 13.0)):        # T = transmitter (speaker), R = receiver (microphone)
            c = self.cyl(f"{name}_can{side}", 8.0, 12.0, (sx, -6.0, 13.0), steel, g, segs=64, bevel=0.5)
            c.rotation_euler = (math.radians(90), 0, 0)
            r = self.cyl(f"{name}_lip{side}", 8.15, 1.0, (sx, -11.6, 13.0), steel, g, segs=64, bevel=0.3)
            r.rotation_euler = (math.radians(90), 0, 0)
            m = self.cyl(f"{name}_mesh{side}", 6.9, 0.5, (sx, -12.05, 13.0), mesh, g, segs=64)
            m.rotation_euler = (math.radians(90), 0, 0)
            b = self.cyl(f"{name}_base{side}", 8.3, 1.2, (sx, -0.6, 13.0), ring, g, segs=64)
            b.rotation_euler = (math.radians(90), 0, 0)
            cans[side] = Vector((sx, -12.3, 13.0))
            self.text(f"{name}_lbl{side}", side, 2.0, (sx + (6.5 if side == "T" else -6.5), -0.05, 20.0), silk, g, bold=True).rotation_euler = (math.radians(90), 0, 0)
        # crystal between the cans and the chips on the back are hidden; show the crystal + 'HC-SR04' silk
        self.box(name + "_xtal", (8.0, 3.2, 3.0), (0, -1.6, 18.5), steel, g, bevel=1.2)
        self.text(name + "_title", "HC-SR04", 2.0, (0, -0.05, 6.4), silk, g).rotation_euler = (math.radians(90), 0, 0)
        # back side: the driver / amplifier chips and a few SMD parts (seen when the camera goes round)
        chip = self.mat("chip", "#17181b", 0.38, coat=0.1, spec=0.4)
        leg = self.mat("leg", "#c6ccd3", 0.25, metal=1.0)
        for i, (cx, cz, w, h) in enumerate([(-11.0, 12.0, 10.0, 4.0), (6.0, 15.0, 5.0, 4.0), (12.0, 9.0, 5.0, 4.0)]):
            self.box(f"{name}_bchip{i}", (w, 1.4, h), (cx, 2.3, cz), chip, g, bevel=0.15)
            n = int(w / 1.27)
            for j in range(n):
                for sz_ in (-1, 1):
                    self.box(f"{name}_bleg{i}_{j}{sz_}", (0.42, 0.4, 1.0), (cx - w / 2 + 0.6 + j * 1.27, 1.8, cz + sz_ * (h / 2 + 0.4)), leg, g)
        smd_b = self.mat("smd", "#2a2620", 0.5)
        for i, (cx, cz) in enumerate([(-2, 6), (0, 6), (2, 6), (-4, 17), (19, 15), (19, 5), (-19, 6), (-19, 17)]):
            self.box(f"{name}_bsmd{i}", (1.6, 0.6, 0.8), (cx, 1.9, cz), smd_b, g, bevel=0.05)
        # 4-pin header along the bottom edge: VCC TRIG ECHO GND (x = -3.81 .. +3.81), pins bent down
        self.box(name + "_hdr", (10.16, 2.5, 2.5), (0, 0.8, 0.8), black, g, bevel=0.2)
        pins = {}
        for i, lab in enumerate(["Vcc", "Trig", "Echo", "Gnd"]):
            x = -3.81 + i * 2.54
            self.box(f"{name}_pin{i}", (0.64, 0.64, 8.5), (x, 0.8, -2.2), gold, g, bevel=0.1)
            self.text(f"{name}_pl{i}", lab, 1.1, (x, -0.05, 2.9), silk, g).rotation_euler = (math.radians(90), 0, 0)
            pins[lab.upper()] = Vector((x, 0.8, -6.4))
        if not upright:
            g.rotation_euler = (math.radians(-90), 0, 0)
        self.hc = getattr(self, "hc", {})
        self.hc[name] = {"group": g, "cans": cans, "pins": pins}
        return g

    def led5mm(self, anode, cathode, color, name="led", lift=6.0):
        """5 mm diffused single-colour LED; anode (long leg) in hole `anode`, cathode in `cathode`.
        Returns {group, top, set(on 0..1)}: tinted dome when off, glowing dome + small point light when on."""
        a, c_ = Vector(anode), Vector(cathode)
        g = self.empty(name)
        c = (a + c_) / 2
        z0 = pbl.TOP + lift
        self._leg(name + "_la", a, z0, g, 0.45)
        self._leg(name + "_lk", c_, z0 - 1.2, g, 0.45)
        m = bpy.data.materials.new(name + "_dome")
        m.use_nodes = True
        b = m.node_tree.nodes["Principled BSDF"]
        rgb = lin(color)
        b.inputs["Base Color"].default_value = (*[0.35 + 0.5 * x for x in rgb], 1)
        b.inputs["Roughness"].default_value = 0.3
        b.inputs["Coat Weight"].default_value = 0.6
        b.inputs["Emission Color"].default_value = (*rgb, 1)
        b.inputs["Emission Strength"].default_value = 0.0
        if hasattr(m, "surface_render_method"):
            pass
        self.cyl(name + "_flange", 2.95, 1.0, (c.x, c.y, z0 + 0.5), m, g, segs=40)
        self.cyl(name + "_body", 2.5, 4.4, (c.x, c.y, z0 + 1.0 + 2.2), m, g, segs=40)
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=40, v_segments=20, radius=2.5)
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -1e-4], context="VERTS")
        self.mesh(name + "_dome", bm, m, (c.x, c.y, z0 + 5.4), g, smooth_shade=True)
        ld = bpy.data.lights.new(name + "_light", "POINT")
        ld.energy, ld.color, ld.shadow_soft_size = 0.0, rgb, 0.004
        lo = bpy.data.objects.new(name + "_light", ld)
        self._link(lo, g)
        lo.location = (c.x, c.y, z0 + 4.0)
        info = {"group": g, "top": Vector((c.x, c.y, z0 + 8.0))}

        def set(on):
            b.inputs["Emission Strength"].default_value = 6.0 * on
            ld.energy = 0.05 * on
        info["set"] = set
        set(0.0)
        return info

    def uno_pin(self, board, label):
        """world-mm point at the top of a female header socket of `board` (group from uno_r3), e.g. "D9", "GND_D",
        "5V", "GND_P". Works for any board location/rotation (uses the group's matrix)."""
        z = PCB_T + 8.6
        if label.startswith("D") and label[1:].isdigit():
            n = int(label[1:])
            x = X_TOP8 + (7 - n) * 2.54 if n <= 7 else X_TOP10 + (13 - n + 4) * 2.54
            loc = Vector((x, TOP_Y, z))
        elif label == "GND_D":
            loc = Vector((X_TOP10 + 3 * 2.54, TOP_Y, z))
        else:
            loc = Vector((X_POW8 + POW8.index({"GND_P": "GND"}.get(label, label)) * 2.54, BOT_Y, z))
        bpy.context.view_layer.update()
        # board children live in board-local millimetres; board.matrix_world already contains the root's 0.001 scale
        return Vector(board.matrix_world @ loc) / pbl.MM

    def led(self, name, on, strength=6.0, board=None):
        m = (self.board_leds[board] if board else self.leds)[name]
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = strength if on else 0.0

    # ------------------------------------------------------------------ light + camera
    def studio_lights(self, target=(0.034, 0.027, 0.004), key=3.0):
        c = Vector(target)

        def area(name, offset, power, size, color, shape="RECTANGLE"):
            d = bpy.data.lights.new(name, "AREA")
            d.energy, d.color = power, lin(color)
            d.shape = shape
            d.size = size
            if shape == "RECTANGLE":
                d.size_y = size * 0.6
            o = bpy.data.objects.new(name, d)
            self.scene.collection.objects.link(o)
            o.location = c + Vector(offset)
            o.rotation_euler = (c - o.location).to_track_quat("-Z", "Y").to_euler()
            return o
        area("key", (-0.22, -0.26, 0.34), key, 0.45, "#fff3e6")          # big soft key, front-left
        area("rim", (0.16, 0.30, 0.12), key * 1.4, 0.16, "#cfe6ff")      # hard rim from behind-right
        area("fill", (0.30, -0.16, 0.08), key * 0.18, 0.5, "#b7c8ff")    # low fill
        area("top", (0.0, 0.0, 0.5), key * 0.3, 0.6, "#ffffff")         # soft top for the silkscreen
        w = self.scene.world.node_tree.nodes["Background"]
        w.inputs["Color"].default_value = (*lin("#0b111c"), 1)
        w.inputs["Strength"].default_value = 0.12

    def camera(self, loc, target, lens=50.0, fstop=2.8, focus=None, name="cam"):
        cd = bpy.data.cameras.new(name)
        cd.lens = lens
        cd.sensor_width = 36
        cd.clip_start = 0.002
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = fstop
        cd.dof.focus_distance = (Vector(focus or target) - Vector(loc)).length
        o = bpy.data.objects.new(name, cd)
        self.scene.collection.objects.link(o)
        o.location = loc
        o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        self.scene.camera = o
        return o

    def render_still(self, path, samples=64):
        sc = self.scene
        if hasattr(sc.eevee, "taa_render_samples"):
            sc.eevee.taa_render_samples = samples
        sc.render.filepath = path
        sc.render.image_settings.file_format = "PNG"
        bpy.ops.render.render(write_still=True)
