# Bölüm 7 (8×8 yılan oyunu: MAX7219 LED matris + analog joystick) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## `tone()` ve buzzer yeniden kullanımı
- Oyun sesleri için pasif buzzer ve `tone()` kuralları (Uno'da Timer 2 / pin 3 ve 11 PWM etkisi) için bkz. [SOURCES_EP2.md](SOURCES_EP2.md).

## MAX7219 LED sürücü (Analog Devices / Maxim resmi datasheet)
- **Resmi Datasheet PDF:** https://www.analog.com/media/en/technical-documentation/data-sheets/MAX7219-MAX7221.pdf
- Doğrulanmış teknik veriler:
  - **Ne sürer?** Ortak katotlu (common-cathode) 8 haneye kadar 7-segment ekranları veya **8×8 matris (64 bağımsız LED)** süren seri giriş/çıkışlı LED sürücüdür (`MAX7219-MAX7221.pdf` s.1).
  - **Seri arayüz:** `DIN`, `CLK`, `LOAD (CS)` (ve zincirleme bağlantı için `DOUT`) uçlarıyla 4 telli seri arayüz üzerinden `10 MHz`'e kadar hızda haberleşir (`s.1, s.3`).
  - **Besleme gerilimi:** **`4.0 V – 5.5 V`** (`Operating Supply Voltage V+`, `s.2`).
  - **`ISET` direnci (`RSET`):** `V+` ile `ISET` (pin 18) arasına bağlanan tek bir harici direnç tüm LED'lerin tepe akımını belirler (`I_SEG ≈ 100 × I_ISET`). Önerilen minimum `RSET` değeri **`9.53 kΩ`** olup segment tepe akımını **`40 mA`** olarak ayarlar (`s.2, s.8`).
  - **Parlaklık (Intensity) yazmacı:** Adres `0xXA` üzerinden dahili PWM ile **16 kademeli** dijital parlaklık kontrolü sunar (`0xX0` = `1/32` minimumdan `0xXF` = `31/32` maksimuma kadar görev döngüsü, `s.8–9`).
  - **Akım çekimi:** Tüm segmentler açık ve `I_SEG = 40 mA` iken tipik besleme akımı **`330 mA`**'dir (`s.2`); çoklu matris zincirlenirken harici 5 V besleme gerekir.

## Yaygın MAX7219 8×8 LED matris modülü
- **Güvenilir kaynak:** https://lastminuteengineers.com/max7219-dot-matrix-arduino-tutorial/
- **Pinler:** `VCC`, `GND`, `DIN`, `CS`, `CLK` (ve zincirleme `DOUT` çıkışı). Tek modül Uno'nun `5V` pininden düşük/orta parlaklıkta çalışabilse de yüksek parlaklıkta veya birden fazla modül zincirlendiğinde ayrı 5 V kaynak önerilir (`lastminuteengineers.com`).

## `LedControl` kütüphanesi (Eberhard Fahle)
- **Resmi depo ve özellikler:** https://raw.githubusercontent.com/wayoda/LedControl/master/README.md , https://raw.githubusercontent.com/wayoda/LedControl/master/library.properties
- **Arduino Library Manager kaydı:** https://www.arduinolibraries.info/libraries/led-control
- **Library Manager adı:** **`LedControl`** (`v1.0.6`, yazar: **Eberhard Fahle**, URL: `http://wayoda.github.io/LedControl/`). Hem 8×8 LED matrisleri hem zincirlenmiş (daisy-chained) birden çok MAX7219'u destekler (`library.properties`).

## Analog joystick modülü ve `analogRead()` (10-bit ADC)
- **Joystick modülü kaynağı:** https://arduinogetstarted.com/tutorials/arduino-joystick
- **Resmi `analogRead()` referansı:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Analog%20IO/analogRead.adoc (yayınlanan: https://docs.arduino.cc/language-reference/en/functions/analog-io/analogRead/)
- **Yapısı:** Birbirine dik yerleştirilmiş **iki potansiyometre** (X ve Y ekseni) ve bir **basma düğmesinden (`SW`)** oluşur; modülde **5 pin** vardır (`GND`, `VCC`, `VRx`, `VRy`, `SW`).
- **Uno'da `analogRead()` ve 10-bit ADC (`analogRead.adoc`):** Uno R3'te **`A0–A5`** pinleri **10-bit ADC** kullanır; `0–5 V` giriş gerilimini **`0–1023`** arası tam sayılara dönüştürür (adım başına `~4,9 mV`, okuma süresi `~100 µs`). Joystick ortadayken her iki eksen yaklaşık orta değer (`~512` civarı) verir.

## `random()` ve `randomSeed()` (bağlı olmayan analog pin hilesi)
- **Resmi referanslar:**
  - https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Random%20Numbers/random.adoc
  - https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Random%20Numbers/randomSeed.adoc
- **`random(min, max)`:** `[min, max - 1]` aralığında sözde-rastgele (`pseudo-random`) `long` sayı üretir (`random.adoc`).
- **Neden boş analog pin okunur?** `randomSeed()` çağrılmazsa her açılışta **aynı sözde-rastgele dizi** üretilir (`randomSeed.adoc`). Resmi `random.adoc` örneği bunu çözmek için `setup()` içinde `randomSeed(analogRead(0));` kullanır ve şöyle açıklar: `"if analog input pin 0 is unconnected, random analog noise will cause the call to randomSeed() to generate different seed numbers each time the sketch runs."` (`random.adoc`, `randomSeed.adoc`).

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"8×8 LED matrisi sürmek için Arduino'dan 16 ayrı pin çekmemiz gerekir" — YANLIŞ:** MAX7219 tarama ve akım sürmeyi kendi yapar; Arduino'dan yalnızca 3 sinyal pini (`DIN`, `CS`, `CLK`) yeterlidir (`MAX7219-MAX7221.pdf`, `lastminuteengineers.com`).
- **"Zincirlenmiş 4'lü MAX7219 matrisi son parlaklıkta Uno USB 5 V pininden sorunsuz besleyebiliriz" — YANLIŞ:** Tek MAX7219 tam parlaklıkta `330 mA` civarı çekebilir (`MAX7219-MAX7221.pdf` s.2); çoklu modüllerde `1 A`'e kadar çıkabileceğinden (`lastminuteengineers.com`) USB sınırı (`500 mA`) aşılır, harici 5 V veya düşük `setIntensity` gerekir.
- **"`random(0, 8)` 8 sayısını da üretebilir" — YANLIŞ:** Üst sınır (`max`) hariçtir (`exclusive`); `0` ile `7` arası üretir (`random.adoc`).

## Doğrulanmadı (Unverified)
- Başlangıç setlerindeki isimsiz KY-023 joystick modülünün merkezdeki tam ölü bölge (deadzone) aralığı (ör. `512 ± 50`): potansiyometre toleransı modülden modüle değiştiği için tek bir sabit rakam evrensel kural olarak verilmeyecek (`arduinogetstarted.com` da gerçek yön ve değerlerin test koduyla okunmasını önerir).
