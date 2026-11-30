# Bölüm 6 (kartlı kapı kilidi: RC522 RFID + MIFARE Classic 1K) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## Servo yeniden kullanımı
- Kapı kilidi mekanizmasındaki SG90 mikro servo için bkz. [SOURCES_EP3.md](SOURCES_EP3.md).

## MFRC522 yongası (NXP resmi datasheet verileri)
- **NXP MFRC522 Product Data Sheet (Rev. 3.9, PDF):** https://www.nxp.com/docs/en/data-sheet/MFRC522.pdf
- **HandsOn RC522 modül kısa veri sayfası (PDF):** https://www.handsontec.com/dataspecs/RC522.pdf
- Doğrulanmış teknik özellikler:
  - **Çalışma frekansı:** **13,56 MHz** temassız iletişim (`MFRC522.pdf` s.2–3).
  - **Besleme gerilimi:** **2,5 V – 3,3 V** (Tablo 151 `Operating conditions` s.74: `Min 2.5 V, Typ 3.3 V, Max 3.6 V`; s.3 Dipnot 1: `"Supply voltages below 3 V reduce the performance in, for example, the achievable operating distance."`).
  - **Akım tüketimi:** Tipik çalışma sırasında toplam akım `< 100 mA` (`MFRC522.pdf` s.3 Dipnot 7); RC522 modül belgesinde tipik çalışma akımı **13–26 mA**, güç tasarruf (power-down) modunda **5–10 µA** (`MFRC522.pdf` s.3, `RC522.pdf` s.1).
  - **Host arayüzleri:** **SPI** (**10 Mbit/s**'ye kadar), **I2C** (400 kBd / 3400 kBd), **RS232 UART** (`MFRC522.pdf` s.2). Yaygın Arduino RC522 modülleri SPI için kablolanmıştır.
  - **Tipik okuma mesafesi:** Okuma/Yazma modunda anten boyutuna ve ayarına bağlı olarak **50 mm'ye kadar (up to 50 mm)** (`MFRC522.pdf` s.2: `"Typical operating distance in Read/Write mode up to 50 mm depending on the antenna size and tuning"`).
  - **Giriş pini gerilim sınırı (Limiting values, Tablo 150 s.74):** Tüm dijital giriş pinlerinde maksimum giriş gerilimi **`VDD(PVDD) + 0.5 V`** (mutlak tavan `+4.0 V` — `MFRC522.pdf` s.74).

## RC522 modül pin dizilimi ve 3.3 V besleme UYARISI
- **Kaynaklar:** https://lastminuteengineers.com/how-rfid-works-rc522-arduino-tutorial/ , https://raw.githubusercontent.com/miguelbalboa/rfid/master/examples/ChangeUID/ChangeUID.ino
- **8 pinli modül sırası:** **`SDA (SS)`**, **`SCK`**, **`MOSI`**, **`MISO`**, **`IRQ`**, **`GND`**, **`RST`**, **`3.3V`** (Uno'da tipik olarak `SDA->D10`, `SCK->D13`, `MOSI->D11`, `MISO->D12`, `RST->D9`, `IRQ` boşta).
- **KRİTİK BESLEME UYARISI:** Modülün **`3.3V`** pini **yalnızca Arduino'nun `3.3V` pinine** bağlanmalıdır; **`5V` pinine bağlamak modüle kalıcı hasar verebilir** (`MFRC522.pdf` Tablo 150 mutlak maksimum besleme `+4.0 V`; `lastminuteengineers.com`: `"Be careful though—if you accidentally connect it to the 5V pin, you might permanently damage the module!"`).

## Arduino Uno SPI pinleri (resmi Arduino referansı)
- **`SPI` resmi referansı:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/SPI.adoc (yayınlanan: https://docs.arduino.cc/language-reference/en/functions/communication/SPI/)
- **Arduino Uno R3 SPI pinleri (`SPI.adoc` ve `ChangeUID.ino`):**
  - **`D10` = `SS` (`CS`)**
  - **`D11` = `MOSI` (`COPI`)**
  - **`D12` = `MISO` (`CIPO`)**
  - **`D13` = `SCK`**
  - (`MOSI`, `MISO`, `SCK` hatları Uno'nun 6 pinli **ICSP** başlığında da yer alır; `SPI` kütüphanesi `#include <SPI.h>` ile platformla birlikte hazır gelir — `SPI.adoc`.)

## `MFRC522` kütüphanesi (`miguelbalboa/rfid`)
- **Resmi depo ve README:** https://github.com/miguelbalboa/rfid , https://raw.githubusercontent.com/miguelbalboa/rfid/master/README.rst , https://raw.githubusercontent.com/miguelbalboa/rfid/master/library.properties
- **Arduino Library Manager kaydı:** https://www.arduinolibraries.info/libraries/mfrc522
- **Library Manager adı:** **`MFRC522`** (`v1.4.12`, `GithubCommunity`, lisans: `Unlicense`).
- **Bakım ve geliştirme durumu (`README.rst`):**
  - **`"The development by owner miguelbalboa has ended. Feature status: complete freeze; no function or API change. Code status: partial freeze... Maintenance status: sporadically."`**
  - İleri geliştirme için **`RFID_MFRC522v2`** (`https://github.com/OSSLibraries/Arduino_MFRC522v2`) önerilir; klasik `MFRC522` kütüphanesi eski derslerle uyumluluk için dondurulmuştur.
  - Ayrıca `README.rst` uyarısı: piyasadaki ucuz RC522 klon kartlarının kalitesi çok değişkendir; bazılarında yanlış/düşük kaliteli kondansatör veya arızalı yonga bulunabilir.

## MIFARE Classic 1K ve 4-bayt UID temelleri (NXP)
- **NXP MIFARE Classic EV1 1K Datasheet (`MF1S50YYX_V1.pdf`, Rev. 3.2):** https://www.nxp.com/docs/en/data-sheet/MF1S50YYX_V1.pdf
- **Doğrulanmış veriler (`MF1S50YYX_V1.pdf` s.1–2):**
  - **Frekans ve hız:** **13,56 MHz**, `106 kbit/s` veri hızı, ISO/IEC 14443 Type A uyumlu.
  - **Bellek yapısı:** **1 KB EEPROM** (`16 sektör × 4 blok × 16 bayt`).
  - **UID / NUID:** İki teslimat seçeneği vardır: **`7-byte UID`** veya **`4-byte NUID (Non-Unique Identifier)`** (`"Manufacturer programmed 7-byte UID or 4-byte NUID identifier for each device"`). Başlangıç setleriyle gelen beyaz kart ve mavi anahtarlıklar yaygın olarak **4 baytlık** kimlik döndürür.

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"RFID kartın UID'sini okumak yüksek güvenliklidir, kartlar kopyalanamaz" — YANLIŞ (KRİTİK GÜVENLİK UYARISI):** Yalnızca kartın UID'sine bakan kilitler **eğitim/hobi amaçlıdır, gerçek güvenlik sağlamaz**; çünkü UID'si değiştirilebilen ("UID changeable / magic") MIFARE kartlarla bir kartın UID'si kolayca klonlanabilir (`miguelbalboa/rfid` `README.rst`: `"Set the UID, write to sector 0, and unbrick Chinese UID changeable MIFARE cards"` ve doğrudan depodaki örnek: https://raw.githubusercontent.com/miguelbalboa/rfid/master/examples/ChangeUID/ChangeUID.ino). Ayrıca NXP `MF1S50YYX_V1.pdf` 4-baytlık kimliği doğrudan **"Non-Unique Identifier" (NUID)** olarak adlandırır.
- **"RC522 modülü 5 V'a bağlanabilir" — YANLIŞ:** 5 V besleme modülü yakabilir (`MFRC522.pdf` Tablo 150 max `+4.0 V`, `lastminuteengineers.com`).
- **"RC522'nin SPI iletişim pinleri kesinlikle 5 V toleranslıdır" — DİKKAT / DATASHEET'E AYKIRI:** Bazı bloglar (`lastminuteengineers.com`) pinlerin "5V tolerant" olduğunu yazsa da, resmi NXP **`MFRC522.pdf` Tablo 150 (s.74)** dijital giriş gerilimini **`VDD(PVDD) + 0.5 V`** (3,3 V beslemede `3,8 V`, mutlak max `4,0 V`) ile sınırlar! Kısa hobi denemelerinde dirençsiz çalışanlar olsa da datasheet'e uygun güvenli bağlantı için Uno'nun `5 V` çıkış pinlerinden (`MOSI`, `SCK`, `SS`, `RST`) RC522'ye seviye dönüştürücü veya gerilim bölücü kullanmak doğrudur.
- **"RC522 ile telefonun NFC'sini kapı kartı gibi okutabiliriz / kart emülasyonu yapabiliriz" — YANLIŞ:** `miguelbalboa/rfid` `README.rst`: `"Doesn't work: Communication with smart phone, Card emulation, Peer-to-peer, not supported by hardware."`

## Doğrulanmadı (Unverified)
- Başlangıç setindeki isimsiz RC522 klon kartının kendi üzerinde dahili bir seviye dönüştürücü / koruma diyotu olup olmadığı: devre şeması karttan karta değişebildiği için tüm klon kartlar adına tek bir çıkarım yapılamaz; tek güvence NXP MFRC522 datasheet Tablo 150 sınırlarıdır.
- Arduino Uno'nun `3.3V` pininin maksimum akım kapasitesinin iki veya daha fazla RC522 modülünü aynı anda beslemeye yetip yetmediği: Uno R3 resmi `tech-specs.yml` dosyasında `3.3V` pinine özel akım sınırı belirtilmemiştir (tek RC522 `13–26 mA` çeker, `miguelbalboa/rfid` ikiden fazla modül için zaten çoklayıcı gerektiğini not eder).
