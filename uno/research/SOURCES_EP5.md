# Bölüm 5 (şifreli kasa: 4×4 tuş takımı + I2C 16×2 LCD) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## Servo yeniden kullanımı
- Kasa kilidini açıp kapatan SG90 mikro servo bağlantısı ve `Servo` kütüphanesi sınırları için bkz. [SOURCES_EP3.md](SOURCES_EP3.md).

## 4×4 membran tuş takımı (matris tarama ve `INPUT_PULLUP`)
- **Birincil / güvenilir kaynaklar:**
  - https://lastminuteengineers.com/arduino-keypad-tutorial/
  - https://raw.githubusercontent.com/Chris--A/Keypad/master/src/Keypad.cpp
- **Neden 8 kablo (4 satır + 4 sütun)?** 16 düğmeyi tek tek bağlamak için 17 tel (16 sinyal + 1 GND) gerekirdi; bunun yerine tuşlar **4 satır × 4 sütun** matrisine dizilir (her tuş bir satır ile bir sütunun kesişiminde durur), böylece toplam **8 tel** yeterli olur (`lastminuteengineers.com`).
- **Matris tarama ve `INPUT_PULLUP`:**
  - `Keypad.cpp` içinde satır pinleri **`INPUT_PULLUP`** olarak ayarlanır (boştayken dahili çekme direnciyle `HIGH` okunur) ve sütun pinleri sırayla `OUTPUT` yapılıp `LOW` çekilir (`pin_mode(rowPins[r], INPUT_PULLUP); ... pin_write(columnPins[c], LOW);`).
  - O anda basılı bir tuş varsa, `LOW` çekilen sütun o tuş üzerinden ilgili satırı da `LOW` yapar; `!pin_read(rowPins[r])` ile hangi `(satır, sütun)` kesişimine basıldığı okunur. Ardından sütun pini tekrar yüksek empedanslı `INPUT` durumuna alınır (`Keypad.cpp`, `lastminuteengineers.com`).

## `Keypad` kütüphanesi (Mark Stanley & Alexander Brevig)
- **Resmi depo ve README:** https://raw.githubusercontent.com/Chris--A/Keypad/master/README.md , https://raw.githubusercontent.com/Chris--A/Keypad/master/library.properties
- **Arduino Library Manager kaydı:** https://www.arduinolibraries.info/libraries/keypad
- **Library Manager adı:** **`Keypad`** (sürüm `3.1.1`, yazarlar: **Mark Stanley, Alexander Brevig**, lisans: `GPL 3.0`).
- **Özellik:** `pinMode`, `digitalRead` ve tuş sıçrama önleme (debounce) ayrıntılarını gizler; v3.0'dan beri çoklu tuş basımını destekler (`library.properties`).

## HD44780 16×2 LCD (datasheet verileri)
- **Hitachi HD44780U Datasheet PDF:** https://www.sparkfun.com/datasheets/LCD/HD44780.pdf
- **Arduino resmi LCD kılavuzu:** https://raw.githubusercontent.com/arduino/docs-content/main/content/learn/04.electronics/03.lcd-displays/lcd-displays.md (yayınlanan: https://docs.arduino.cc/learn/electronics/lcd-displays/)
- **Karakter ızgarası:** HD44780U CGROM'unda **208 adet `5 × 8` nokta** ve 32 adet `5 × 10` nokta olmak üzere toplam 240 karakter fontu vardır; ayrıca **8 adet kullanıcı tanımlı `5 × 8` özel karakter** CGRAM'a yazılabilir (`HD44780.pdf` s.1–2). 16×2 modüller 2 satır × 16 karakter gösterir.
- **4-bit vs 8-bit çalışma modu:** HD44780U hem 4-bit hem 8-bit veri yolunu destekler (`HD44780.pdf` s.1, s.39). Arduino `lcd-displays.md`: `4-bit` mod yalnızca `DB4–DB7` hatlarını kullanır (doğrudan bağlantıda 7 I/O pini gerekir, `8-bit` modda 11 pin gerekir). I2C sırt kartı da HD44780'i 4-bit modda sürer.
- **Kontrast potansiyometresi (`VO` / `V5`):** Doğrudan bağlantıda `+5V` ve `GND` arasına bağlanan **10 kΩ potansiyometrenin** orta ucu LCD'nin **3 numaralı `VO` kontrast pinine** bağlanır (`lcd-displays.md`). I2C sırt kartlarında bu ayar kartın arkasındaki mavi trimpot üzerinden yapılır.

## PCF8574 I2C sırt kartı (datasheet ve adresler)
- **Texas Instruments datasheet'leri:**
  - `PCF8574`: https://www.ti.com/lit/ds/symlink/pcf8574.pdf
  - `PCF8574A`: https://www.ti.com/lit/ds/symlink/pcf8574a.pdf
- **NXP ürün sayfası:** https://www.nxp.com/products/interfaces/i2c-bus-controllers-and-bridges/remote-io-expanders/remote-8-bit-io-expander-for-i2c-bus-with-interrupt:PCF8574_PCF8574A
- **Çalışma gerilimi ve işlev:** `2.5 V – 6 V` beslemeli, I2C (`SDA`/`SCL`) üzerinden 8 bitlik paralel G/Ç (`P0–P7`) genişleticidir (`pcf8574a.pdf` s.1).
- **Neden `0x27` ve `0x3F` diye iki yaygın adres var?**
  - Üreticiler aynı kart tasarımında iki farklı yonga kodu kullanır: **`PCF8574`** ve **`PCF8574A`**.
  - **`PCF8574`** yongasının sabit üst 4 adres biti `0100`dır; `A2, A1, A0` pinleriyle 7-bit I2C adresi **`0x20 – 0x27`** arasındadır (TI `pcf8574.pdf` s.14 tablosunda 8-bit yazma/okuma adresleri `0x40–0x4F` olarak verilir). `A2=A1=A0=H` iken 7-bit adres **`0x27`** olur.
  - **`PCF8574A`** yongasının sabit üst 4 adres biti `0111`dir; `A2, A1, A0` pinleriyle 7-bit I2C adresi **`0x38 – 0x3F`** arasındadır (TI `pcf8574a.pdf` s.14 tablosunda 8-bit `0x70–0x7F`). `A2=A1=A0=H` iken 7-bit adres **`0x3F`** olur.
  - Sırt kartlarında `A0/A1/A2` pedleri varsayılan olarak lehimlenmemiş (`HIGH`) geldiğinden karttaki yongaya göre adres **`0x27`** veya **`0x3F`** çıkar.

## `LiquidCrystal_I2C` kütüphanesi ve fork farkları (`init()` vs `begin()`)
- **Library Manager kaydı (`LiquidCrystal I2C`):** https://www.arduinolibraries.info/libraries/liquid-crystal-i2-c
  - Library Manager'daki adı **`LiquidCrystal I2C`**, `library.properties` içindeki adı `LiquidCrystal_I2C`, yazarı **Frank de Brabander**, sürdürücüsü **Marco Schwartz** (repo bağlantıları: `https://github.com/johnrickman/LiquidCrystal_I2C` ve `https://github.com/marcoschwartz/LiquidCrystal_I2C`).
- **`init()` ve `begin()` farkı (kaynak kodlardan doğrulandı):**
  - **`johnrickman/LiquidCrystal_I2C` & `marcoschwartz/LiquidCrystal_I2C`** (`https://raw.githubusercontent.com/johnrickman/LiquidCrystal_I2C/master/LiquidCrystal_I2C.h` , `https://raw.githubusercontent.com/marcoschwartz/LiquidCrystal_I2C/master/LiquidCrystal_I2C.cpp`): Kurucuda `(addr, cols, rows)` alır; **`void init()`** argümansızdır (içeride `Wire.begin()` çağırıp `begin(_cols, _rows)`'u çalıştırır), ayrıca `void begin(uint8_t cols, uint8_t rows, uint8_t charsize = LCD_5x8DOTS)` de vardır. Yaygın eğitimlerde `lcd.init(); lcd.backlight();` kullanılır.
  - **`fdebrabander/Arduino-LiquidCrystal-I2C-library`** (`https://raw.githubusercontent.com/fdebrabander/Arduino-LiquidCrystal-I2C-library/master/LiquidCrystal_I2C.h` , `.cpp`): **Yalnızca argümansız `void begin()`** metoduna sahiptir; `init()` metodu yoktur ve arka ışığı kurucuda varsayılan olarak açık ayarlar.
  - (Eski `NewliquidCrystal` gibi diğer çatallar ise `lcd.begin(16, 2)` kullanır.)

## `Wire` kütüphanesi, Uno I2C pinleri ve I2C Tarayıcı (Scanner)
- **`Wire` resmi referansı:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Wire.adoc , https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Wire/begin.adoc (yayınlanan: https://docs.arduino.cc/language-reference/en/functions/communication/Wire/)
- **Arduino Uno R3 I2C pinleri (`Wire.adoc`):**
  - Varsayılan I2C pinleri: **`A4 (SDA)`** ve **`A5 (SCL)`**.
  - `Wire.adoc` tablosu notu: `"I2C also available on the SDA / SCL pins (digital header)."` — yani Uno R3'te `AREF` pininin hemen yanındaki iki ekstra **`SDA` ve `SCL`** pini de içeriden `A4` ve `A5` ile aynı hatta bağlıdır.
- **`Wire.begin()`:** Parametresiz çağrıldığında denetleyici (controller) olarak I2C hattına katılır; adres verilirse **7-bit** adres kullanır (`begin.adoc`).
- **I2C Scanner (Adres Tarayıcı):** https://learn.adafruit.com/scanning-i2c-addresses/arduino (orijinal `https://playground.arduino.cc/Main/I2cScanner/` uyarlaması) — `1..126` arası 7-bit adreslere `Wire.beginTransmission(address)` + `Wire.endTransmission()` gönderip `0` (`ACK`) dönen adresi Seri Monitöre yazar; ekranın `0x27` mi `0x3F` mi olduğunu kesinleştirir.

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"I2C LCD'nin adresi her zaman `0x27`'dir" — YANLIŞ:** Kartta `PCF8574A` varsa adres **`0x3F`** olur (TI datasheet'leri); emin olmanın yolu I2C Scanner çalıştırmaktır.
- **"Uno'nun `AREF` yanındaki `SDA/SCL` pinleri `A4/A5`'ten bağımsız ikinci bir I2C portudur" — YANLIŞ:** Uno R3'te tek I2C donanım hattı vardır; o iki pin `A4/A5`'in fiziksel kopyasıdır (`Wire.adoc`). Yani I2C ekran kullanırken `A4` ve `A5` pinlerine başka dijital/analog sensör bağlanamaz!
- **"İnternetteki her `LiquidCrystal_I2C` kodunda `lcd.init()` veya `lcd.begin(16, 2)` birebir çalışır" — YANLIŞ:** Kütüphane çatallarına göre `init()` vs argümansız `begin()` vs `begin(16, 2)` değişir; Library Manager'daki `LiquidCrystal I2C` (`marcoschwartz`/`johnrickman`) kurulumunda `lcd.init()` kullanılır.
- **"LCD'ye güç verdim, hiç yazı çıkmıyorsa ekran bozuktur" — YANLIŞ:** I2C sırt kartındaki mavi kontrast trimpotu ayarlı değilse karakterler görünmez (`lcd-displays.md`: `VO` kontrast ayarı).

## Doğrulanmadı (Unverified)
- I2C sırt kartı takılı 16×2 LCD'nin arka ışığı açıkken çektiği kesin akım (mA): HD44780U mantık akımı düşük olsa da arka ışık LED akımı modülden modüle ve seri direnç değerine göre değiştiği için üretici modül datasheet'i olmadan tek bir mA rakamı verilmeyecek.
