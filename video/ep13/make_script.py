"""Source of video/ep13/script.json (and dub/tr.json). Usage: python video/ep13/make_script.py

DRAFT (2 Dec 2026, not reviewed by the creator). Curriculum v7 draft Ep 13: "I Built a Weather Station You Can Check
from Your Phone". New: the DHT11 (temperature + humidity on one data wire), the first library the viewer installs,
read every 2 s with millis(), isnan() = the sensor didn't answer. Circuit: OLED 21/22 (Ep 10) + DHT11 module on GPIO 4.
Phone page = Ep 12 softAP idea + <meta refresh>. Sketch: lessons/13-weather-station.
Rules as Ep 10-14 v2 (>= half 3D, MC for the few code lines, readable full-code pages at the end, no "subscribe" in
narration, comments question at the end).
Analogies: NEW library = phrase book (registry row added 2 Dec); softAP + house number reused from Ep 12 (same words).
v3 (4 Dec 2026, creator: the kit's OLED came unsoldered and broke; wiring was never readable): NO OLED. The color LED
(Ep 6, GPIO 25/26/27) shows the comfort (green NICE, red HOT, blue COLD, purple DAMP, yellow DRY, off = no answer),
the numbers are on the phone page + Serial Monitor. Wiring from straight above (b3d:wire_top) + a card (img:wiring);
kit note: straight module pins go into the breadboard, otherwise the kit's female-to-male wires.
Cold open "real": "C0" = the creator's phone clip footage/ep13/C0.mp4 when it exists (video/b3d/assemble.py).
"""
import json
from pathlib import Path

S = []


def s(id, vis, text, tr, dub=None, sub=None, **kw):
    d = {"id": id, "vis": vis, "text": text}
    if sub:
        d["sub"] = sub
    d["tr"] = tr
    d["dub"] = dub or tr
    d.update(kw)
    S.append(d)


# ---- cold open
s("s01", "b3d:open_breathe", "I breathe on this little blue box... and the humidity jumps from forty to ninety percent.",
  "Bu küçük mavi kutuya nefes veriyorum... ve nem yüzde kırktan doksana fırlıyor.")
s("s02", "b3d:open_phone", "My phone shows the same numbers, and they update by themselves. No app, no router.",
  "Telefonum da aynı sayıları gösteriyor, üstelik kendiliğinden güncelleniyor. Uygulama yok, modem yok.")
s("s03", "b3d:open_orbit", "One cheap sensor, one data wire, and three lines of code that do the real work.",
  "Ucuz bir sensör, tek bir veri kablosu ve asıl işi yapan üç satır kod.")
s("s04", "b3d:open_title", "Today we build a weather station for your room. The color LED is from episode six, the "
  "phone page from episode twelve.",
  "Bugün odanız için bir hava istasyonu yapıyoruz. Renkli LED altıncı bölümden, telefon sayfası on ikinci bölümden.")

# ---- the DHT11
s("s05", "b3d:dht_cage", "This is the DHT eleven. Inside the blue cage there are two sensors: one for temperature, "
  "one for humidity.",
  "Bu DHT on bir. Mavi kafesin içinde iki sensör var: biri sıcaklık, biri nem için.",
  "Bu de ha te on bir. Mavi kafesin içinde iki sensör var: biri sıcaklık, biri nem için.")
s("s06", "b3d:dht_humid", "The humidity part is a small plate that soaks up water from the air. Wetter air, more "
  "water in the plate, and its electrical value changes.",
  "Nem kısmı, havadaki suyu emen küçük bir plaka. Hava ne kadar nemliyse plakada o kadar su olur ve elektriksel "
  "değeri değişir.")
s("s07", "b3d:dht_therm", "The temperature part is a tiny thermistor: a resistor whose value changes with heat.",
  "Sıcaklık kısmı minicik bir termistör: değeri ısıyla değişen bir direnç.")
s("s08", "b3d:dht_pulses", "A little chip inside measures both, and sends them down one wire as a fast row of short "
  "and long pulses.",
  "İçerideki küçük bir çip ikisini de ölçüyor ve tek bir kablodan hızlı bir kısa uzun darbe dizisi olarak "
  "gönderiyor.")

# ---- the library
s("s09", "mc:library_phrasebook", "Decoding those pulses by hand is hard. So we use a library: a phrase book someone "
  "else wrote. The sensor speaks in pulses, the library turns them into numbers. The difference: the phrase book's "
  "code is copied into your sketch when you upload.",
  "O darbeleri elle çözmek zor. Bu yüzden bir kütüphane kullanıyoruz: başkasının yazdığı bir konuşma kılavuzu. "
  "Sensör darbelerle konuşuyor, kütüphane bunları sayıya çeviriyor. Farkı şu: kılavuzun kodu, yüklerken sizin "
  "programınıza kopyalanıyor.")
s("s10", "mc:ide_library", "In the Arduino IDE, open the library manager, search DHT sensor library, and install the "
  "one by Adafruit. When it asks about Unified Sensor, say install all.",
  "Arduino IDE'de kütüphane yöneticisini açın, DHT sensor library yazın ve Adafruit'in olanı kurun. Unified "
  "Sensor'ı sorarsa hepsini kur deyin.",
  "Arduino IDE'de kütüphane yöneticisini açın, de ha te sensör laybrıri yazın ve Adafruit'in olanı kurun. "
  "Yunifayd sensörü sorarsa hepsini kur deyin.")

# ---- wiring
s("s11", "b3d:wire_top", "Here's the wiring from straight above. The color LED stays on the front breadboard, "
  "exactly like last episode: pins twenty-five, twenty-six and twenty-seven.",
  "İşte bağlantılar, tam yukarıdan. Renkli LED, geçen bölümdeki gibi öndeki breadboard'da kalıyor: yirmi beş, "
  "yirmi altı ve yirmi yedi numaralı pinler.",
  "İşte bağlantılar, tam yukarıdan. Renkli LED, geçen bölümdeki gibi öndeki breadbordda kalıyor: yirmi beş, "
  "yirmi altı ve yirmi yedi numaralı pinler.")
s("s12", "b3d:wire_top", "The DHT eleven goes on the back breadboard. Read the labels on its three pins: plus to "
  "three point three volts, minus to ground, and out to pin four.",
  "DHT on bir arkadaki breadboard'a gidiyor. Üç pininin yazılarına bakın: artı üç virgül üç volta, eksi toprağa, "
  "out da dört numaralı pine.",
  "De ha te on bir arkadaki breadborda gidiyor. Üç pininin yazılarına bakın: artı üç virgül üç volta, eksi "
  "toprağa, aut da dört numaralı pine.")
s("s12b", "b3d:wire_top", "Straight pins? Push it right in. Bent or short pins? Use three female-to-male wires from "
  "the kit.",
  "Pinleri düz mü? Doğrudan takın. Eğri ya da kısa mı? Setteki üç dişi-erkek kabloyu kullanın.")
s("s13", "b3d:wire_board", "The little resistor the data line needs is already on the module, so three wires are all "
  "it takes.",
  "Veri hattının ihtiyaç duyduğu küçük direnç modülün üstünde zaten var, yani üç kablo yetiyor.")
s("s13b", "img:wiring", "Building along? Pause here: these are all the connections.",
  "Birlikte mi kuruyorsunuz? Burada durdurun: bütün bağlantılar bunlar.", pad=5.0)

# ---- code
s("s14", "mc:code_create", "In code, one line creates the sensor: which pin, and which model. In setup, DHT dot begin "
  "wakes it up.",
  "Kodda tek satır sensörü oluşturuyor: hangi pin, hangi model. Setup'ta dht.begin onu uyandırıyor.",
  "Kodda tek satır sensörü oluşturuyor: hangi pin, hangi model. Setap'ta de ha te nokta bigin onu uyandırıyor.")
s("s15", "mc:code_read", "Then the three lines that matter: read temperature, read humidity, and print them.",
  "Sonra işin özü olan üç satır: sıcaklığı oku, nemi oku ve yazdır.", pad=0.5)
s("s16", "mc:code_timer", "One rule: the DHT eleven is a slow talker. It can only answer about once every two "
  "seconds, so a millis timer asks it every two seconds, not faster.",
  "Tek bir kural var: DHT on bir yavaş konuşur. Ancak yaklaşık iki saniyede bir cevap verebilir, bu yüzden millis "
  "zamanlayıcısı ona iki saniyede bir soruyor, daha sık değil.",
  "Tek bir kural var: de ha te on bir yavaş konuşur. Ancak yaklaşık iki saniyede bir cevap verebilir, bu yüzden "
  "milis zamanlayıcısı ona iki saniyede bir soruyor, daha sık değil.")
s("s17", "mc:code_isnan", "Sometimes it doesn't answer at all. Then the value is not a number, and is N A N checks "
  "exactly that. We show no answer, instead of a wrong temperature.",
  "Bazen hiç cevap vermez. O zaman değer bir sayı değildir ve isnan tam olarak bunu kontrol eder. Yanlış bir "
  "sıcaklık yerine cevap yok yazıyoruz.",
  "Bazen hiç cevap vermez. O zaman değer bir sayı değildir ve iz nan tam olarak bunu kontrol eder. Yanlış bir "
  "sıcaklık yerine cevap yok yazıyoruz.")

# ---- comfort light (v3: the color LED instead of the OLED card)
s("s18", "b3d:led_comfort", "The color LED tells you how the room feels at a glance: green is nice, red is hot, "
  "blue is cold, purple is damp, and yellow is dry.",
  "Renkli LED odanın nasıl olduğunu bir bakışta söylüyor: yeşil rahat, kırmızı sıcak, mavi soğuk, mor nemli, "
  "sarı da kuru.")
s("s19", "mc:code_comfort", "The colors follow a simple rule: above twenty seven is hot, below eighteen is cold, then "
  "damp or dry. Change the numbers to your taste.",
  "Renkler basit bir kurala uyuyor: yirmi yedinin üstü sıcak, on sekizin altı soğuk, sonra nemli ya da kuru. "
  "Sayıları zevkinize göre değiştirin.")

# ---- phone page
s("s20", "b3d:phone_side", "The phone page is the episode twelve idea: the board opens its own Wi-Fi. At its house "
  "number, one nine two dot one six eight dot four dot one, you see the same values.",
  "Telefon sayfası on ikinci bölümdeki fikir: kart kendi Wi-Fi ağını açıyor ve ev numarasında, yüz doksan iki nokta "
  "yüz altmış sekiz nokta dört nokta birde aynı değerleri görüyorsunuz.",
  "Telefon sayfası on ikinci bölümdeki fikir: kart kendi vay fay ağını açıyor ve ev numarasında, yüz doksan iki "
  "nokta yüz altmış sekiz nokta dört nokta birde aynı değerleri görüyorsunuz.")
s("s21", "mc:code_refresh", "One extra line in the page makes it reload itself every five seconds, so you never tap "
  "refresh.",
  "Sayfadaki tek bir ek satır, sayfanın her beş saniyede bir kendini yenilemesini sağlıyor. Yenileye hiç basmanız "
  "gerekmiyor.")

# ---- test
s("s22", "b3d:breathe_test", "Now breathe on it, and watch the humidity climb on the phone: forty, sixty, ninety "
  "percent, and the light turns purple. Give it a minute, and it slowly dries back down.",
  "Şimdi nefes verin ve telefonda nemin tırmanışını izleyin: yüzde kırk, altmış, doksan, ışık da mora dönüyor. "
  "Bir dakika bekleyin, yavaş yavaş yeniden kuruyor.")

# ---- common problems
s("s23", "b3d:trouble_nan", "A common problem: the page says no answer, and the light stays off. Most of the time the "
  "data wire is not on pin four, or plus and minus are swapped.",
  "Sık bir sorun: sayfada cevap yok yazıyor ve ışık sönük kalıyor. Çoğu zaman veri kablosu dört numaralı pinde "
  "değildir ya da artı ile eksi yer değiştirmiştir.")
s("s24", "b3d:trouble_heat", "Another one: the temperature reads a bit high. The board warms the air around it, so "
  "give the sensor a little distance. And the DHT eleven is a rough sensor: give or take two degrees.",
  "Bir diğeri: sıcaklık biraz yüksek çıkıyor. Kart etrafındaki havayı ısıtıyor, sensörü biraz uzağa koyun. Bir de "
  "DHT on bir kaba bir sensör: artı eksi iki derece.",
  "Bir diğeri: sıcaklık biraz yüksek çıkıyor. Kart etrafındaki havayı ısıtıyor, sensörü biraz uzağa koyun. Bir de "
  "de ha te on bir kaba bir sensör: artı eksi iki derece.")

# ---- challenge + outro
s("s25", "b3d:challenge", "Your turn: remember the highest and the lowest temperature since power-on, and show them "
  "on the phone page.",
  "Sıra sizde: kart açıldığından beri en yüksek ve en düşük sıcaklığı hatırlayın ve telefon sayfasında gösterin.")
s("s26", "mc:code_full", "The full code and the solution are in the lesson folder, linked below. What's the humidity "
  "in your room right now? Tell me in the comments.",
  "Tam kod ve çözüm aşağıdaki bağlantıdaki ders klasöründe. Şu an odanızda nem kaç? Yorumlarda yazın.")
s("s27", "b3d:outro", "Next time, we turn bananas into a piano. See you there.",
  "Bir dahaki sefere muzları piyanoya çeviriyoruz. Orada görüşürüz.", pad=0.8)

# v3: the creator's real clip replaces the 3D cold open when footage/ep13/C0.mp4 exists
for _d in S:
    if _d["id"] in ("s01", "s02", "s03"):
        _d["real"] = "C0"

# Full code must stay readable (creator 2026-11-25): pages after the narration, about 4 s per 24-line page.
# weather_station.ino v3 is ~120 lines -> 5 pages -> 20 s (+ margin).
for _d in S:
    if _d["id"] == "s26":
        _d["pad"] = 22.0

TR_FULL = {_d["id"]: _d["tr"] for _d in S}  # full TR subtitle (follows the English audio)

# TR dub lines shortened to fit the English slots after the narrated fit report (4 Dec 2026, as Ep 12)
TR_FIT = {
    "s02": "Telefon da aynı sayıları kendisi gösteriyor. Uygulama yok, modem yok.",
    "s04": "Bugün odanıza bir hava istasyonu yapıyoruz. LED altıncı, sayfa on ikinci bölümden.",
    "s09": "O darbeleri elle çözmek zor. Bu yüzden kütüphane kullanıyoruz: başkasının yazdığı bir konuşma kılavuzu. "
           "Sensör darbelerle konuşuyor, kütüphane sayıya çeviriyor. Farkı: kılavuzun kodu yüklerken programınıza "
           "kopyalanıyor.",
    "s16": "Tek kural: de ha te on bir yavaş konuşur. Milis zamanlayıcısı ona iki saniyede bir soruyor, daha sık değil.",
    "s19": "Basit bir kural: yirmi yedi üstü sıcak, on sekiz altı soğuk, sonra nemli ya da kuru. Sayılar size kalmış.",
    "s21": "Fazladan bir satır, sayfayı beş saniyede bir yeniliyor. Hiç dokunmanız gerekmiyor.",
    "s22": "Nefes verin: nem kırk, altmış, doksana çıkıyor, ışık mora dönüyor. Bir dakikada yavaşça kuruyor.",
    "s25": "Sıra sizde: açılıştan beri en yüksek ve en düşük sıcaklığı telefon sayfasında gösterin.",
    "s24": "Bir diğeri: sıcaklık biraz yüksek çıkıyor. Kart çevresini ısıtıyor, sensörü biraz uzağa koyun. De ha te on "
           "bir çok hassas değil: artı eksi iki derece.",
    # 4 Dec Whisper scan: "tek satır" was heard as one word
    "s14": "Kodda tek bir satır sensörü oluşturuyor: hangi pin, hangi model. Setap'ta de ha te nokta bigin onu uyandırıyor.",
}
for _d in S:
    if _d["id"] in TR_FIT:
        _d["tr"] = _d["dub"] = TR_FIT[_d["id"]]

SCRIPT = {
    "subs_follow": "en",  # creator 2 Dec 2026: every subtitle language follows the ENGLISH audio (subs_en/)
    "episode": "ep13",
    "title": "I Built a Weather Station You Can Check from Your Phone (ESP32 + DHT11)",
    "version": 3,
    "draft": True,
    "lead_in": 0.8,
    "sting_after": "s03",
    "scene_gap": 0.7,
    "dub_stretch": False,
    "segments": S,
}

if __name__ == "__main__":
    here = Path(__file__).parent
    (here / "script.json").write_text(json.dumps(SCRIPT, ensure_ascii=False, indent=1), encoding="utf-8")
    (here / "subs_en").mkdir(exist_ok=True)
    (here / "subs_en" / "tr.json").write_text(json.dumps({"lang": "tr", "segments": TR_FULL}, ensure_ascii=False, indent=1), encoding="utf-8")
    import importlib.util as _ilu  # written subtitle spelling (digits, IP, 3,3 V): subs_en_tr_fix.py
    _sp = _ilu.spec_from_file_location("subs_en_tr_fix", here / "subs_en_tr_fix.py")
    _fx = _ilu.module_from_spec(_sp)
    _sp.loader.exec_module(_fx)
    _fx.fix()
    (here / "dub").mkdir(exist_ok=True)
    tr = {"lang": "tr", "segments": {d["id"]: d["dub"] for d in S}}
    (here / "dub" / "tr.json").write_text(json.dumps(tr, ensure_ascii=False, indent=1), encoding="utf-8")
    words = sum(len(d["text"].split()) for d in S)
    b3d = sum(len(d["text"].split()) for d in S if d["vis"].startswith("b3d"))
    print(f"{len(S)} segments, {words} words (~{words / 140:.1f} min at 140 wpm), 3D share by words {b3d / words:.0%}")
