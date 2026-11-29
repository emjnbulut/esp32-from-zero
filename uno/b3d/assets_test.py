"""Asset test: original vs clone UNO side by side + USB-B cable plugged into the original.

    blender -b -P uno/b3d/assets_test.py -- <outdir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uk  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out = os.path.abspath(argv[0]) if argv else os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
os.makedirs(out, exist_ok=True)
S = int(os.environ.get("UK_SAMPLES", "48"))

k = uk.UnoKit(tone="navy")
k.mat_desk(center=(40.0, 25.0))
orig = k.uno_r3(loc=(-8, 0, 0), variant="original", name="uno_orig")
clone = k.uno_r3(loc=(78, 0, 0), variant="clone", name="uno_clone")
k.usb_b_cable(orig, out=0.0)
k.led("ON", True, 8.0, board="uno_orig")
k.led("ON", True, 8.0, board="uno_clone")
k.studio_lights(target=(0.072, 0.027, 0.004))

k.camera(loc=(0.072, -0.150, 0.170), target=(0.072, 0.024, 0.004), lens=50, fstop=11.0, name="cam_pair")
k.render_still(os.path.join(out, "assets_pair.png"), samples=S)
# top-down on the two USB chips (16U2 vs CH340G)
k.camera(loc=(0.020, 0.030, 0.085), target=(0.020, 0.0355, 0.003), lens=100, fstop=16.0, name="cam_chip_o")
k.render_still(os.path.join(out, "assets_chip_orig.png"), samples=S)
k.camera(loc=(0.106, 0.030, 0.085), target=(0.106, 0.0355, 0.003), lens=100, fstop=16.0, name="cam_chip_c")
k.render_still(os.path.join(out, "assets_chip_clone.png"), samples=S)
# the plugged-in cable
k.camera(loc=(-0.085, -0.060, 0.060), target=(-0.012, 0.034, 0.006), lens=50, fstop=11.0, name="cam_usb")
k.render_still(os.path.join(out, "assets_usb_in.png"), samples=S)
print("ASSETS_DONE", out)
