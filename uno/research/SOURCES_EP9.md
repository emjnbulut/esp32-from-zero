# Bölüm 9 (kumandalı lamba: 38 kHz IR alıcı + NEC protokolü + RGB LED) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## 38 kHz IR alıcı modülü (TSOP ailesi / VS1838B)
- **Vishay `TSOP38238` / `TSOP384..` Datasheet (PDF):** https://www.vishay.com/docs/82491/tsop382.pdf
- **Vishay `TSOP4838` / `TSOP48..` Datasheet (PDF):** https://www.vishay.com/docs/82459/tsop48.pdf
- Doğrulanmış teknik veriler:
  - **Taşıyıcı frekansı:** **38 kHz** (ör. `TSOP38238`, `TSOP4838`; başlangıç setlerindeki `VS1838B` modülleri de aynı 38 kHz taşıyıcı ailesindendir).
  - **Çıkış tipi (Active Low):** Demodüle edilmiş çıkış **aktif düşük (active low)**tur (`tsop382.pdf` s.3 Fig. 1 `"Output Active Low"`); yani boşta `HIGH` bekler, 38 kHz IR darbesi algıladığında çıkışı `LOW` (`≤ 100 mV`) çeker.
  - **Besleme gerilimi ve akım:** `TSOP382..` serisi **`2.0 V – 5.5 V`**, tipik akım **`0.35 mA`** (`tsop382.pdf` s.1, s.3). İçerisinde PIN fotodiyot, bant geçiren filtre, AGC ve demodülatör tek pakette bulunur (`s.1`).
  - **Pin dizilimi (`TSOP382` / `TSOP48`):** `1 = OUT`, `2 = GND`, `3 = VS (VCC)` (`tsop382.pdf` s.2). *(Not: Hazır PCB'li hobby IR alıcı modüllerde pin sırası üreticiye göre değişebildiği için kartın üzerindeki `S / GND / VCC` veya `- / + / S` etiketlerine bakılmalıdır.)*

## NEC kızılötesi (IR) protokolü
- **Vishay resmi uygulama notu (`Data Formats for IR Remote Control`, PDF):** https://www.vishay.com/docs/80071/dataform.pdf (s.2–3)
- **SB-Projects NEC teknik belgesi:** https://www.sbprojects.net/knowledge/ir/nec.php
- Doğrulanmış protokol yapısı:
  - **Taşıyıcı frekansı:** **38 kHz** (`dataform.pdf` s.2).
  - **Başlangıç (Leader) kodu:** **`9 ms`**'lik AGC patlaması (burst) + ardından **`4,5 ms`** boşluk (`space`) (`dataform.pdf` s.2, `sbprojects.net`).
  - **32 bitlik veri çerçevesi (LSB ilk):** Ardından toplam **32 bit** gönderilir: **`8-bit Adres` + `8-bit terslenmiş Adres` + `8-bit Komut` + `8-bit terslenmiş Komut`** (darbe mesafesi modülasyonu: `0` biti = `562,5 µs` darbe + `562,5 µs` boşluk [`1,125 ms`]; `1` biti = `562,5 µs` darbe + `1,6875 ms` boşluk [`2,25 ms`]; sonda `560/562,5 µs` durdurma darbesi) (`dataform.pdf` s.2, `sbprojects.net`).
  - **Tekrar kodu (Repeat code):** Tuşa basılı tutulduğunda tam 32-bit mesaj yeniden gönderilmez; her **`~108–110 ms`**'de bir yalnızca **`9 ms` darbe + `2,25 ms` boşluk + `560 µs` darbe** gönderilir (`dataform.pdf` s.2–3, `sbprojects.net`).

## `IRremote` kütüphanesi (`Arduino-IRremote`) — v2 → v3+ API ve zamanlayıcı çakışması
- **Resmi depo, README ve zamanlayıcı dosyası:**
  - https://github.com/Arduino-IRremote/Arduino-IRremote
  - https://raw.githubusercontent.com/Arduino-IRremote/Arduino-IRremote/master/library.properties
  - https://raw.githubusercontent.com/Arduino-IRremote/Arduino-IRremote/master/README.md
  - https://raw.githubusercontent.com/Arduino-IRremote/Arduino-IRremote/master/changelog.md
  - https://raw.githubusercontent.com/Arduino-IRremote/Arduino-IRremote/master/src/private/IRTimer.hpp
  - https://www.arduinolibraries.info/libraries/i-rremote
- **Library Manager adı ve sürümü:** Adı **`IRremote`** (`shirriff, z3t0, ArminJo`; sürdürücü: **Armin Joachimsmeyer**). Library Manager indeksinde **`v4.7.1`** (`2026-04-08`), GitHub `master` dalında ise **`v5.0.0`** mevcuttur (`arduinolibraries.info`, `library.properties`).
- **v2 ile v3+/v4/v5 arasındaki kritik API farkı (`README.md`, `changelog.md`):**
  - Eski v2 eğitimlerindeki `#include <IRremote.h>`, `IRrecv irrecv(pin);`, `decode_results results;`, `irrecv.enableIRIn();`, `irrecv.decode(&results)` ve `results.value` çağrıları v3+ sürümlerinde değişmiştir (`v5.0.0` eski uyumluluk katmanını tamamen kaldırmıştır: `"Version 5 is a fresh start. It removes all the code for backward compatibility as well as all deprecated functions"` — `README.md`).
  - **Güncel v3+/v4/v5 API (`README.md`):**
    - `#include <IRremote.hpp>`
    - `IrReceiver.begin(pin, USE_DEFAULT_FEEDBACK_LED_PIN, ENABLE_LED_FEEDBACK);`
    - `if (IrReceiver.decode()) { ... IrReceiver.decodedIRData.command ... IrReceiver.resume(); }`
    - `IrReceiver.decodedIRData` içinde `protocol`, `address`, `command`, `flags` (ör. tekrar kodu) ve `decodedRawData` alanları yer alır.
- **Uno'da zamanlayıcı (`Timer 2`) ve PWM pin çakışması (`README.md` & `IRTimer.hpp`):**
  - `IRremote` alıcıda `50 µs`'lik örnekleme kesmesi için donanım zamanlayıcısı kullanır ve uyarır: **`"Be aware that the hardware timer used for receiving should not be used for analogWrite()!"`** (`README.md`).
  - Uno (`ATmega328`) tablosu (`README.md` ve `IRTimer.hpp`): varsayılan olarak **Timer 2** (`IR_USE_AVR_TIMER2`) kullanılır; bu yüzden **`analogWrite()` PWM çıkışı pin `3` ve `11`'de çakışır / çalışmaz!**
  - *(İstenirse `#include <IRremote.hpp>` öncesinde `#define IR_USE_AVR_TIMER1` ile Timer 1'e geçilebilir, fakat o zaman da pin **`9` ve `10`** PWM'i devre dışı kalır; veya yalnızca NEC/Onkyo/FAST için zamanlayıcı kullanmayan `TinyIRReceiver.hpp` tercih edilebilir — `README.md`, `IRTimer.hpp`.)*

## RGB LED (ortak katot vs ortak anot) ve Uno `analogWrite()` PWM pinleri
- **RGB LED kaynağı:** https://arduinogetstarted.com/tutorials/arduino-rgb-led
- **Resmi `analogWrite()` referansı:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Analog%20IO/analogWrite.adoc (yayınlanan: https://docs.arduino.cc/language-reference/en/functions/analog-io/analogWrite/)
- **Ortak katot (Common Cathode) vs Ortak anot (Common Anode):**
  - RGB LED içinde tek kılıfta 3 ayrı LED (`R`, `G`, `B`) ve 4 bacak bulunur; her renk kanalına seri akım sınırlama direnci (ör. `220 Ω`, bkz. `SOURCES_EP2.md`) bağlanır (`arduinogetstarted.com`).
  - **Ortak katot:** Ortak bacak **`GND`**'ye bağlanır; `analogWrite(pin, 0..255)` değeri arttıkça o renk parlar.
  - **Ortak anot:** Ortak bacak **`+5V`**'a bağlanır; mantık terstir (`analogWrite(pin, 0)` en parlak, `255` sönük olur).
- **Uno R3 `analogWrite()` PWM pinleri (`analogWrite.adoc`):** **`3, 5, 6, 9, 10, 11`** (`490 Hz`; pin `5` ve `6`: `980 Hz`).
- **Bölüm 9 için kritik pin seçimi:** `IRremote` varsayılan olarak **Timer 2**'yi (`3` ve `11`) işgal ettiği için RGB LED'in 3 kanalı **`5, 6, 9`** veya **`6, 9, 10`** gibi pinlere bağlanmalı, **pin `3` ve `11` kullanılmamalıdır**!

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"Eski YouTube/blog kodlarındaki `irrecv.decode(&results)` her IRremote sürümünde çalışır" — YANLIŞ:** Library Manager'dan güncel `IRremote` (`v4.x` / `v5.x`) kurulduğunda v2 API'si kırılır veya `v5`'te tamamen kaldırılmıştır; `IrReceiver.begin / decode / decodedIRData / resume` kullanılmalıdır (`README.md`).
- **"IR kumandada bir tuşa basılı tutunca aynı 32 bitlik kod tekrar tekrar gelir" — YANLIŞ:** NEC protokolünde basılı tutarken tam veri yerine her `~108–110 ms`'de bir **repeat code** (`9 ms` + `2.25 ms` + `560 µs`) gelir (`dataform.pdf`, `sbprojects.net`).
- **"RGB LED'i Uno'da `3, 5, 6` PWM pinlerine takıp yanında `IRremote` kullanabiliriz" — YANLIŞ:** `IRremote` varsayılan Timer 2'yi aldığı için pin **`3` ve `11`**'de `analogWrite()` bozulur (`README.md`, `IRTimer.hpp`).
- **"IR alıcı çıkışı sinyal gelince `HIGH` olur" — YANLIŞ:** TSOP/VS1838B çıkışı **aktif düşük (`active low`)**tur (`tsop382.pdf` Fig. 1).

## Doğrulanmadı (Unverified)
- Başlangıç setlerindeki isimsiz siyah plastik IR kumandanın kesin protokolü ve tuş kodları: çoğu ucuz kit kumandası NEC protokolü kullansa da adres/komut değerleri satıcıdan satıcıya değişebildiği için önceden sabit hex kodu ezberlenmez, kod okuyucu örnekle (`IrReceiver.decodedIRData.command`) okunup yazılır.
- `VS1838B` özel üretici PDF'i bu oturumda doğrudan açılmadı (yalnızca arama özeti görüldü); bu nedenle fiziksel elektriksel değerler için birincil olarak açılıp okunan Vishay **`TSOP38238`** / **`TSOP4838`** datasheet'leri kaynak gösterildi.
