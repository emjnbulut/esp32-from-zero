# Arduino Uno serisi — plan v1 (29 Kasım 2026)

Kanal: Pin by Pin Lab. ESP32 From Zero devam ediyor ve **öncelikli kalıyor**; Uno ikinci seri.
Kullanıcının istekleri: ESP32 serisinden **çok daha profesyonel**, sıkıcı değil, detaya boğmayan,
"aslında basitmiş" hissi veren, en iyi izlenecek format. Elde Uno kartı yok → **her kod simülasyonda doğrulanır.**

---

## 1. Veri: Arduino nişinde ne çalışıyor? (uno/research)

Yöntem (youtube-agent-skill / yt-viral fikri): 10 arama sorgusu → en sık çıkan 40 kanal → her kanalın son
60 videosu (yalnız herkese açık liste verisi, 1.854 video). Her video **kendi kanalının medyanına** bölündü:
büyük kanal değil, büyük fikir öne çıksın diye. Betikler: `research/collect.py`, `research/outliers.py`.

Bulgular:
1. **Bitmiş proje satıyor.** En büyük sıçramalar: engelden kaçan araba (7,5 M, kanal medyanının 59 katı),
   insan takip eden robot (41×), otomatik otopark bariyeri (Short 1,4 M, 823×), radar sistemi (Short 5,4 M,
   603×), servolu mekanik 7 segment (513×). Başlıkta ders değil, *yapılan şey* var.
2. **"Kısa sürede öğren / aslında kolay" formatı en büyük giriş kapısı.** "You can learn Arduino in 15 minutes"
   10,3 M; "Arduino is easy, actually" 1,7 M (9 dk); "All electronic components explained in a single video" 187×.
3. **Türkçe taraf boş sayılır.** "arduino dersleri" ilk 40 sonucun medyanı 37 bin, "arduino uno başlangıç" 22 bin
   (İngilizce sorgularda 350–630 bin). Lider Robotistan'ın serisi yıllar önce çekilmiş klasik ders formatı.
   Mühendise Hanım "Arduino Eğitim Ders 1 (Sıfırdan, LED)" kanal medyanının 109 katı; Meksec "Park sensörü
   yapımı [BASİT]" 40×. **"Sıfırdan" + "basit" + proje** Türkçe izleyicide çalışıyor.
4. Arduino'nun kendisi yeni kartları itiyor (UNO Q, Uno R4). Kitlerde en yaygın kart hâlâ Uno R3 → seri R3
   üzerine, R4'te de aynı çalışan kodlarla (R4'e özel bir şey kullanmayacağız).

**Hedef kitle (kullanıcı kararı, 29 Kasım): Türkiye, ABD, Hindistan, İngiltere, Brezilya — yalnız Türkiye değil.**
Bu yüzden uzun videolar **tek video + çok dilli ses**: EN ana anlatım, TR / HI / PT (+ES) dublaj ses izleri, 12 dilde
altyazı, her dilde yerelleştirilmiş başlık/açıklama/küçük resim (ESP32'deki düzen). Veri bunu destekliyor: İngilizce
aramada devler var ama aynı video Türkçe/Hintçe/Portekizce aramada çok daha az rakiple yarışır (Türkçe sorguların
medyanı İngilizcenin ~1/15'i). **Shorts yalnız TR + EN** (TR'de Türkçe ekran yazısı).
Senaryo kuralı: anlatım her dile sığacak kadar sade cümle, kelime oyunu/deyim yok, ekranda metin az ve yerelleştirilebilir.

## 2. Format: her bölüm = bir proje, teori yalnız gerektiği kadar

Süre 7–10 dk. Yapı (ESP32'deki "önce sonuç" kuralının sıkılaştırılmış hali):

| Zaman | Ne olur |
|---|---|
| 0:00–0:12 | **Soğuk açılış:** bitmiş proje çalışıyor (sinematik 3D). Tek cümle vaat: "10 dakika sonra bu senin masanda." |
| 0:12–0:40 | **Malzeme şeridi:** her parça 2 sn döner, adı + ne işe yaradığı tek kelime. Alışveriş konuşması yok. |
| ~6 dk | **3 adımda kur:** her adım = kablola (3D montaj, "Adım 2/3" sayacı) → 3–6 satır kod (Motion Canvas) → çalıştı. |
| ≤45 sn | **Tek "aha" anı:** parçanın içine bak (x-ray). Bölümün tek teorisi bu. |
| son 1 dk | **Kendine uyarla:** tek değişiklikle farklı bir şey (meydan okuma) + sonraki projenin 5 sn'lik fragmanı. |

Kurallar:
- **İlk 30 saniyede ölü an yok:** jenerik, sting, sessizlik, kanal tanıtımı, "bu X. bölüm" yok (ESP32 Ep01 ve Ep10
  verisi: bunlar izleyicinin yarısını kaybettiriyor). Seri imzası en erken 0:30'dan sonra.
- Paketleme öğrenme niyetiyle uyumlu: başlık/küçük resim ne vaat ediyorsa ilk 10 sn onu gösterir.
- Her adım ayrı bölüm (chapter).
- Her 4 sn'de görüntü değişir; hiçbir sabit kare 6 sn'yi geçmez.
- Bir bölümde en fazla **2 yeni kavram**. Kod satırı ekranda tam görünür ama anlatılan yalnız önemli 3–6 satır
  (tam kod sonda okunur sayfalarla + sitede).
- Jargon ilk geçtiğinde günlük benzetmeyle (ANALOGIES.md'deki gibi), sonra bir daha açıklanmaz.
- "Abone ol" yalvarması yok; kapanış = sonraki proje merakı (seri izletme).
- ESP32 serisindeki projeleri tekrar etmiyoruz (refleks, hazine dedektörü, kurabiye kavanozu, kapı zili,
  meyve piyanosu vb.).

## 3. "Daha profesyonel" somut olarak ne demek

ESP32 hattının (Blender kiti, Motion Canvas, klon ses, dublaj, 12 altyazı) üstüne:
1. **Tek 3D set:** her bölüm aynı masa/stüdyo sahnesinde, aynı ışık düzeni ve kamera dili (makro dolly, sabit lens
   seti). Doğru ölçülerde Uno R3 modeli (marka logosu kopyalanmaz), tutarlı kablo renkleri (kırmızı 5V, siyah GND,
   sinyal renkleri sabit), yumuşak kablo eğrileri.
2. **Ses:** müzik yatağı konuşmanın altında otomatik kısılır (sidechain), uzun video −14 LUFS, montaj klikleri/
   takılma sesleri (foley), seriye özel 1 sn imza sesi.
3. **Grafik sistemi:** tek font çifti, adım sayacı, alt yazı bandı, kod paneli teması — Motion Canvas'ta ortak tema
   dosyası; ESP32'den ayırt edilen kendi renk paleti.
4. **Temiz bağlantı şeması** her bölümde ekranda ve sitede indirilebilir; kod + şema + parça listesi tek sayfa.
5. **Kalite kontrol listesi** (her bölüm): simülasyon testi geçti (log repoda), anlatım Whisper ile kontrol, kare
   kontrolü, ses seviyesi ölçümü, bölümler (chapters), uç ekran, kartlar.
6. **Dürüstlük:** kodlar simülasyonda doğrulanıyor; videoda "bunu ben masamda yaptım" gibi iddia yok.

## 4. Simülasyon (uno/sim) — kart olmadan doğrulama

`node uno/sim/run.mjs <sketch> --scenario scenario.json` → `arduino-cli` ile `arduino:avr:uno` için derler, Wokwi'nin
açık kaynak AVR motoru **avr8js** (MIT) ile ATmega328P'yi 16 MHz'de çalıştırır. Senaryo dosyası buton/analog girişleri
zamanlar, kontroller (pin seviyesi, PWM oranı, sayaç, seri çıktı) geçmezse hata verir. Öz-test geçti (3 sn'lik
çalışma 0,7 sn'de). Bölümlere göre eklenecek sanal parçalar: HC-SR04 (yankı darbesi), servo (darbe genişliği ölçümü),
4×4 tuş takımı, LCD1602 I2C (PCF8574 çözümleme), MAX7219 matris, IR kumanda (NEC), RC522 (en zoru; gerekirse
kütüphane seviyesinde sahte cihaz).

## 5. Müfredat taslağı (çalışma başlıkları Türkçe; parçalar dünya genelindeki standart Uno başlangıç setlerinde var)

| # | Proje | Yeni kavram(lar) | Parçalar |
|---|---|---|---|
| 1 | **Kurulum + ilk kod (10–12 dk), "START HERE"** — ayrıntı: research/SETUP_ANALYSIS.md | IDE 2, sürücü/port, yükleme, Serial | yalnız Uno + USB kablosu |
| 1b | Arduino'yu 12 dakikada öğren (2. giriş kapısı, kurulumu 1. bölüme bırakır) | çıkış, giriş, analog | LED, buton, pot, buzzer |
| 2 | Park sensörü | mesafe ölçme, if/else | HC-SR04, buzzer, 3 LED |
| 3 | Otomatik bariyer | servo açısı | SG90, HC-SR04 |
| 4 | Radar ekranı (bilgisayarda yeşil radar) | seri port ile bilgisayara veri | SG90, HC-SR04 |
| 5 | Şifreli kasa | tuş takımı, dizi | 4×4 keypad, servo, LCD I2C |
| 6 | Kartlı kapı kilidi | RFID, kütüphane kullanmak | RC522, servo, buzzer |
| 7 | 8×8 yılan oyunu | joystick, matris çizmek | MAX7219, joystick |
| 8 | Simon hafıza oyunu | random, dizi büyütmek | 4 LED, 4 buton, buzzer |
| 9 | Kumandalı lamba | IR kumanda kodları | IR alıcı + kumanda, RGB LED |
| 10 | Otomatik perde | step motor | 28BYJ-48 + ULN2003, LDR |
| 11 | Sezon finali: engelden kaçan araba | motor sürücü | araba şasesi, L298N, HC-SR04, servo |

Her bölüme 1 TR Short + 1 EN Short: projenin en etkileyici 30–45 sn'si (TR'de Türkçe ekran yazısı), ilgili video = bölüm.

## 5b. Malzeme ve maliyet: izleyiciyle görsel iletişim (kullanıcı isteği, 29 Kasım)

İzleyici her an "ne lazım, kaça, nereden" sorusunun cevabını görsün. Veri de bunu destekliyor: Türkçe set inceleme
videoları 760–790 bin, Robonyx "Workbench Essentials When Starting Arduino" 1,5 milyon izlenmiş.
- **Ana mesaj: tek set = bütün sezon.** 1–10. bölümler tek bir "tam/complete" Uno başlangıç setiyle yapılır; yalnız
  finaldeki araba için şase + L298N ek alınır.
- **Videoda (görüntü tüm dillerde ortak):** malzeme şeridinde her parçanın 3D kartı + "sette var / ek alım" etiketi +
  yaklaşık fiyat **USD** olarak; köşede **sezon sayacı** ("bu sezon şimdiye kadar: setin içinden, ek 0 $").
- **Açıklamada ve sitede (dile göre yerel para):** TR ₺, HI ₹, PT R$, EN $ — her dilin açıklamasında yerel fiyat
  aralığı ve "satın almadan önce sette olup olmadığına bak" kontrol listesi. Fiyatlar tarihli ve "yaklaşık"; mağaza
  ya da marka taklidi yok, tek bir satıcıya bağlı değil (ileride affiliate istenirse ayrı karar).
- **Bonus video (1. bölümden sonra):** "Hangi Arduino setini almalıyım? Bütün sezona yeten tek set" — setin
  parçalarını bölümlere eşleyen 3D açılış + kontrol listesi. TR + EN Short'u da olur.
- Görsel sezon haritası (bölüm → proje → parçalar → maliyet): uno/season-map.html, yayında https://claude.ai/artifact/6CX8QQ7bMCsddibnn8opUU (özel).

## 6. Takvim ve risk

- ESP32 kuyruğu (Ep11–17) yavaşlamaz. Uno önce **tek pilot**: Bölüm 1 + TR Short. Yayından 7 ve 28 gün sonra ESP32
  Ep01 ile karşılaştırılır; arama trafiği/abone getiriyorsa iki haftada bir bölüm.
- Risk: iki seri iş yükü → ortak araçlar (aynı Blender kiti, aynı MC teması, aynı dublaj) ve Sonnet alt ajanlarla
  mekanik işler.

## 7. Senin onayını bekleyen kararlar

Karar verildi (29 Kasım): seri adı **"Arduino Made Simple"** (TR yerelleştirme "Arduino Basit"); ses ESP32 ile aynı
klon ses; EN ana anlatım + TR/HI/PT(+ES) dublaj, Shorts TR + EN; 1. bölüm kurulumu mutlaka içerir.
