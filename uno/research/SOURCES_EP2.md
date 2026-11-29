# Bölüm 2 (park sensörü: HC-SR04 + pasif buzzer + 3 LED) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## HC-SR04 ultrasonik mesafe sensörü (datasheet verileri)
İncelenen birincil datasheet / kullanıcı kılavuzları:
- **ElecFreaks HC-SR04 Datasheet** (SparkFun sunucusunda barındırılan klasik 5 V datasheet PDF): https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf
- **Handson Technology HC-SR04 Ultrasonic Sensor Module User Guide V2.0** (SKU: MDU-1014): https://www.handsontec.com/dataspecs/HC-SR04-Ultrasonic.pdf

Doğrulanmış teknik veriler:
- **Besleme gerilimi:** Klasik ElecFreaks datasheet'inde **5 V DC** (https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf). Handson V2.0 kılavuzunda ikinci nesil modül için **3.3 V – 5 V DC** belirtilir ve birinci nesil HC-SR04'lerin yalnızca **4.8 V – 5 V DC** aralığında çalıştığı not edilir (https://www.handsontec.com/dataspecs/HC-SR04-Ultrasonic.pdf). Uno'da doğrudan **5 V** hattına bağlanır.
- **Akım tüketimi:** Çalışma akımı **15 mA** (ElecFreaks & Handson). Durgun (quiescent) akım **< 2 mA** (Handson: https://www.handsontec.com/dataspecs/HC-SR04-Ultrasonic.pdf).
- **Ölçüm menzili:** Minimum **2 cm**, maksimum **4 m (400 cm)** (yaklaşık 1 inç – 13 fit) (her iki datasheet: https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf , https://www.handsontec.com/dataspecs/HC-SR04-Ultrasonic.pdf).
- **Ölçüm açısı (effective / measuring angle):** **15°** (ElecFreaks: `15 degree`, Handson: `15°`).
- **Tetikleme darbesi (Trig):** En az **10 µs** süreli HIGH (TTL) darbe verilir (her iki datasheet).
- **Ultrasonik patlama:** Tetiklemeden sonra modül otomatik olarak **8 darbelik 40 kHz** ultrasonik sinyal gönderir ve `Echo` pinini HIGH yapar (ElecFreaks: `"8 cycle burst of ultrasound at 40 kHz"`, Handson: `"8-cycles burst of ultrasound at 40KHz"`). *Not: ElecFreaks tablosunda yazım hatasıyla `"Working Frequency 40Hz"` yazar; aynı belgenin metin ve zamanlama diyagramında doğru değer **40 kHz** olarak geçer.*
- **Yankı sinyali (Echo):** `Echo` çıkışı, sesin gidiş-dönüş süresine ve dolayısıyla mesafeye **orantılı genişlikte** bir TTL darbesidir (her iki datasheet).
- **Mesafe formülü ve ses hızı:**
  - `mesafe (cm) = süre (µs) / 58` (veya inç için `µs / 148`), ya da `mesafe = yüksek_süre × ses_hızı / 2` (her iki datasheet).
  - ElecFreaks PDF'i ses hızını **340 m/s** alır; Handson V2.0 PDF'i 6. sayfada **340 m/s**, 9. sayfada ise 20 °C'de **343,4 m/s** (`0,0343 cm/µs`) olarak verir ve `0,0343 / 2 = 0,01715 = 1 / 58,31` hesabından `duration / 58` yaklaşıklığını türetir (https://www.handsontec.com/dataspecs/HC-SR04-Ultrasonic.pdf).
- **Önerilen ölçüm döngüsü:** Tetikleme sinyali ile yankı sinyalinin birbirine karışmaması için ölçümler arasında **en az 60 ms** (`> 60 ms`) döngü süresi önerilir (her iki datasheet).
- **Hedef yüzey şartı (datasheet uyarısı):** İyi ölçüm için hedefin yüzey alanı **≥ 0,5 m²** ve mümkün olduğunca düz olmalıdır (ElecFreaks s.3, Handson s.6). ElecFreaks s.3 ayrıca canlı bağlantı yapılacaksa önce GND'nin bağlanmasını önerir.

## Arduino resmi referans sayfaları
*(Not: `docs.arduino.cc/language-reference/...` sayfalarının birincil kaynak metinleri resmi `arduino/reference-en` deposunda tutulur; ikisi de kontrol edildi.)*

### `pulseIn()`
- **Sayfa:** https://docs.arduino.cc/language-reference/en/functions/advanced-io/pulseIn/
- **Birincil kaynak:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Advanced%20IO/pulseIn.adoc
- Pindeki bir `HIGH` veya `LOW` darbenin süresini okur; örneğin `HIGH` seçilirse pinin `LOW`'dan `HIGH`'a çıkmasını bekler, zamanlamayı başlatır ve `LOW`'a dönünce durdurur.
- **Dönüş birimi ve tipi:** **Mikrosaniye (µs)** cinsinden `unsigned long`. Süre aşımı içinde tam darbe gelmezse **0** döner. **10 µs ile 3 dakika** arası darbelerde çalışır.
- **`timeout` parametresi (isteğe bağlı):** Darbenin **başlamasını** beklemek için **mikrosaniye** cinsinden üst sınır (`unsigned long`); **varsayılan değer 1 saniye** (`1.000.000 µs`). İsteğe bağlı `timeout` verilmesi kodun daha hızlı çalışmasını sağlar.

### `tone()` ve `noTone()`
- **Sayfalar:** https://docs.arduino.cc/language-reference/en/functions/advanced-io/tone/ , https://docs.arduino.cc/language-reference/en/functions/advanced-io/noTone/
- **Birincil kaynaklar:**
  - https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Advanced%20IO/tone.adoc
  - https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Advanced%20IO/noTone.adoc
  - https://raw.githubusercontent.com/arduino/ArduinoCore-avr/master/cores/arduino/Tone.cpp
  - https://raw.githubusercontent.com/bhagman/Tone/master/README.md (`tone.adoc` içinden doğrudan bağlantılı teknik notlar)
- **`tone(pin, frequency)` / `tone(pin, frequency, duration)`:** Belirtilen frekansta (**Hz**, `unsigned int`) **%50 görev döngülü kare dalga** üretir; isteğe bağlı `duration` **milisaniye (ms)** (`unsigned long`) cinsindendir, verilmezse `noTone(pin)` çağrılana kadar sürer.
- **Bloklayıcı değildir (non-blocking):** `duration` verilse bile `tone()` çağrısı hemen geri döner ve çizim (sketch) çalışmaya devam eder (`tone.adoc`).
- **Tek ton sınırı:** Aynı anda yalnızca bir ton üretilebilir. Başka bir pinde ton çalarken farklı bir pine `tone()` çağrısı etkisiz kalır; önce `noTone(pin)` çağrılmalıdır. Aynı pinde çağrılırsa frekansı günceller (`tone.adoc`, `noTone.adoc`).
- **Minimum frekans:** **31 Hz** altındaki tonlar üretilemez (`tone.adoc`; 16 MHz'de 8-bit zamanlayıcı alt sınırı, `bhagman/Tone` README).
- **Zamanlayıcı ve PWM uyarısı (pin 3 ve pin 11):** `"Use of the tone() function will interfere with PWM output on pins 3 and 11 (on boards other than the Mega)."` (`tone.adoc`). Arduino Uno'da (ATmega328P) çekirdek `Tone.cpp` **Timer 2**'yi kullanır (`tone_pin_to_timer_PGM[] = { 2 }`, `AVAILABLE_TONE_PINS 1`); bu da pin **3** ve pin **11**'deki PWM (`analogWrite()`) çıkışını bozar. Park sensöründe LED'leri PWM ile pin 3/11'de sürmemek (ya da yalnızca dijital HIGH/LOW kullanmak) bu nedenle önemlidir.

### `millis()`
- **Sayfa:** https://docs.arduino.cc/language-reference/en/functions/time/millis/
- **Birincil kaynak:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Time/millis.adoc
- Program başladığından beri geçen süreyi **milisaniye** (`unsigned long`) olarak döndürür.
- Yaklaşık **49–50 gün** sonra taşar (overflow olup `0`'a döner). Karşılaştırmalarda `int` veya işaretli `long` yerine **`unsigned long`** kullanılmalıdır (`millis.adoc`).
- 16 MHz AVR kartlarda (Uno dahil) **Timer 0** kullanır; kesme her `1,024 ms`'de bir saydığı için 41–42 tikte bir `2` artarak kendini eşzamanlar (bazı tekil milisaniye değerleri atlanabilir).

## Arduino resmi "Ping" ultrasonik örneği
- **Sayfa:** https://docs.arduino.cc/built-in-examples/sensors/Ping/
- **Birincil kaynaklar:**
  - https://raw.githubusercontent.com/arduino/docs-content/main/content/built-in-examples/06.sensors/Ping/Ping.md
  - https://raw.githubusercontent.com/arduino/arduino-examples/main/examples/06.Sensors/Ping/Ping.ino
- Resmi örnek **Parallax PING))) (`SEN136B5B`)** içindir; 3 bacaklıdır (`+5V`, `GND`, tek `SIG` pini — dijital pin 7).
- **HC-SR04 ile farkı:** `Ping.ino` aynı pini `OUTPUT` yapıp **2 µs LOW + 5 µs HIGH** ile tetikler, sonra aynı pini `INPUT` yapıp `pulseIn(pingPin, HIGH)` okur. **HC-SR04** ise `Trig` ve `Echo` için **iki ayrı pin** kullanır ve en az **10 µs HIGH** tetikleme ister.
- `Ping.ino` mesafe hesabı: `microsecondsToCentimeters(duration)` fonksiyonu `microseconds / 29 / 2` kullanır (açıklamasında `340 m/s` = `29 µs/cm`, gidiş-dönüş için `/ 2`; yani `µs / 58` ile aynı mantık), döngü sonunda `delay(100)` bekler.

## Pasif vs aktif buzzer
- **Birincil kaynaklar (SunFounder dokümantasyonu):**
  - https://docs.sunfounder.com/projects/kepler-kit/en/latest/component/component_buzzer.html
  - https://docs.sunfounder.com/projects/ultimate-sensor-kit/en/latest/components_basic/26-component_buzzer.html
- **Aktif buzzer:** İçinde **dahili osilatör (titreşim kaynağı)** bulunur; yalnızca DC gerilim verildiğinde (ör. `digitalWrite(..., HIGH)`) kendi sabit frekansında ses çıkarır. Genellikle üstü/arkası siyah bant veya kapakla kapalıdır.
- **Pasif buzzer:** İçinde **dahili osilatör yoktur**; doğrudan DC gerilim verildiğinde ötmez. Ses üretmek için mikrodenetleyiciden gelen harici bir alternatif/kare dalga sinyali (Arduino'da `tone()`, tipik olarak **2 kHz – 5 kHz** arası) ile içindeki piezoelektrik kristalin titreştirilmesi gerekir; sinyal frekansını değiştirerek perdeyi (notayı/tonu) değiştirebiliriz.

## 220 Ω LED direnci kuralı (Arduino Blink)
- **Sayfa:** https://docs.arduino.cc/built-in-examples/basics/Blink/
- **Birincil kaynak:** https://raw.githubusercontent.com/arduino/docs-content/main/content/built-in-examples/01.basics/Blink/Blink.md
- Harici LED bağlarken dijital pin → **220 Ω direnç** → LED'in uzun bacağı (**anot**, `+`), kısa bacağı (**katot**, `-`) → `GND` bağlanır.
- Direnç, Ohm Yasası (`V = I·R`) ile akımı sınırlar (5 V kartlarda LED ileri gerilimi kırmızı için tipik `1,8 – 2,2 V` düşüldükten sonra); böylece **hem LED'in hem Arduino çıkış pininin zarar görmesini önler**. 5 V kartlarda `1 kΩ`'a kadar olan dirençlerle de LED görünür kalır.

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"Kumaş, yastık, sünger gibi yumuşak şeyleri de duvar gibi ölçer" — YANLIŞ:** Yumuşak, gözenekli veya düzensiz yüzeyler (kumaş, peluş, sünger) ses dalgalarını yansıtmak yerine **soğurur**; HC-SR04 bu nesneleri hiç göremeyebilir veya kararsız ölçer (https://lastminuteengineers.com/arduino-sr04-ultrasonic-sensor-tutorial/).
- **"Her açıdaki veya çok ince/küçük her nesneyi kesin görür" — YANLIŞ:** Sensörün etkin ölçüm konisi **15°** ile sınırlıdır; sığ açıyla duran düz yüzeyler sesi sensörden uzağa sektirir, çok küçük nesneler yeterli yankı döndürmez, yere yakın montajda zeminden sekip yanlış okuma yapabilir (https://lastminuteengineers.com/arduino-sr04-ultrasonic-sensor-tutorial/ ; ayrıca datasheet'ler güvenilir ölçüm için **≥ 0,5 m²** düz yüzey önerir).
- **"Her ortamda 3 mm kesin doğrulukla ölçer" — YANLIŞ:** Datasheet'teki `3 mm` (`± 3 mm`) değeri ideal büyük düz yüzey koşulunu anlatır; ses hızı sıcaklığa bağlı değişir (`340 m/s` vs 20 °C'de `343,4 m/s`, `µs / 58` ise `58,31`'in yuvarlamasıdır — https://www.handsontec.com/dataspecs/HC-SR04-Ultrasonic.pdf), ayrıca sıcaklık telafisi yapılmazsa ortam sıcaklığı değiştikçe hata artar.
- **"Bütün HC-SR04 modülleri 3.3 V ile de 5 V ile de aynı çalışır" — YANLIŞ:** Klasik HC-SR04 datasheet'i yalnızca **5 V DC** belirtir (https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf); yalnızca V2.0 gibi yeni revizyonlar `3.3 V – 5 V` destekler (https://www.handsontec.com/dataspecs/HC-SR04-Ultrasonic.pdf).
- **"Arduino'nun Ping örneğiyle HC-SR04 birebir aynı kablolanır" — YANLIŞ:** Resmi `Ping.ino` örneği 3 pinli (`SIG`) Parallax PING))) içindir ve `5 µs` darbe yollar; HC-SR04 ise ayrı `Trig` ve `Echo` pinleri kullanır ve **≥ 10 µs** tetikleme ister (https://docs.arduino.cc/built-in-examples/sensors/Ping/ , https://cdn.sparkfun.com/datasheets/Sensors/Proximity/HCSR04.pdf).
- **"`tone()` kullanırken pin 3 ve 11'de LED parlaklığını `analogWrite()` ile sorunsuz kısabiliriz" — YANLIŞ:** `tone()` Uno'da Timer 2'yi kullandığı için pin 3 ve 11'deki PWM çıkışını bozar (https://docs.arduino.cc/language-reference/en/functions/advanced-io/tone/).

## Doğrulanmadı (Unverified)
- Başlangıç setlerindeki çıplak veya modül tipi pasif piezo buzzerların kesin çalışma akımı (mA): modelden modele ve seri direnç olup olmamasına göre değiştiği için üretici datasheet'i olmadan tek bir mA sayısı verilmeyecek (`bhagman/Tone` README doğrudan hoparlör bağlanırken seri direnç — ör. 1 kΩ — önerir: https://raw.githubusercontent.com/bhagman/Tone/master/README.md).
- Ses hızının sıcaklıkla değişim katsayısı (`331,3 + 0,606 × T` m/s formülü): bu oturumda birincil fizik referansından doğrulanmadığı için videoda kesin katsayı formülü olarak söylenmeyecek; yalnızca ses hızının sıcaklıkla değiştiği ve 20 °C'de `343,4 m/s` olduğu (Handson V2.0 PDF) kullanılacak.
