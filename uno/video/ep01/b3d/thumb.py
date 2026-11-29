"""Thumbnail hero frames for Arduino Made Simple #1 (Blender, EEVEE high samples).

    blender -b -P uno/video/ep01/b3d/thumb.py -- <outdir>
Writes hero_a.png (original UNO, cable in, L LED glowing; empty space on the left for text) and hero_b.png (clone UNO,
macro on the CH340G chip). Text is added by uno/video/ep01/make_thumbs.py.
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
out = os.path.abspath(argv[0]) if argv else os.path.join(HERE, "build", "thumbs")
os.makedirs(out, exist_ok=True)

k = uk.UnoKit(tone="navy")
k.mat_desk(size=(520.0, 360.0), center=(20.0, 40.0))
orig = k.uno_r3(loc=(0, 0, 0), variant="original", name="orig")
clone = k.uno_r3(loc=(140, 0, 0), variant="clone", name="clone")
k.usb_b_cable(orig, out=0.0, name="usbo")
k.studio_lights(target=(0.034, 0.027, 0.004), key=3.0)
k.glare(threshold=6.0)
for b in ("orig", "clone"):
    k.led("ON", True, 9.0, board=b)
k.led("L", True, 12.0, board="orig")
cam, tgt = pbl.Kit.camera(k, lens=50, fstop=9.0)
sc = k.scene
if hasattr(sc.eevee, "taa_render_samples"):
    sc.eevee.taa_render_samples = int(os.environ.get("UK_SAMPLES", "128"))

bpy_rim = __import__("bpy").data.lights["rim"]; bpy_rim.energy *= 0.25  # the glossy PCB mirrors the rim light at this low angle
# A: board on the right two thirds, low 3/4 view, text space on the left
cam.location = V((-62, -118, 74)) * MM
tgt.location = V((22, 28, 5)) * MM
sc.render.filepath = os.path.join(out, "hero_a.png")
import bpy  # noqa: E402
bpy.ops.render.render(write_still=True)

# B: macro on the clone's CH340G (text space on the left)
cam.location = V((140 + 5, 14, 44)) * MM
tgt.location = V((140 + 14, 35.5, 2.8)) * MM
cam.data.lens = 70
cam.data.dof.aperture_fstop = 5.0
sc.render.filepath = os.path.join(out, "hero_b.png")
bpy.ops.render.render(write_still=True)
print("THUMB_HERO_DONE", out)
