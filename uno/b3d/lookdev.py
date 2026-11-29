"""Look-dev v1: UNO R3 on the blue grid mat, two mat tones x three shots.

    blender -b -P uno/b3d/lookdev.py -- <tone> <outdir>
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import uk  # noqa: E402

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
tone = argv[0] if argv else "navy"
out = os.path.abspath(argv[1]) if len(argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
os.makedirs(out, exist_ok=True)

k = uk.UnoKit(tone=tone)
k.mat_desk()
k.uno_r3()
k.led("ON", True, 8.0)
k.led("L", True, 6.0)
k.studio_lights()

M = 0.001
shots = {
    # wide 3/4 hero, 50 mm
    "wide": dict(loc=(-0.080, -0.125, 0.120), target=(0.034, 0.025, 0.004), lens=50, fstop=11.0),
    # macro on the digital header labels, 100 mm, shallow focus
    "macro": dict(loc=(0.046, 0.022, 0.062), target=(0.046, 0.0455, 0.0029), lens=100, fstop=16.0),
    # low angle on the USB / power side, 35 mm
    "usb": dict(loc=(-0.095, -0.010, 0.035), target=(0.002, 0.024, 0.006), lens=40, fstop=8.0),
}
only = os.environ.get('UK_ONLY')
for name, s in shots.items():
    if only and name != only:
        continue
    k.camera(**s, name=f"cam_{name}")
    k.render_still(os.path.join(out, f"lookdev_{tone}_{name}.png"), samples=int(os.environ.get("UK_SAMPLES", "64")))
print("LOOKDEV_DONE", tone, out)
