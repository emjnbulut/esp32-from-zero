"""Phone screen images for the Episode 13 Blender shots: the weather page of
lessons/13-weather-station/code/weather_station/weather_station.ino (sendPage(): "My room", temperature with one
decimal, humidity without, comfort word; refresh every 5 s) and the Wi-Fi screens (reused from Episode 12 with the
network "PinByPin-Weather").

    .venv/Scripts/python video/ep13/b3d/phone_screens.py     # -> video/ep13/b3d/build/phone/<state>.png

States: wifi_list / wifi_tap / wifi_connected, w_<t*10>_<h> (page), w_<t*10>_<h>_r (page while it reloads: thin
progress bar + dimmed), w_none (sensor didn't answer: "--"), mm_<t*10>_<h> (challenge page with max/min line).
ep13_3d.py imports wstate() to name a state and runs this script automatically (Blender's Python has no PIL).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("phone_screens_ep12", os.path.join(HERE, "..", "..", "ep12", "b3d", "phone_screens.py"))
PS12 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(PS12)

W, H = PS12.W, PS12.H
OUT = os.path.join(HERE, "build", "phone")
NET = "PinByPin-Weather"
PS12.NET = NET
PS12.WIFI_ROWS = ["HomeNet-5G", NET, "Cafe_Free", "NETGEAR-22"]
TAPS = {"wifi_net": PS12.TAPS["wifi_net"]}
MINMAX = (24.1, 21.6)

TEMPS = [23.4, 23.6, 24.1, 24.6, 25.1, 25.6]
HUMS = list(range(38, 93))


def wstate(t, h, reload=False, mm=False):
    if t is None:
        return "w_none"
    return ("mm" if mm else "w") + "_%d_%d" % (round(t * 10), round(h)) + ("_r" if reload else "")


STATES = ["wifi_list", "wifi_tap", "wifi_connected", "w_none"]
for t in TEMPS:
    for h in HUMS:
        STATES += [wstate(t, h), wstate(t, h, reload=True)]
for h in (45, 46, 47):
    STATES.append(wstate(23.4, h, mm=True))


def comfort(t, h):
    if t is None:
        return "?"
    if t > 27:
        return "HOT"
    if t < 18:
        return "COLD"
    if h > 65:
        return "DAMP"
    if h < 30:
        return "DRY"
    return "NICE"


def draw(state):
    from PIL import Image, ImageDraw, ImageFont
    if state.startswith("wifi"):
        return PS12.draw(state)
    f = lambda size, bold=True: ImageFont.truetype(PS12.FONT_B if bold else PS12.FONT_R, size)  # noqa: E731
    rgb = PS12._rgb
    img = Image.new("RGB", (W, H), rgb("#0b1220"))
    g = ImageDraw.Draw(img)

    def text_c(cy, s, font, fill):
        tw = g.textlength(s, font=font)
        g.text((W / 2 - tw / 2, cy - font.size * 0.62), s, font=font, fill=fill)

    # status bar + browser bar like Episode 12
    g.rectangle([0, 0, W, 56], fill=rgb("#05080f"))
    g.text((26, 12), "9:41", font=f(26), fill=(255, 255, 255))
    cx, cy = W - 128, 42
    for r in (8, 16, 24):
        g.arc([cx - r, cy - r, cx + r, cy + r], 225, 315, fill=(255, 255, 255), width=4)
    g.rounded_rectangle([W - 82, 18, W - 34, 40], radius=5, outline=(255, 255, 255), width=3)
    g.rectangle([W - 78, 22, W - 48, 36], fill=(255, 255, 255))
    g.rectangle([0, 56, W, 150], fill=rgb("#1f2937"))
    g.rounded_rectangle([24, 70, 516, 130], radius=30, fill=rgb("#111827"))
    g.text((54, 80), "192.168.4.1", font=f(30, False), fill=rgb("#e5e7eb"))
    parts = state.split("_")
    if state == "w_none":
        t = h = None
    else:
        t, h = int(parts[1]) / 10.0, int(parts[2])
    reload = state.endswith("_r")
    mm = state.startswith("mm_")
    grey = rgb("#94a3b8")
    text_c(232, "My room", f(56), (255, 255, 255))
    text_c(340, "temperature", f(30, False), grey)
    text_c(430, ("--" if t is None else "%.1f" % t) + " °C", f(96), (255, 255, 255))
    text_c(560, "humidity", f(30, False), grey)
    text_c(650, ("--" if h is None else "%d" % h) + " %", f(96), (255, 255, 255))
    c = comfort(t, h)
    col = {"NICE": "#2fbf71", "HOT": "#e5484d", "COLD": "#3b82f6", "DAMP": "#5fb6e8", "DRY": "#f59e0b"}.get(c, "#94a3b8")
    text_c(790, c, f(60), rgb(col))
    if mm:
        text_c(900, "since power-on:", f(28, False), grey)
        text_c(950, "max %.1f °C · min %.1f °C" % MINMAX, f(32), rgb("#ffd166"))
    if reload:
        dim = Image.new("RGB", (W, H), (0, 0, 0))
        img = Image.blend(img, dim, 0.35)
        g = ImageDraw.Draw(img)
        g.rectangle([0, 146, int(W * 0.62), 152], fill=rgb("#3b82f6"))
    return img


def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for s in STATES:
        p = os.path.join(OUT, s + ".png")
        draw(s).save(p)
        n += 1
    print(n, "phone screens ->", OUT)


if __name__ == "__main__":
    sys.exit(main())
