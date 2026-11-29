# Bölüm 1 (kurulum + ilk kod) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen bilgi videoya girmez.

## Arduino UNO R3 (resmi teknik özellikler)
Kaynak: Arduino docs-content deposu, `content/hardware/uno/boards/uno-rev3/tech-specs.yml`
(docs.arduino.cc/hardware/uno-rev3 sayfasının kaynağı) — https://github.com/arduino/docs-content

- Mikrodenetleyici ATmega328P, 16 MHz. USB-seri işlemci ATmega16U2 (orijinal kartta).
- 14 dijital G/Ç pini (6'sı PWM), 6 analog giriş. Dahili LED: **pin 13** (`LED_BUILTIN`).
- G/Ç gerilimi 5 V; pin başına DC akım **20 mA**; giriş gerilimi (nominal) 7–12 V, jak girişi.
- Bellek: 32 KB flash, 2 KB SRAM, 1 KB EEPROM. USB konnektörü **USB-B**. 68,6 × 53,4 mm, 25 g.
- Ürün sayfası metni: "14 digital input/output pins (of which 6 can be used as PWM outputs), 6 analog inputs…";
  ATmega328P soketlidir, değiştirilebilir.

## Arduino IDE 2 kurulumu
Kaynak: docs-content `content/software/ide-v2/tutorials/getting-started/01.ide-v2-downloading-and-installing/…md`;
güncel sürüm https://www.arduino.cc/en/software sayfasında **2.3.11** (30 Kasım 2026).

- Gereksinimler: **Windows 10 ve üstü 64 bit**, macOS **10.15 Catalina** ve üstü 64 bit, Linux 64 bit.
- Windows: indirilen dosyayı çalıştır, kurulum sihirbazını izle (birkaç dakika sürebilir).
- macOS: indirilen uygulamayı Applications klasörüne kopyala.
- Linux: AppImage'ı çalıştırılabilir yap (Özellikler → İzinler → "Allow executing file as program"); gerekirse
  `libfuse2`; seri port izni için kullanıcıyı `dialout` grubuna ekle, çıkış yapıp tekrar gir.

## Kart ve port seçimi, yükleme
Kaynaklar: docs-content `…/02.ide-v2-uploading-a-sketch/…md`; Help Center (GitHub: arduino/help-center-content)
"Select board and port in Arduino IDE", "If your board is not detected by Arduino IDE",
"If there are 'Unknown' devices in the board selector…".

- Araç çubuğu: en solda **onay işareti = Verify (Doğrula)**, **sağ ok = Upload (Yükle)**; yanında kart seçici.
- Kart tanınırsa adı kart seçicide görünür; bağlantı varsa ad **kalın** yazılır.
- **CH340 gibi genel USB çipli klon kartlar "Unknown" görünür** (resmi makale bu klonları açıkça sayıyor) →
  "Select other board and port…" → listeden **Arduino Uno** + port → OK. Hangi port olduğunu bulmak için kartı
  çıkarıp takıp listede kaybolan/gelen porta bak.
- Kart platformu eksikse IDE kurmayı önerebilir ("Yes" = arka planda kur). (Bizde Arduino AVR Boards 1.8.8 kurulu.)
- Yükleme bitince sağ altta bildirim çıkar; hatalar alttaki konsolda.
- Blink: **File → Examples → 01.Basics → Blink**. `pinMode(LED_BUILTIN, OUTPUT)`, `digitalWrite(…, HIGH/LOW)`,
  `delay(1000)` = 1 sn; delay sırasında kart başka iş yapmaz (resmi örnek metni).
- Harici LED için 220 Ω direnç; LED'in uzun bacağı (anot) dirence, kısa bacağı GND'ye (resmi örnek).

## Sorun giderme (resmi)
Kaynak: Help Center "Error: avrdude when uploading" (support.arduino.cc/hc/en-us/articles/4401874331410, son
düzenleme 26 Eylül 2025) + "If your board is not detected by Arduino IDE".

1. **Port görünmüyor:** kartı çıkar/tak; **veri kablosu** kullan (yalnız şarj kablosu çalışmaz), başka kablo/port
   dene, hub yerine doğrudan bağla, güç LED'i yanıyor mu bak, pinlerdeki kabloları çıkar. Windows'ta Aygıt
   Yöneticisi'nde "Diğer aygıtlar" kısmına bak.
2. **`avrdude: stk500_getsync() attempt 1 of 10: not in sync`:** Tools > Board ve Tools > Port doğru mu; diğer IDE
   pencerelerini ve seri monitörleri kapat; RESET'e bas; kablo/portu kontrol et; **pin 0 (RX) ve 1 (TX)'e bağlı
   her şeyi çıkar** (yüklemeyi bozar).
3. **`ser_open(): can't open device … access is denied` / "busy":** doğru port seçili mi; portu kullanan diğer
   programları (başka IDE, seri monitör) kapat; bilgisayarı yeniden başlat.
4. **`… Permission denied` (Linux):** `dialout` grubu (yukarıda).

## CH340 sürücüsü (klon kartlar)
Kaynak: üreticinin resmi sayfası WCH — https://www.wch-ic.com/downloads/CH341SER_EXE.html (tarayıcıda okundu)

- Dosya **CH341SER.EXE**, sürüm **4.0**, güncelleme **2026-06-24**, 780 KB.
- "CH340/CH341 USB to serial port One-Key installation VCP vendor driver for Windows, supports Windows
  11/10/8.1/8/7…", Microsoft WHQL sertifikalı.
- macOS sürücüsü aynı sitede (CH34XSER_MAC_ZIP). Videoda yalnız resmi WCH sayfası gösterilir; üçüncü taraf
  indirme sitesi yok.

## Videoda söylenmeyecekler (doğrulanmadı ya da yanıltıcı)
- "Windows sürücüyü her zaman kendisi kurar" — garanti değil; "port görünmüyorsa sürücüyü kur" diye anlatılır.
- Klon kartların "kötü" olduğu — resmi kaynak klonları sorun giderme bağlamında anar; biz yalnızca farkı anlatırız.
