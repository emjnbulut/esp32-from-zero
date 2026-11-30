"""Source of uno/video/ep02/script.json (and dub/tr.json). Usage: python uno/video/ep02/make_script.py

DRAFT v1 (30 Nov 2026, written overnight, NOT reviewed by the creator; Ep1 script not approved yet either).
Arduino Made Simple #2 - "I Built a Car Parking Sensor with Arduino (HC-SR04, Beeps Faster as You Get Close)".
Facts: uno/research/SOURCES_EP2.md (ElecFreaks + Handson HC-SR04 datasheets, Arduino reference pulseIn/tone/millis,
Blink 220 ohm rule). Sketches: uno/lessons/02-parking-sensor (Step1Distance, ParkingSensor) - all PASS in uno/sim.
Wiring (sketch constants): HC-SR04 VCC 5V, GND, TRIG 9, ECHO 10; passive buzzer + to pin 8, - to GND;
LEDs via 220 ohm: green 4, yellow 3, red 2. Same rules as ep01 (no dead time before 0:30, one chapter per step,
everyday example -> objective meaning -> limit, PRIMM predictions, one common mistake, explain in own words).
Standalone episode: no "last episode" recall in the opening (growth rule); the setup video is linked in the description.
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


# ---- cold open (result first)
s("s01", "b3d:cold_car", "A toy car rolls toward the wall, and the beeps get faster and faster.",
  "Oyuncak bir araba duvara doğru ilerliyor ve bipler gittikçe hızlanıyor.", music="results", scene="cold")
s("s02", "b3d:cold_red", "And when it's too close, one long warning sound and a red light. Exactly like a real car.",
  "Ve çok yaklaşınca uzun bir uyarı sesi ve kırmızı ışık. Tıpkı gerçek bir arabadaki gibi.", music="results", scene="cold")
s("s03", "b3d:cold_title", "Today we build this parking sensor, with one sensor, one buzzer and three lights.",
  "Bugün bu park sensörünü yapıyoruz: bir sensör, bir buzzer ve üç ışıkla.",
  "Bugün bu park sensörünü yapıyoruz: bir sensör, bir bazır ve üç ışıkla.", music="results", scene="cold")

# ---- chapter: how it measures distance
s("s04", "b3d:hc_intro", "This is the HC-SR04, the ultrasonic sensor from almost every starter kit. Those two silver "
  "eyes are not cameras. One is a tiny speaker, the other a tiny microphone.",
  "Bu HC-SR04, neredeyse her başlangıç setinde olan ultrasonik sensör. O iki gümüş göz kamera değil. Biri minik bir "
  "hoparlör, diğeri minik bir mikrofon.",
  "Bu Ha Ce Es Ar sıfır dört, neredeyse her başlangıç setinde olan ultrasonik sensör. O iki gümüş göz kamera değil. "
  "Biri minik bir hoparlör, diğeri minik bir mikrofon.", chapter="How it measures distance",
  sub="This is the HC-SR04, the ultrasonic sensor from almost every starter kit. Those two silver eyes are not "
  "cameras. One is a tiny speaker, the other a tiny microphone.")
s("s05", "b3d:hc_echo", "Think of shouting in a canyon and counting until the echo comes back. The longer you wait, "
  "the farther the wall.",
  "Bir vadide bağırıp yankı geri gelene kadar saydığınızı düşünün. Ne kadar uzun beklerseniz, duvar o kadar uzaktır.")
s("s06", "b3d:hc_burst", "Technically: the sensor sends eight quick pulses of sound at forty kilohertz, far too high "
  "for us to hear. Then it times how long the echo takes.",
  "Teknik olarak: sensör kırk kilohertzlik sekiz kısa ses darbesi gönderir; bu, bizim duyamayacağımız kadar yüksek bir "
  "ses. Sonra yankının ne kadar sürede döndüğünü ölçer.")
s("s07", "mc:formula", "The board measures that time in microseconds. Divide it by fifty-eight, and you get "
  "centimeters. The sound goes there and back, and fifty-eight already takes care of that.",
  "Kart bu süreyi mikrosaniye cinsinden ölçer. Elli sekize bölerseniz santimetreyi bulursunuz. Ses gidip geri geliyor; "
  "elli sekiz bunu zaten hesaba katıyor.")
s("s08", "mc:limit", "The difference from a canyon: this sensor only looks straight ahead, in a narrow cone of about "
  "fifteen degrees, from two centimeters up to four meters.",
  "Vadiden farkı şu: bu sensör sadece düz önüne, yaklaşık on beş derecelik dar bir koni içinde bakar; iki santimetreden "
  "dört metreye kadar.")

# ---- chapter: wiring
s("s09", "b3d:wire_hc", "Let's wire it. The sensor has four pins. V C C goes to five volts, G N D to ground, trig to "
  "pin nine, and echo to pin ten.",
  "Hadi bağlayalım. Sensörün dört pini var. VCC beş volta, GND toprağa, trig dokuz numaralı pine, echo da on numaralı "
  "pine.", chapter="Wiring",
  sub="Let's wire it. The sensor has four pins. VCC goes to 5 V, GND to ground, trig to pin 9, and echo to pin 10.")
s("s10", "b3d:wire_buzzer", "The buzzer's plus leg goes to pin eight, the other leg to ground.",
  "Buzzer'ın artı bacağı sekiz numaralı pine, diğer bacağı toprağa.",
  "Bazırın artı bacağı sekiz numaralı pine, diğer bacağı toprağa.")
s("s11", "b3d:wire_leds", "And three LEDs, each through a two hundred twenty ohm resistor: green on pin four, yellow "
  "on three, red on two. The long leg points toward the pin.",
  "Ve üç LED, her biri iki yüz yirmi ohmluk bir dirençle: yeşil dört numaralı pine, sarı üçe, kırmızı ikiye. Uzun bacak "
  "pine doğru bakıyor.")

# ---- chapter: step 1, just the distance
s("s12", "ide:step1_code", "First, just the distance. Pulse trig high for ten microseconds, and the sensor starts a "
  "measurement.",
  "Önce sadece mesafe. trig'i on mikrosaniye HIGH yapın, sensör ölçüme başlar.", chapter="Step 1: read the distance")
s("s13", "ide:step1_pulsein", "Then pulseIn waits for echo to go high and returns how long it stayed high, in "
  "microseconds. If nothing comes back within thirty milliseconds, it returns zero.",
  "Sonra pulseIn, echo'nun HIGH olmasını bekler ve ne kadar HIGH kaldığını mikrosaniye olarak döndürür. Otuz milisaniye "
  "içinde bir şey dönmezse sıfır döndürür.")
s("s14", "mc:predict", "Quick question: you hold your hand twenty centimeters away. What number will the Serial "
  "Monitor show? Pause and guess.",
  "Küçük bir soru: elinizi yirmi santimetre uzakta tutuyorsunuz. Serial Monitor hangi sayıyı gösterir? Durdurun ve "
  "tahmin edin.", pad=3.0)
s("s15", "ide:step1_monitor", "About twenty, of course. Move your hand, and the number follows it, five times a second.",
  "Tabii ki yaklaşık yirmi. Elinizi oynatın, sayı onu takip ediyor, saniyede beş kez.")

# ---- chapter: lights and beeps
s("s16", "mc:zones", "Now the real sensor. Split the distance into three zones, like the colors on a traffic light. "
  "Farther than fifty centimeters: green, silence.",
  "Şimdi gerçek sensör. Mesafeyi bir trafik ışığındaki renkler gibi üç bölgeye ayırın. Elli santimetreden uzak: yeşil, "
  "sessizlik.", chapter="Lights and beeps")
s("s17", "mc:zones2", "Between fifty and twenty: yellow, and beeps that speed up as you get closer. Closer than "
  "twenty: red, and one long sound.",
  "Elli ile yirmi arası: sarı ve yaklaştıkça hızlanan bipler. Yirmiden yakın: kırmızı ve tek uzun ses.")
s("s18", "ide:map_code", "One line turns distance into rhythm. map takes fifty centimeters to a beep every six "
  "hundred milliseconds, and twenty centimeters to one every hundred and fifty.",
  "Mesafeyi ritme tek satır çeviriyor. map, elli santimetreyi altı yüz milisaniyede bir bipe, yirmi santimetreyi yüz elli "
  "milisaniyede bir bipe dönüştürür.", pad=0.9)
s("s19", "ide:tone_code", "The beep itself is tone: it sends a sound wave of one thousand hertz to the buzzer, until "
  "noTone stops it.",
  "Bipin kendisi tone: buzzer'a bin hertzlik bir ses dalgası gönderir, ta ki noTone onu durdurana kadar.",
  "Bipin kendisi tone: bazıra bin hertzlik bir ses dalgası gönderir, ta ki no tone onu durdurana kadar.")
s("s20", "ide:millis_code", "And here's the trick: we don't use delay for the rhythm. With delay, the board would "
  "freeze between beeps and stop measuring.",
  "İşin püf noktası şu: ritim için delay kullanmıyoruz. delay ile kart bipler arasında donar ve ölçmeyi bırakırdı.", pad=0.9)
s("s21", "ide:millis_code2", "Instead, we check the clock with millis, like glancing at your watch while cooking: "
  "is it time for the next beep yet? If not, measure again.",
  "Onun yerine millis ile saate bakıyoruz; yemek yaparken saatinize göz atmak gibi: bir sonraki bip zamanı geldi mi? "
  "Gelmediyse yeniden ölç.")

# ---- chapter: the test
s("s22", "b3d:test_far", "Let's test it. The car starts far away: green, and quiet.",
  "Hadi test edelim. Araba uzaktan başlıyor: yeşil ve sessiz.", chapter="The test")
s("s23", "b3d:test_mid", "Closer: yellow, and the beeps start, slow at first, then faster and faster.",
  "Yaklaşıyor: sarı ve bipler başlıyor; önce yavaş, sonra gittikçe hızlı.")
s("s24", "b3d:test_close", "And at twenty centimeters: red, and the long tone. Stop!",
  "Ve yirmi santimetrede: kırmızı ve uzun ses. Dur!")

# ---- chapter: common mistakes
s("s25", "mc:mistake_soft", "A common surprise: point it at a pillow or a sweater, and it may not see it at all. "
  "Soft things swallow the sound instead of sending it back.",
  "Sık yaşanan bir sürpriz: bir yastığa ya da kazağa doğrultun, onu hiç görmeyebilir. Yumuşak şeyler sesi geri "
  "sektirmek yerine yutar.", chapter="Common mistakes")
s("s26", "mc:mistake_buzzer", "And if your buzzer only clicks or plays one fixed beep, you may have the active one. "
  "Ours is passive: it plays whatever note tone sends it.",
  "Buzzer'ınız sadece tık sesi çıkarıyorsa ya da hep aynı bipi çalıyorsa, elinizdeki aktif buzzer olabilir. Bizimki "
  "pasif: tone ona hangi notayı gönderirse onu çalar.",
  "Bazırınız sadece tık sesi çıkarıyorsa ya da hep aynı bipi çalıyorsa, elinizdeki aktif bazır olabilir. Bizimki pasif: "
  "tone ona hangi notayı gönderirse onu çalar.")
s("s27", "mc:explain", "Pause and say it in your own words: why can't we use delay to make the beep rhythm?",
  "Durdurun ve kendi cümlelerinizle söyleyin: bip ritmi için neden delay kullanamıyoruz?", pad=3.0)
s("s28", "mc:explain_answer", "Because during a delay the board does nothing else, so it would stop measuring "
  "distance, and the beeps would lag behind the car.",
  "Çünkü delay sırasında kart başka hiçbir şey yapmaz; mesafe ölçmeyi bırakır ve bipler arabanın gerisinde kalır.")

# ---- close
s("s29", "mc:recap", "Now you can measure distance with sound, turn it into lights and a beep rhythm, and keep the "
  "board responsive with millis.",
  "Artık sesle mesafe ölçebilir, bunu ışıklara ve bip ritmine çevirebilir, millis ile kartı hep tetikte "
  "tutabilirsiniz.", chapter="What's next")
s("s30", "b3d:next_teaser", "Next time, the same sensor opens a barrier by itself, with a small servo motor.",
  "Bir sonraki bölümde aynı sensör, küçük bir servo motorla kendi kendine bir bariyer açıyor.", music="results")
s("s31", "b3d:outro", "The code, the wiring and every link are in the description. Where would you put a parking "
  "sensor at home? Tell me in the comments.",
  "Kodlar, bağlantı şeması ve bütün linkler açıklamada. Evde park sensörünü nereye koyardınız? Yorumlarda yazın.",
  music="results")

script = {"episode": "uno02", "series": "Arduino Made Simple", "mc_prefix": "uno02",
          "title": "I Built a Car Parking Sensor with Arduino (HC-SR04) | Arduino Made Simple #2",
          "version": 1, "draft": True, "lead_in": 0.4, "sting_after": None, "bumpers": False, "scene_gap": 0.6, "dub_stretch": False,
          "segments": S}
here = Path(__file__).parent
(here / "script.json").write_text(json.dumps(script, ensure_ascii=False, indent=1), encoding="utf-8")
(here / "dub").mkdir(exist_ok=True)
(here / "dub" / "tr.json").write_text(json.dumps({"lang": "tr", "segments": {x["id"]: x["dub"] for x in S}},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
words = sum(len(x["text"].split()) for x in S)
print(f"{len(S)} segments, {words} EN words, ~{words / 145:.1f} min at 145 wpm (+ pauses)")
