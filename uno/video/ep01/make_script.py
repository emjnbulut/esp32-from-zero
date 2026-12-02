"""Source of uno/video/ep01/script.json (and dub/tr.json). Usage: python uno/video/ep01/make_script.py

DRAFT v1 (30 Nov 2026, written overnight, NOT reviewed by the creator yet).
Arduino Made Simple #1 - "Arduino Uno Setup in 10 Minutes: IDE 2, Drivers, First Code" (START HERE episode).
Every technical sentence comes from uno/research/SOURCES_EP1.md (official Arduino docs/Help Center, WCH).
Sketches: uno/lessons/01-setup (Blink, MyPattern heartbeat, HelloSerial) - all PASS in the simulator.

Rules applied (PLAN.md section 2, research/SETUP_ANALYSIS.md, research/bench/BENCHMARK.md, ESP32 guidelines 9-10):
- no dead time, no sting, no channel intro before 0:30 (sting_after = None); result in the first 10 s
- one chapter per step; everyday example -> objective meaning; one new term per sentence
- prediction pauses (PRIMM), one common mistake (charge-only cable), one "explain in your own words"
- question break at most every ~3 minutes; recap of 3 abilities; next-episode teaser instead of "subscribe"
- no music under narration (music only cold open + outro); short sentences, ~140-150 words/min
Visual tags: b3d:<shot> (Blender, uno/b3d), ide:<scene> (Motion Canvas re-drawn Arduino IDE 2), mc:<scene> (2D).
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


# ---- cold open (result first, 0:00-0:15)
s("s01", "b3d:cold_heartbeat", "This little board is beating like a heart. And ten minutes from now, yours will too.",
  "Bu küçük kart bir kalp gibi atıyor. On dakika sonra sizinki de atacak.", music="results", scene="cold")
s("s02", "b3d:cold_talk", "It will even talk back to your computer. No experience needed: just the board, a cable, "
  "and a computer.",
  "Üstelik bilgisayarınızla konuşacak. Deneyim gerekmiyor: sadece kart, bir kablo ve bir bilgisayar.", music="results", scene="cold")
s("s03", "b3d:cold_title", "Let's set it up, step by step.",
  "Hadi adım adım kuralım.", music="results", scene="cold")

# ---- chapter: what you need
s("s04", "b3d:need_uno", "Here is everything you need. First, an Arduino Uno. You might have the original, or a "
  "clone from a starter kit. Both work.",
  "İhtiyacınız olan her şey burada. Önce bir Arduino Uno. Elinizde orijinali de olabilir, başlangıç setinden çıkan "
  "bir klon da. İkisi de çalışır.", chapter="What you need")
s("s05", "b3d:need_cable", "Second, a USB cable. The Uno uses the square USB-B plug, the same one many printers use.",
  "İkincisi, bir USB kablosu. Uno kare biçimli USB-B fişini kullanıyor, birçok yazıcıdaki fişin aynısı.",
  "İkincisi, bir USB kablosu. Uno kare biçimli USB Be fişini kullanıyor, birçok yazıcıdaki fişin aynısı.")
s("s06", "b3d:need_cable_xray", "One detail matters: the cable must carry data. Some cables only charge. The board "
  "still gets power, but your computer can't talk to it.",
  "Bir ayrıntı önemli: kablo veri taşımalı. Bazı kablolar sadece şarj eder. Kart yine elektrik alır, ama bilgisayarınız "
  "onunla konuşamaz.")
s("s07", "b3d:need_cable_xray", "Inside a data cable there are four wires: two for power, two for data. A "
  "charge-only cable leaves out the two data wires.",
  "Veri kablosunun içinde dört tel var: ikisi elektrik, ikisi veri için. Sadece şarj eden kabloda o iki veri teli yok.")
s("s08", "b3d:need_pc", "Third, a computer: Windows 10 or newer, a Mac with macOS Catalina or newer, or Linux. All "
  "sixty-four bit.",
  "Üçüncüsü, bir bilgisayar: Windows 10 ya da daha yenisi, macOS Catalina ya da daha yenisi olan bir Mac, veya Linux. "
  "Hepsi altmış dört bit.")

# ---- chapter: install the Arduino IDE
s("s09", "ide:site", "Now the software. Think of it as the workshop where you write instructions for the board. "
  "It's called the Arduino IDE, and it's free.",
  "Şimdi yazılım. Onu, kart için talimat yazdığınız bir atölye gibi düşünün. Adı Arduino IDE ve ücretsiz.",
  "Şimdi yazılım. Onu, kart için talimat yazdığınız bir atölye gibi düşünün. Adı Arduino İ Di İ ve ücretsiz.",
  chapter="Install the Arduino IDE")
s("s10", "ide:site", "Go to arduino dot cc slash software, and download the latest Arduino IDE 2 for your system.",
  "arduino nokta cc eğik çizgi software adresine gidin ve sisteminiz için en yeni Arduino IDE 2'yi indirin.",
  "arduino nokta si si eğik çizgi software adresine gidin ve sisteminiz için en yeni Arduino İ Di İ ikiyi indirin.")
s("s11", "ide:install_win", "On Windows, run the file and follow the installer. It can take a few minutes.",
  "Windows'ta dosyayı çalıştırın ve kurulum adımlarını izleyin. Birkaç dakika sürebilir.")
s("s12", "ide:install_mac", "On a Mac, drag the app into your Applications folder. On Linux, make the AppImage file "
  "executable, and run it. Linux has one extra step for the port; it's in the description.",
  "Mac'te uygulamayı Uygulamalar klasörüne sürükleyin. Linux'ta AppImage dosyasını çalıştırılabilir yapın ve açın. "
  "Linux'ta port için bir ek adım daha var; açıklamada.")
s("s13", "ide:first_look", "Open it. On the left, a check mark and an arrow. Next to them, a box for choosing your "
  "board. The big page in the middle is where your code goes.",
  "Açın. Solda bir onay işareti ve bir ok var. Yanlarında kartınızı seçtiğiniz bir kutu. Ortadaki büyük sayfa ise "
  "kodunuzun yazılacağı yer.")

# ---- chapter: plug in the board
s("s14", "b3d:plug_in", "Now plug the board in. A green light turns on, marked ON. That's the power light: the board "
  "is getting power.",
  "Şimdi kartı takın. Üstünde ON yazan yeşil bir ışık yanıyor. Bu güç ışığı: kart elektrik alıyor.",
  chapter="Plug in the board")
s("s15", "ide:board_known", "With an original Uno, the IDE recognizes it by itself. You'll see Arduino Uno and a "
  "port, like COM3, in bold.",
  "Orijinal Uno'yu IDE kendisi tanır. Arduino Uno yazısını ve COM3 gibi bir portu kalın harflerle görürsünüz.",
  "Orijinal Uno'yu İ Di İ kendisi tanır. Arduino Uno yazısını ve kom üç gibi bir portu kalın harflerle görürsünüz.")
s("s16", "b3d:clone_vs_orig", "Clones are a little different. To talk over USB, every Uno has a small translator "
  "chip. The original uses one programmed by the Arduino team. Most clones use a cheaper chip called C H three forty.",
  "Klonlar biraz farklı. USB üzerinden konuşmak için her Uno'da küçük bir tercüman çip var. Orijinalinde Arduino "
  "ekibinin programladığı bir çip var. Çoğu klonda ise CH340 adlı daha ucuz bir çip kullanılıyor.",
  "Klonlar biraz farklı. USB üzerinden konuşmak için her Uno'da küçük bir tercüman çip var. Orijinalinde Arduino "
  "ekibinin programladığı bir çip var. Çoğu klonda ise Ce Ha üç yüz kırk adlı daha ucuz bir çip kullanılıyor.",
  sub="Clones are a little different. To talk over USB, every Uno has a small translator chip. The original uses one "
  "programmed by the Arduino team. Most clones use a cheaper chip called CH340.")
s("s17", "ide:board_unknown", "That's why a clone often shows up as Unknown. Nothing is broken. Click Select other "
  "board and port, type Uno, choose Arduino Uno, pick the port, and press OK.",
  "Bu yüzden klon çoğu zaman Unknown, yani bilinmeyen olarak görünür. Bozuk bir şey yok. Select other board and port'a "
  "tıklayın, Uno yazın, Arduino Uno'yu seçin, portu seçin ve OK'ye basın.")
s("s18", "ide:find_port", "Not sure which port is yours? Unplug the board and watch which one disappears. Plug it "
  "back in. That's the one.",
  "Hangi portun sizinki olduğundan emin değil misiniz? Kartı çıkarın, listeden hangisinin kaybolduğuna bakın. Geri "
  "takın. İşte o.")
s("s19", "ide:driver", "And if a clone shows no new port at all, its driver is missing. Download it from the chip "
  "maker, W C H. The link is in the description. Install it, plug the board in again, and check the port list.",
  "Klon hiç yeni port göstermiyorsa sürücüsü eksiktir. Çipi üreten firmanın, WCH'nin sitesinden indirin. Bağlantı "
  "açıklamada. Kurun, kartı yeniden takın ve port listesine bakın.",
  "Klon hiç yeni port göstermiyorsa sürücüsü eksiktir. Çipi üreten firmanın, Dabılyu Ce Ha'nın sitesinden indirin. "
  "Bağlantı açıklamada. Kurun, kartı yeniden takın ve port listesine bakın.",
  sub="And if a clone shows no new port at all, its driver is missing. Download it from the chip maker, WCH. The link "
  "is in the description. Install it, plug the board in again, and check the port list.")
s("s20", "mc:quiz1", "Quick question: the green light is on, but no port appears. What two things would you try? "
  "Pause the video and think.",
  "Küçük bir soru: yeşil ışık yanıyor ama hiç port görünmüyor. Hangi iki şeyi denersiniz? Videoyu durdurun ve düşünün.", pad=3.0)
s("s21", "mc:quiz1_answer", "A data cable instead of a charge-only one. And on a clone, the C H three forty driver.",
  "Sadece şarj eden kablo yerine bir veri kablosu. Klonsa da CH340 sürücüsü.",
  "Sadece şarj eden kablo yerine bir veri kablosu. Klonsa da Ce Ha üç yüz kırk sürücüsü.",
  sub="A data cable instead of a charge-only one. And on a clone, the CH340 driver.")

# ---- chapter: your first program
s("s22", "ide:open_blink", "Time for your first program. In the IDE, open File, Examples, Basics, Blink. Arduino "
  "calls a program a sketch.",
  "İlk programınızın zamanı geldi. IDE'de File, Examples, Basics, Blink'i açın. Arduino bir programa sketch, yani "
  "taslak diyor.",
  "İlk programınızın zamanı geldi. İ Di İ'de File, Examples, Basics, Blink'i açın. Arduino bir programa sketch, yani "
  "taslak diyor.", chapter="Your first program")
s("s23", "ide:blink_parts", "Every sketch has two parts. Think of a morning routine you do once, and then a day that "
  "repeats. setup runs once, when the board starts. loop runs again and again, forever.",
  "Her taslağın iki parçası var. Bir kez yaptığınız sabah rutinini, sonra da tekrar tekrar dönen bir günü düşünün. "
  "setup, kart açıldığında bir kez çalışır. loop ise sonsuza kadar tekrar tekrar çalışır.")
s("s24", "ide:blink_setup", "Inside setup, pinMode makes pin thirteen an output, so the board can send power out of "
  "it. Pin thirteen is connected to a small LED on the board, marked L.",
  "setup'ın içinde pinMode, on üç numaralı pini çıkış yapar; böylece kart o pinden elektrik verebilir. On üç numaralı "
  "pin, kartın üstünde L yazan küçük bir LED'e bağlı.")
s("s25", "ide:blink_loop", "The loop part has four steps. First, digitalWrite with HIGH lights the little LED. Then "
  "delay one thousand waits one second. LOW switches it off, and another second passes. During a delay, the board "
  "does nothing else.",
  "loop kısmında dört adım var. Önce digitalWrite ile HIGH küçük LED'i yakar. Sonra delay bin, bir saniye bekler. LOW "
  "onu söndürür ve bir saniye daha geçer. delay sırasında kart başka hiçbir şey yapmaz.")
s("s26", "mc:predict", "Before we upload: what do you think the LED will do? Pause and guess.",
  "Yüklemeden önce: sizce LED ne yapacak? Durdurun ve tahmin edin.", pad=3.0)
s("s27", "ide:verify_upload", "Click the check mark first. That's Verify: it checks your code and translates it for "
  "the board. Then click the arrow: Upload.",
  "Önce onay işaretine tıklayın. Bu Verify, yani doğrula: kodunuzu kontrol eder ve kart için çevirir. Sonra oka "
  "tıklayın: Upload, yani yükle.")
s("s28", "b3d:upload_xray", "Here's what happens inside. Your code travels down the cable, through the translator "
  "chip, into the main chip, the ATmega three twenty-eight P. The TX and RX lights flicker while the data flows.",
  "İçeride olan şu. Kodunuz kablodan geçip tercüman çipe, oradan da ana çipe, yani ATmega328P'ye gidiyor. Veri akarken "
  "TX ve RX ışıkları yanıp sönüyor.",
  "İçeride olan şu. Kodunuz kablodan geçip tercüman çipe, oradan da ana çipe, yani Atmega üç yüz yirmi sekiz Pe'ye "
  "gidiyor. Veri akarken Te İks ve Ar İks ışıkları yanıp sönüyor.",
  sub="Here's what happens inside. Your code travels down the cable, through the translator chip, into the main chip, "
  "the ATmega328P. The TX and RX lights flicker while the data flows.")
s("s29", "b3d:blink_result", "And there it is. On for a second, off for a second. A small message in the corner says "
  "the upload is done. You just programmed a chip.",
  "İşte oldu. Bir saniye yanık, bir saniye sönük. Köşedeki küçük mesaj yüklemenin bittiğini söylüyor. Az önce bir çipi "
  "programladınız.")

# ---- chapter: make it yours
s("s30", "ide:heartbeat_code", "Now let's make it yours, by changing only numbers. On for one hundred milliseconds, "
  "off for one fifty, on again for one hundred, then rest for six fifty.",
  "Şimdi sadece sayıları değiştirerek onu size özel yapalım. Yüz milisaniye yanık, yüz elli sönük, yine yüz yanık, sonra "
  "altı yüz elli dinlenme.", chapter="Make it yours")
s("s31", "mc:predict2", "Add them up: exactly one second. What will it look like? Pause and picture it.",
  "Toplayın: tam bir saniye. Sizce nasıl görünecek? Durdurun ve gözünüzde canlandırın.", pad=3.0)
s("s32", "b3d:heartbeat", "A heartbeat. Same board, same lines of code. Only the numbers changed.",
  "Bir kalp atışı. Aynı kart, aynı kod satırları. Sadece sayılar değişti.")
s("s33", "mc:explain", "Pause and say it in your own words: in the first sketch, why does the LED stay on for a "
  "whole second?",
  "Durdurun ve kendi cümlelerinizle söyleyin: ilk taslakta LED neden tam bir saniye yanık kalıyor?", pad=3.0)
s("s34", "mc:explain_answer", "Because after HIGH comes delay one thousand, and during that second nothing else runs.",
  "Çünkü HIGH'tan sonra delay bin geliyor ve o bir saniye boyunca başka hiçbir şey çalışmıyor.")

# ---- chapter: the board talks back
s("s35", "ide:serial_code", "One more thing: the board can talk back. Serial dot begin nine thousand six hundred "
  "opens a conversation with your computer, at a set speed.",
  "Bir şey daha: kart size cevap verebilir. Serial nokta begin dokuz bin altı yüz, bilgisayarınızla belli bir hızda bir "
  "konuşma başlatır.", chapter="The board talks back")
s("s36", "ide:serial_code2", "Serial dot println sends one line of text. In loop, we count the seconds and send the "
  "number every time.",
  "Serial nokta println bir satır yazı gönderir. loop'ta saniyeleri sayıyor ve her seferinde sayıyı gönderiyoruz.")
s("s37", "ide:serial_monitor", "Upload it, then click the Serial Monitor button at the top right. At the bottom, set "
  "the speed to nine thousand six hundred, the same number as in the code.",
  "Yükleyin, sonra sağ üstteki Serial Monitor düğmesine tıklayın. Altta hızı dokuz bin altı yüz yapın, koddaki sayının "
  "aynısı.")
s("s38", "ide:serial_output", "And the board says: Hello! I am your Arduino. Seconds awake: one, two, three.",
  "Ve kart diyor ki: Hello! I am your Arduino. Seconds awake: bir, iki, üç.")

# ---- chapter: when the upload fails
s("s39", "mc:trouble_title", "Finally, the four problems almost everyone meets, and how to fix them.",
  "Son olarak, neredeyse herkesin karşılaştığı dört sorun ve çözümleri.", chapter="When the upload fails")
s("s40", "mc:trouble_noport", "One: no port. Use a data cable, try another USB port, plug in directly instead of "
  "through a hub, and on a clone, install the driver.",
  "Bir: port yok. Veri kablosu kullanın, başka bir USB girişi deneyin, çoklayıcı yerine doğrudan bilgisayara takın, "
  "klonsa sürücüyü kurun.")
s("s41", "mc:trouble_sync", "Two: an error that says not in sync. Check the board and port in the Tools menu. Close "
  "other programs using the port, press the reset button, and unplug anything on pins zero and one. Those two pins "
  "carry the upload.",
  "İki: not in sync, yani senkron değil diyen bir hata. Tools menüsünden kartı ve portu kontrol edin. Portu kullanan "
  "diğer programları kapatın, reset düğmesine basın ve sıfır ile bir numaralı pinlere bağlı ne varsa çıkarın. Yükleme o "
  "iki pinden geçiyor.")
s("s42", "mc:trouble_busy", "Three: access is denied, or the port is busy. Another window, often a Serial Monitor, is "
  "holding the port. Close it, or restart the computer.",
  "Üç: erişim engellendi ya da port meşgul. Başka bir pencere, çoğu zaman bir Serial Monitor, portu tutuyor. Onu kapatın "
  "ya da bilgisayarı yeniden başlatın.")
s("s43", "mc:trouble_linux", "Four, on Linux: permission denied. Add your user to the dialout group, then log out and "
  "back in.",
  "Dört, Linux'ta: permission denied, yani izin reddedildi. Kullanıcınızı dialout grubuna ekleyin, sonra çıkış yapıp "
  "tekrar girin.")

# ---- close
s("s44", "mc:recap", "Now you can install the Arduino IDE, connect an original or a clone Uno, upload a sketch, and "
  "read what the board tells you.",
  "Artık Arduino IDE'yi kurabilir, orijinal ya da klon bir Uno'yu bağlayabilir, bir taslak yükleyebilir ve kartın size "
  "söylediklerini okuyabilirsiniz.",
  "Artık Arduino İ Di İ'yi kurabilir, orijinal ya da klon bir Uno'yu bağlayabilir, bir taslak yükleyebilir ve kartın "
  "size söylediklerini okuyabilirsiniz.", chapter="What's next")
s("s45", "b3d:next_teaser", "Next time, this board measures distance with sound, and beeps faster as you get closer. "
  "A parking sensor.",
  "Bir sonraki bölümde bu kart sesle mesafe ölçüyor ve yaklaştıkça daha hızlı bipliyor. Bir park sensörü.",
  music="results")
s("s46", "b3d:outro", "The code and every link are in the description. Which step took you the longest? Tell me in "
  "the comments.",
  "Kodlar ve bütün bağlantılar açıklamada. Sizi en çok hangi adım uğraştırdı? Yorumlarda yazın.", music="results")

# Turkish fit pass (30 Nov): these lines ran 12-55 % longer than the English slot in the first TR dub
# (dub.py report); dubs are never sped up, so the Turkish (subtitle = dub) is shortened instead. (tr, dub)
TR_FIT = {
    "s05": ("İkincisi, bir USB kablosu. Uno, yazıcılardaki gibi kare USB-B fişi kullanıyor.",
            "İkincisi, bir USB kablosu. Uno, yazıcılardaki gibi kare USB Be fişi kullanıyor."),
    "s06": ("Önemli bir ayrıntı: kablo veri taşımalı. Bazıları sadece şarj eder; kart çalışır ama bilgisayar onunla "
            "konuşamaz.", None),
    "s08": ("Üçüncüsü bilgisayar: Windows 10 ve üstü, macOS Catalina ve üstü ya da Linux, 64 bit.",
            "Üçüncüsü bilgisayar: Windows 10 ve üstü, macOS Catalina ve üstü ya da Linux, altmış dört bit."),
    "s11": ("Windows'ta dosyayı açın ve kurulumu izleyin.", None),
    "s14": ("Şimdi kartı takın. ON yazan yeşil ışık yanıyor: kart elektrik alıyor.", None),
    "s16": ("Klonlar biraz farklı. Her Uno'da USB için küçük bir tercüman çip var. Orijinalde Arduino ekibinin çipi, "
            "çoğu klonda ise daha ucuz CH340 var.",
            "Klonlar biraz farklı. Her Uno'da USB için küçük bir tercüman çip var. Orijinalde Arduino ekibinin çipi, "
            "çoğu klonda ise daha ucuz Ce Ha üç yüz kırk var."),
    "s18": ("Hangi port sizin? Kartı çıkarın, hangisi kaybolursa odur. Geri takın.", None),
    "s22": ("İlk programın zamanı. IDE'de File, Examples, Basics, Blink'i açın. Arduino programa sketch der.",
            "İlk programın zamanı. İ Di İ'de File, Examples, Basics, Blink'i açın. Arduino programa sketch der."),
    "s24": ("setup'ta pinMode, on üç numaralı pini çıkış yapar; kart oradan elektrik verebilir. Bu pin, kartta L yazan "
            "küçük LED'e bağlı.", None),
    "s27": ("Önce onay işareti: Verify, kodu kontrol edip kart için çevirir. Sonra ok: Upload, yükler.", None),
    "s29": ("İşte! Bir saniye yanık, bir saniye sönük. Yükleme bitti: bir çipi programladınız.", None),
    "s30": ("Şimdi sadece sayıları değiştirelim. Yüz yanık, yüz elli sönük, yüz yanık, altı yüz elli dinlenme.", None),
    "s43": ("Dört, Linux'ta izin hatası: kullanıcınızı dialout grubuna ekleyin, çıkıp yeniden girin.", None),
    "s45": ("Sonraki bölümde bu kart sesle mesafe ölçüp yaklaştıkça hızlı bipliyor: bir park sensörü.", None),
    # second fit pass (2 Dec, v3.1 timing): x1.03-1.10 over the slot -> shortened, meaning kept
    "s01": ("Bu kart bir kalp gibi atıyor. On dakika sonra sizinki de atacak.", None),
    "s04": ("İhtiyacınız olan her şey burada. Önce bir Arduino Uno: orijinali de olur, setten çıkan bir klon da. "
            "İkisi de çalışır.", None),
    "s10": ("arduino.cc/software adresinden en yeni Arduino IDE 2'yi indirin.",
            "arduino nokta si si eğik çizgi software adresinden en yeni Arduino İ Di İ ikiyi indirin."),
    "s17": ("Bu yüzden klon çoğu zaman Unknown, yani bilinmeyen görünür. Bozuk değil. Select other board and port'a "
            "tıklayın, Uno yazın, Arduino Uno'yu ve portu seçin, OK'ye basın.", None),
    "s20": ("Küçük bir soru: yeşil ışık yanıyor ama port yok. Hangi iki şeyi denersiniz? Videoyu durdurup düşünün.",
            None),
    "s23": ("Her taslağın iki parçası var. Bir kez yaptığınız sabah rutinini, sonra tekrar tekrar dönen bir günü "
            "düşünün. setup açılışta bir kez çalışır, loop sonsuza kadar tekrarlar.", None),
    "s36": ("Serial.println bir satır gönderir. loop'ta saniyeleri sayıp her seferinde gönderiyoruz.",
            "Serial nokta println bir satır gönderir. loop'ta saniyeleri sayıp her seferinde gönderiyoruz."),
    "s41": ("İki: not in sync, yani senkron değil hatası. Tools menüsünden kartı ve portu kontrol edin. Portu kullanan "
            "programları kapatın, reset'e basın, sıfır ve bir numaralı pinlerdekini çıkarın. Yükleme o iki pinden "
            "geçiyor.", None),
    "s42": ("Üç: erişim engellendi ya da port meşgul. Başka bir pencere, çoğu zaman Serial Monitor, portu tutuyor. "
            "Kapatın ya da bilgisayarı yeniden başlatın.", None),
}
TR_FULL = {_d["id"]: _d["tr"] for _d in S}  # full TR subtitle (follows the English audio), before the dub fit
for _d in S:
    if _d["id"] in TR_FIT:
        _tr, _dub = TR_FIT[_d["id"]]
        _d["tr"], _d["dub"] = _tr, _dub or _tr

script = {"episode": "uno01", "subs_follow": "en", "series": "Arduino Made Simple", "mc_prefix": "uno01",
          "title": "Arduino Uno Setup in 10 Minutes: IDE 2, Drivers, First Code | Arduino Made Simple #1",
          "version": 1, "draft": True, "lead_in": 0.4, "sting_after": None, "bumpers": False, "scene_gap": 0.6, "dub_stretch": False,
          "segments": S}
here = Path(__file__).parent
(here / "script.json").write_text(json.dumps(script, ensure_ascii=False, indent=1), encoding="utf-8")
(here / "subs_en").mkdir(exist_ok=True)
(here / "subs_en" / "tr.json").write_text(json.dumps({"lang": "tr", "segments": TR_FULL}, ensure_ascii=False, indent=1), encoding="utf-8")
import importlib.util as _ilu  # written subtitle spelling (digits, IP, 3,3 V): subs_en_tr_fix.py
_sp = _ilu.spec_from_file_location("subs_en_tr_fix", here / "subs_en_tr_fix.py")
_fx = _ilu.module_from_spec(_sp)
_sp.loader.exec_module(_fx)
_fx.fix()
(here / "dub").mkdir(exist_ok=True)
(here / "dub" / "tr.json").write_text(json.dumps({"lang": "tr", "segments": {x["id"]: x["dub"] for x in S}},
                                                 ensure_ascii=False, indent=1), encoding="utf-8")
words = sum(len(x["text"].split()) for x in S)
print(f"{len(S)} segments, {words} EN words, ~{words / 145:.1f} min at 145 wpm (+ pauses)")
