"""Still cards for Episode 12 v3 -> video/ep12/build/cards/<id>.png (used by "img:<id>" segments, video/b3d/assemble.py).

    .venv/Scripts/python video/ep12/make_cards.py

wiring: every connection of lessons/12-phone-control (no OLED), big enough to read on a phone, shown ~8 s after the
top-down wiring shot so a viewer can pause and copy it (creator 4 Dec 2026: "which pin goes where was never clear").
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).parent / "build" / "cards"
W, H = 1920, 1080
FB = "C:/Windows/Fonts/segoeuib.ttf"
FR = "C:/Windows/Fonts/segoeui.ttf"
BG, PANEL, MUTED, WHITE = "#0b1220", "#111a2e", "#94a3b8", "#ffffff"

ROWS = [  # (pin, colour, to, note)
    ("GND", "#cbd5e1", "blue (−) line of the front breadboard", "ground for everything"),
    ("D25", "#ff6b6b", "220 Ω  →  RGB LED red leg", ""),
    ("D26", "#2fbf71", "220 Ω  →  RGB LED green leg", ""),
    ("D27", "#5b9cff", "220 Ω  →  RGB LED blue leg", ""),
    ("—", "#e2e8f0", "RGB LED longest leg  →  blue (−) line", "common cathode"),
    ("D32", "#ff8a2a", "buzzer +   (3-pin board: S or I/O)", ""),
    ("—", "#cbd5e1", "buzzer −   (3-pin board: GND)  →  blue (−) line", ""),
    ("3V3", "#ffd166", "buzzer board VCC, only if it has one", "plain buzzer: nothing here"),
]


def wiring():
    img = Image.new("RGB", (W, H), BG)
    g = ImageDraw.Draw(img)
    f = lambda s, b=True: ImageFont.truetype(FB if b else FR, s)  # noqa: E731
    g.text((110, 70), "Every connection", font=f(76), fill=WHITE)
    g.text((112, 170), "Episode 12 · phone remote · front breadboard only · no screen", font=f(38, False), fill=MUTED)
    y = 238
    for pin, col, to, note in ROWS:
        g.rounded_rectangle([100, y, 1820, y + 86], radius=20, fill=PANEL)
        g.rounded_rectangle([118, y + 12, 318, y + 74], radius=16, fill=col if pin != "—" else "#1e293b")
        tw = g.textlength(pin, font=f(44))
        g.text((218 - tw / 2, y + 14), pin, font=f(44), fill=BG if pin != "—" else MUTED)
        g.text((350, y + 16), to, font=f(42), fill=WHITE)
        if note:
            nw = g.textlength(note, font=f(32, False))
            g.text((1790 - nw, y + 24), note, font=f(32, False), fill=MUTED)
        y += 94
    g.text((110, 1010), "Pause the video to copy it  ·  full code: lesson folder, link below", font=f(32, False),
           fill="#7fe8de")
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    wiring().save(OUT / "wiring.png")
    print("cards ->", OUT)


if __name__ == "__main__":
    main()
