"""Clean uno/video/ep01/subs_en/tr.json into written subtitle spelling.

Called standalone or from make_script.py after writing subs_en/tr.json.
"""
import json
from pathlib import Path

FIXES = {
    "s08": "Üçüncüsü, bir bilgisayar: Windows 10 ya da daha yenisi, macOS Catalina ya da daha yenisi olan bir Mac, veya Linux. Hepsi 64 bit.",
    "s10": "arduino.cc/software adresine gidin ve sisteminiz için en yeni Arduino IDE 2'yi indirin.",
    "s24": "setup'ın içinde pinMode, 13 numaralı pini çıkış yapar; böylece kart o pinden elektrik verebilir. 13 numaralı pin, kartın üstünde L yazan küçük bir LED'e bağlı.",
    "s25": "loop kısmında dört adım var. Önce digitalWrite ile HIGH küçük LED'i yakar. Sonra delay 1000, bir saniye bekler. LOW onu söndürür ve bir saniye daha geçer. delay sırasında kart başka hiçbir şey yapmaz.",
    "s30": "Şimdi sadece sayıları değiştirerek onu size özel yapalım. 100 milisaniye yanık, 150 sönük, yine 100 yanık, sonra 650 dinlenme.",
    "s34": "Çünkü HIGH'tan sonra delay 1000 geliyor ve o bir saniye boyunca başka hiçbir şey çalışmıyor.",
    "s35": "Bir şey daha: kart size cevap verebilir. Serial.begin 9600, bilgisayarınızla belli bir hızda bir konuşma başlatır.",
    "s36": "Serial.println bir satır yazı gönderir. loop'ta saniyeleri sayıyor ve her seferinde sayıyı gönderiyoruz.",
    "s37": "Yükleyin, sonra sağ üstteki Serial Monitor düğmesine tıklayın. Altta hızı 9600 yapın, koddaki sayının aynısı.",
    "s38": "Ve kart diyor ki: Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    "s41": "İki: not in sync, yani senkron değil diyen bir hata. Tools menüsünden kartı ve portu kontrol edin. Portu kullanan diğer programları kapatın, reset düğmesine basın ve 0 ile 1 numaralı pinlere bağlı ne varsa çıkarın. Yükleme o iki pinden geçiyor.",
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
