"""The Episode 13 OLED weather card, pixel for pixel as lessons/13-weather-station/code/weather_station/weather_station.ino
draws it (drawCard(), comfort(), drawFace()), on the oledfont.Screen used by the Blender shots. Pure Python.

    from weather_card import card, comfort
    scr = card(23.4, 45)          # 'NICE' + smiling face
    scr = card(None, None)        # "no answer from DHT11"
    scr = card(23.4, 45, minmax=(24.0, 21.0))   # the challenge's bottom line
"""
from oledfont import Screen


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


def _r0(x):
    """Arduino print(x, 0): round half up"""
    return str(int(x + 0.5)) if x >= 0 else str(-int(-x + 0.5))


def circle(s, x0, y0, r, fill=False):
    """Adafruit_GFX drawCircle / fillCircle (midpoint)"""
    if fill:
        for y in range(-r, r + 1):
            for x in range(-r, r + 1):
                if x * x + y * y <= r * r + r:
                    s.set(x0 + x, y0 + y)
        return
    f, ddx, ddy, x, y = 1 - r, 1, -2 * r, 0, r
    for px, py in ((x0, y0 + r), (x0, y0 - r), (x0 + r, y0), (x0 - r, y0)):
        s.set(px, py)
    while x < y:
        if f >= 0:
            y -= 1
            ddy += 2
            f += ddy
        x += 1
        ddx += 2
        f += ddx
        for px, py in ((x0 + x, y0 + y), (x0 - x, y0 + y), (x0 + x, y0 - y), (x0 - x, y0 - y),
                       (x0 + y, y0 + x), (x0 - y, y0 + x), (x0 + y, y0 - x), (x0 - y, y0 - x)):
            s.set(px, py)


def line(s, x0, y0, x1, y1):
    """Bresenham, like Adafruit_GFX writeLine"""
    dx, dy = abs(x1 - x0), -abs(y1 - y0)
    sx, sy = (1 if x0 < x1 else -1), (1 if y0 < y1 else -1)
    err = dx + dy
    while True:
        s.set(x0, y0)
        if x0 == x1 and y0 == y1:
            break
        e2 = 2 * err
        if e2 >= dy:
            err += dy
            x0 += sx
        if e2 <= dx:
            err += dx
            y0 += sy


def face(s, x, y, happy):
    circle(s, x, y, 14)
    circle(s, x - 5, y - 4, 2, fill=True)
    circle(s, x + 5, y - 4, 2, fill=True)
    if happy:
        line(s, x - 6, y + 4, x - 2, y + 7)
        line(s, x - 2, y + 7, x + 2, y + 7)
        line(s, x + 2, y + 7, x + 6, y + 4)
    else:
        line(s, x - 6, y + 6, x + 6, y + 6)


def card(t, h, minmax=None):
    s = Screen()
    if t is None:
        s.text(0, 0, "no answer from DHT11", 1)
        s.text(0, 16, "check the data wire", 1)
        s.text(0, 28, "on GPIO 4", 1)
    else:
        x = s.text(0, 2, _r0(t), 3)
        s.text(x, 2, " C", 1)
        x = s.text(0, 34, _r0(h), 2)
        s.text(x, 34, " %", 2)
        c = comfort(t, h)
        face(s, 108, 20, c == "NICE")
        s.text(108 - len(c) * 3, 42, c, 1)
    if minmax and minmax[0] > -100:
        s.text(0, 56, "max %s  min %s" % (_r0(minmax[0]), _r0(minmax[1])), 1)
    else:
        s.text(0, 56, "phone: 192.168.4.1", 1)
    return s


if __name__ == "__main__":  # quick look: python video/ep13/b3d/weather_card.py -> build/card_test.png
    import os
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "b3d"))
    os.makedirs(os.path.join(os.path.dirname(__file__), "build"), exist_ok=True)
    from PIL import Image
    ims = [card(23.4, 45).image(4), card(23.4, 88).image(4), card(None, None).image(4), card(29.0, 50, (29.0, 21.6)).image(4)]
    out = Image.new("RGB", (ims[0].width * 2 + 8, ims[0].height * 2 + 8), (40, 40, 40))
    for i, im in enumerate(ims):
        out.paste(im, ((i % 2) * (im.width + 8), (i // 2) * (im.height + 8)))
    out.save(os.path.join(os.path.dirname(__file__), "build", "card_test.png"))
