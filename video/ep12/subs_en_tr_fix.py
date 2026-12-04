"""Clean video/ep12/subs_en/tr.json into written subtitle spelling.

Called standalone or from make_script.py after writing subs_en/tr.json.
"""
import json
from pathlib import Path

FIXES = {
    "s05": "ESP32'nin içinde Wi-Fi var. Anteni de burada, karttaki şu zikzak çizgi.",
    "s07": "Telefonunuz bu ağa herhangi bir Wi-Fi gibi bağlanıyor. İçeride kartın adresi hep aynı: 192.168.4.1.",
    "s15": "İşte tam yukarıdan. Bugün sadece öndeki breadboard'u kullanıyoruz.",
    "s15d": "Her renk bacağına, ortadaki boşluğun üstünden 220 ohm'luk bir direnç. Sonra üç kablo: 25'ten kırmızı, 26'dan yeşil, 27'den mavi.",
    "s15e": "Buzzer: artı bacağına 32 numaralı pinden bir kablo, eksi bacağı mavi çizgiye. Buzzer küçük bir kartın üstünde mi? Yazılarına bakın: S yazan pin 32'ye, GND mavi çizgiye.",
    "s19": "Kırmızıya dokunun: mesaj havadan gidiyor, renk değişiyor, sayfa sayıyor.",
    "s22": "Bir de şifre en az 8 karakter olmalı, yoksa ağ hiç görünmüyor.",
}


def fix(path: Path | None = None) -> None:
    target = path or (Path(__file__).parent / "subs_en" / "tr.json")
    data = json.loads(target.read_text(encoding="utf-8"))
    segs = data["segments"]
    for sid, text in FIXES.items():
        if sid not in segs:
            raise KeyError(f"Unknown segment id in FIXES: {sid}")
        segs[sid] = text
    target.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    fix()
