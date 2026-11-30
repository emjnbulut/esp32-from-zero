"""Look test for the HC-SR04 model (uk.UnoKit.hcsr04).  blender -b -P uno/b3d/hc_test.py -- <outdir>"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uk  # noqa: E402
import pbl  # noqa: E402
from pbl import MM  # noqa: E402
from mathutils import Vector as V  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = os.path.abspath(argv[0]) if argv else os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
k = uk.UnoKit(tone="navy")
k.mat_desk(size=(300.0, 240.0), center=(0.0, 20.0))
k.hcsr04(loc=(0, 0, 6.4), name="hc")
k.studio_lights(target=(0.0, 0.0, 0.012))
cam, tgt = pbl.Kit.camera(k, lens=60, fstop=18.0)
cam.location = V((-45, -95, 45)) * MM
tgt.location = V((0, -4, 13)) * MM
k.render_still(os.path.join(out, "hc_front.png"), samples=48)
cam.location = V((40, 60, 40)) * MM
tgt.location = V((0, 0, 8)) * MM
k.render_still(os.path.join(out, "hc_back.png"), samples=48)
print("HC_DONE")
