"""The single source of timing for the weather-station Short (Episode 13), EN or TR (pure Python: runs inside Blender
and in the repo venv). Language: env BREATHE_LANG (en|tr, make.py sets it). Everything is a function of the global
time T (seconds) and the narration's word times (build/<lang>/schedule.json from voice.py):

  shots     [{id, lines, start, end, F0, n}]  (one shot per line, ids from voice.py VIS; frames F0 .. F0+n-1)
  dev(T)    the simulated device: (temperature, OLED humidity, phone-page humidity, breath puff, reload flash)
  tags(T)   part labels, events() sound effects for mix.py

Behaviour = lessons/13-weather-station/code/weather_station/weather_station.ino (same model as video/ep13/b3d/ep13_3d.py):
the sketch reads the DHT11 every 2 s (the OLED card changes only on reads), the phone page reloads every 5 s (it shows
the value of its last reload), comfort(): > 27 HOT, < 18 COLD, > 65 % DAMP, < 30 % DRY, else NICE (face smiles on NICE).

Story: breathe (hook: a breath rolls in, OLED 40 -> 90 %) -> module (DHT11: temperature + humidity tags) -> cage
(cut-away: plate drinks droplets, thermistor glows, pulses run down the yellow wire) -> card (OLED close-up, redraws
every 2 s) -> face (NICE smile vs DAMP flat) -> phone (the page next to the board, reload flash every 5 s) -> dry
(time-lapse x8: humidity drifts down on both screens) -> cta.
"""
import json
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "b3d"))

LANG = os.environ.get("BREATHE_LANG", "en")
FPS = 30
T0 = 23.4          # room temperature in the story (a phone-page temperature state of ep13's phone_screens.TEMPS)
H0 = 45            # normal room humidity
LAPSE = 8.0        # time-lapse factor in the "dry" shot

# spoken words the events sit on, per language: (line, word prefix) or (line, word index)
WORDS = {
    "en": {"breath": ("l01", "breathe"), "temp": ("l02", "temperature"), "hum": ("l02", "humidity"),
           "soak": ("l03", "soaks"), "chip": ("l03", "chip"), "numbers": ("l03", "numbers"),
           "damp": ("l05", "purple"), "nice": ("l05", "Green"), "slow": ("l07", "slowly"),
           "follow": ("l08", "Follow"), "comments": ("l08", "comments")},
    "tr": {"breath": ("l01", "nefes"), "temp": ("l02", "sıcaklığı"), "hum": ("l02", "nemi"),
           "soak": ("l03", "emen"), "chip": ("l03", "çip"), "numbers": ("l03", "sayıya"),
           "damp": ("l05", "nemliyse"), "nice": ("l05", "Rahatsa"), "slow": ("l07", "yavaş"),
           "follow": ("l08", "takip"), "comments": ("l08", "yorumlara")},
}


def smooth(x):
    x = max(0.0, min(1.0, x))
    return x * x * (3 - 2 * x)


def fade(t, t0, t1, ramp=0.25):
    return smooth((t - t0) / ramp) * (1 - smooth((t - t1) / ramp))


def norm(w):
    return re.sub(r"[^\w]", "", w.lower())


def breath_h(t, tb, peak=90.0, base=H0 - 5, rise=2.2, hold=1.5, fall=12.0):
    """humidity at the sensor after a breath at tb (ep13_3d.py): quick rise, short hold, slow drying"""
    if t < tb:
        return base
    u = t - tb
    if u < rise:
        return base + (peak - base) * smooth(u / rise)
    if u < rise + hold:
        return peak
    return base + (peak - base) * math.exp(-(u - rise - hold) / fall)


def read_at(t, period=2.0, phase=0.3):
    """time of the sketch's last read (every 2 s)"""
    return math.floor((t - phase) / period) * period + phase


def comfort(t, h):
    if t > 27:
        return "HOT"
    if t < 18:
        return "COLD"
    if h > 65:
        return "DAMP"
    if h < 30:
        return "DRY"
    return "NICE"


class Story:
    def __init__(self, lang=None):
        self.lang = lang or LANG
        self.B = os.path.join(HERE, "build", self.lang)
        self.sched = json.load(open(os.path.join(self.B, "schedule.json"), encoding="utf-8"))
        self.dur = self.sched["duration"]
        self.L = {ln["id"]: ln for ln in self.sched["lines"]}
        shots = []
        for ln in self.sched["lines"]:
            if shots and shots[-1]["id"] == ln["vis"]:
                shots[-1]["lines"].append(ln["id"])
            else:
                shots.append({"id": ln["vis"], "lines": [ln["id"]], "start": ln["t0"] if shots else 0.0})
        for a, b in zip(shots, shots[1:]):
            a["end"] = b["start"]
        shots[-1]["end"] = self.dur
        for s in shots:
            s["F0"] = round(s["start"] * FPS)
            s["n"] = round(s["end"] * FPS) - s["F0"]
        self.shots = shots
        self.S = {s["id"]: s for s in shots}
        self._plan()

    def nframes(self):
        return round(self.dur * FPS)

    def shot_at(self, T):
        for s in self.shots:
            if T < s["end"]:
                return s
        return self.shots[-1]

    def w(self, lid, word, nth=0):
        """global time of a spoken word in line lid (word = prefix, or an index into the line's words)"""
        if isinstance(word, int):
            return self.L[lid]["words"][word]["t"]
        want, k = norm(word), 0
        for x in self.L[lid]["words"]:
            if norm(x["w"]).startswith(want):
                if k == nth:
                    return x["t"]
                k += 1
        raise KeyError(f"{lid}: word {word!r} #{nth} not found")

    def word(self, name):
        lid, wd = WORDS[self.lang if self.lang in WORDS else "en"][name]
        return self.w(lid, wd)

    # -------------------------------------------------------------- the plan (all global times)
    def _plan(self):
        S = self.S
        self.TB = max(S["breathe"]["start"] + 0.5, self.word("breath") - 0.1)   # the hook's breath
        self.T_SOAK = self.word("soak")
        self.T_CHIP = self.word("chip")
        self.T_NUM = self.word("numbers") - 0.5
        self.T_DAMP = self.word("damp") - 0.2
        self.T_NICE = self.word("nice")
        self.TAP = self.word("follow") + 0.1
        # the phone shot: a breath just before it starts, so both screens show the same slowly falling value
        self.TB_PHONE = S["phone"]["start"] - 3.2
        # the drying time-lapse continues the phone shot's curve: its clock starts where the phone shot stopped
        self.C_DRY0 = S["phone"]["end"] - self.TB_PHONE

    # -------------------------------------------------------------- the simulated device
    def clock(self, T):
        """the curve clock (seconds after the phone shot's breath); runs x8 in the dry shot"""
        sid = self.shot_at(T)["id"]
        if sid == "dry":
            return self.C_DRY0 + (T - self.S["dry"]["start"]) * LAPSE
        return T - self.TB_PHONE

    def dev(self, T):
        """dict: temp, oled (humidity on the OLED: last 2 s read), page (phone page: last 5 s reload), reload (0..1),
        breath ((u, strength) or None), fresh (seconds since the OLED last redrew)"""
        sid = self.shot_at(T)["id"]
        sh = self.S[sid]
        d = {"temp": T0, "breath": None, "reload": 0.0}
        if sid == "breathe":
            d["oled"] = breath_h(read_at(T), self.TB)
            d["breath"] = ((T - self.TB) / 1.6, 1.0)
            d["fresh"] = T - read_at(T)
            d["page"] = d["oled"]
        elif sid in ("module", "cage"):
            d["oled"], d["page"] = H0, H0
            d["fresh"] = T - read_at(T)
            if sid == "cage":
                d["breath"] = ((T - (self.T_SOAK - 0.6)) / 1.8, 0.6)
        elif sid == "card":   # every read changes a digit, so the redraw is visible: 45/23.4 -> 46/23.6 -> 47/23.4 ...
            n = int((read_at(T, phase=sh["start"]) - sh["start"]) / 2.0 + 1e-6)
            d["oled"] = H0 + n % 3
            d["temp"] = (23.4, 23.6)[n % 2]
            d["fresh"] = T - read_at(T, phase=sh["start"])
            d["page"] = d["oled"]
        elif sid == "face":
            d["oled"] = 72 if T >= self.T_DAMP else H0
            d["breath"] = ((T - (self.T_DAMP - 1.2)) / 1.6, 1.0) if T < self.T_DAMP + 0.6 else None
            d["fresh"] = T - self.T_DAMP if T >= self.T_DAMP else 9.0
            d["page"] = d["oled"]
        else:   # phone, dry, cta
            if sid == "cta":
                d["oled"], d["page"] = H0 + 2, H0 + 2
                d["fresh"] = 9.0
            else:
                c = self.clock(T)
                d["oled"] = breath_h(read_at(c), 0.0)
                tr = math.floor((c - 0.2) / 5.0) * 5.0 + 0.2
                d["page"] = round(breath_h(read_at(tr), 0.0))
                d["reload"] = 1.0 if 0 <= c - tr < 0.35 * (LAPSE if sid == "dry" else 1.0) else 0.0
                d["fresh"] = (c - read_at(c)) / (LAPSE if sid == "dry" else 1.0)
        d["oled"] = max(38, min(92, round(d["oled"])))
        d["page"] = max(38, min(92, round(d["page"])))
        return d

    def tags(self, T):
        sid = self.shot_at(T)["id"]
        out = {}
        if sid == "module":
            end = self.S["module"]["end"]
            lab = {"en": {"temp": "temperature", "hum": "humidity"}, "tr": {"temp": "sıcaklık", "hum": "nem"}}[self.lang if self.lang in ("en", "tr") else "en"]
            out["temp"] = (fade(T, self.word("temp") - 0.05, end - 0.1, 0.2), lab["temp"])
            out["hum"] = (fade(T, self.word("hum") - 0.05, end - 0.1, 0.2), lab["hum"])
        return out

    # -------------------------------------------------------------- sound
    def events(self):
        S = self.S
        ev = [(self.TB, "whoosh", None), (self.T_DAMP - 1.2, "whoosh", None),
              (self.word("temp"), "pop", None), (self.word("hum"), "pop", None),
              (self.T_SOAK, "pop", None), (self.T_CHIP, "pop", None), (self.T_DAMP, "pop", None),
              (self.T_NICE, "pop", None), (S["cta"]["start"], "pop", None),
              (self.TAP, "tap", None), (self.TAP + 0.15, "ding", None)]
        # the OLED redraws (tiny tick) in the card shot, the page reloads in the phone shot
        sh = S["card"]
        t = sh["start"] + 2.0
        while t < sh["end"] - 0.3:
            ev.append((t, "key", None))
            t += 2.0
        sh = S["phone"]
        for t in [sh["start"] + x for x in (0.4, 2.4, 4.4, 6.4)]:
            pass
        return sorted(ev, key=lambda e: e[0])


if __name__ == "__main__":
    s = Story()
    for sh in s.shots:
        print(f"{sh['id']:<10} {sh['start']:6.2f}-{sh['end']:6.2f}  frames {sh['F0']:5d}+{sh['n']}")
    print(f"{s.lang}: dur {s.dur}  breath {s.TB:.2f} soak {s.T_SOAK:.2f} chip {s.T_CHIP:.2f} damp {s.T_DAMP:.2f} tap {s.TAP:.2f}")
