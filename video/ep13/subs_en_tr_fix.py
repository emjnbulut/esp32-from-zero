"""Clean video/ep13/subs_en/tr.json into written subtitle spelling and EN sentence alignment.

Called standalone or from make_script.py after writing subs_en/tr.json.
"""
import json
from pathlib import Path

FIXES = {
    "s01": "Bu küçük mavi kutuya nefes veriyorum... ve nem yüzde 40'tan 90'a fırlıyor.",
    "s05": "Bu DHT11. Mavi kafesin içinde iki sensör var: biri sıcaklık, biri nem için.",
    "s11": "Bağlantılar, tam yukarıdan. Renkli LED, geçen bölümdeki gibi öndeki breadboard'da kalıyor: 25, 26 ve 27 numaralı pinler.",
    "s12": "DHT11 arkadaki breadboard'a gidiyor. Üç pininin yazılarına bakın: artı 3,3 volta, eksi toprağa, out da 4 numaralı pine.",
    "s16": "Tek bir kural var: DHT11 yavaş konuşur. Ancak yaklaşık 2 saniyede bir cevap verebilir, bu yüzden millis zamanlayıcısı ona 2 saniyede bir soruyor, daha sık değil.",
    "s19": "Renkler basit bir kurala uyuyor: 27'nin üstü sıcak, 18'in altı soğuk, sonra nemli ya da kuru. Sayıları zevkinize göre değiştirin.",
    "s20": "Telefon sayfası on ikinci bölümdeki fikir: kart kendi Wi-Fi ağını açıyor. Ev numarasında, 192.168.4.1'de aynı değerleri görüyorsunuz.",
    "s21": "Sayfadaki tek bir ek satır, sayfanın her 5 saniyede bir kendini yenilemesini sağlıyor, böylece yenileye hiç basmanız gerekmiyor.",
    "s22": "Şimdi nefes verin ve telefonda nemin tırmanışını izleyin: yüzde 40, 60, 90, ışık da mora dönüyor. Bir dakika bekleyin, yavaş yavaş yeniden kuruyor.",
    "s23": "Sık bir sorun: sayfada cevap yok yazıyor ve ışık sönük kalıyor. Çoğu zaman veri kablosu 4 numaralı pinde değildir ya da artı ile eksi yer değiştirmiştir.",
    "s24": "Bir diğeri: sıcaklık biraz yüksek çıkıyor. Kart etrafındaki havayı ısıtıyor, sensörü biraz uzağa koyun. Bir de DHT11 kaba bir sensör: artı eksi 2 derece.",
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
