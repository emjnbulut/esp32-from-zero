# Bölüm 10 (otomatik perde: 28BYJ-48 step motor + ULN2003 + LDR) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## 28BYJ-48 5 V step motor (datasheet ve dişli oranı gerçeği)
- **28BYJ-48 Datasheet PDF (Mouser / Welten):** https://www.mouser.com/datasheet/2/758/stepd-01-data-sheet-1143075.pdf
- **Teknik analiz ve rehberler:**
  - https://www.makerguides.com/28byj-48-stepper-motor-arduino-tutorial/
  - https://lastminuteengineers.com/28byj48-stepper-motor-arduino-tutorial/
  - https://cookierobotics.com/042/
- Doğrulanmış teknik veriler:
  - **Tip ve faz:** **5 V DC unipolar**, **4 fazlı** kalıcı mıknatıslı dişlili step motor (`stepd-01-data-sheet-1143075.pdf` s.1: `Rated voltage: 5VDC, Number of Phase: 4`). Sargı DC direnci `50 Ω ± 7% (25°C)`.
  - **Adım açısı ve 1/64 vs 1/63,68395 dişli oranı karışıklığı:**
    - Datasheet nominal olarak **`Stride Angle: 5.625° / 64`** ve **`Speed Variation Ratio: 1/64`** yazar (`stepd-01-data-sheet-1143075.pdf` s.1). Buna göre çıkış milinde 1 tam tur için nominal adım sayıları: **tam adım (full-step) modunda `2048` adım** (`32 × 64`), **yarım adım (half-step) modunda `4096` adım** (`64 × 64`) alınır (`lastminuteengineers.com`).
    - Ancak motoru söküp dişli sayılarını sayan Arduino topluluğu incelemelerinde yaygın plastik dişli kutusunun gerçek oranının **`63.68395:1`** olduğu bulunmuştur; bu da tam tur başına yaklaşık **`2038` (full-step)** / **`4076` (half-step)** adım eder (`makerguides.com`: `"They determined that the exact gear ratio is in fact 63.68395:1, which results in approximately 4076 steps per full revolution (in half step mode)"`).
    - *Not:* Üreticiden üreticiye dişli oranı değişebilir (`cookierobotics.com/042/` ve `makerguides.com`, `1/16` oranlı ~`512/513` adımlı Adafruit muadilleri gibi modellerin de bulunduğunu not eder).
  - **Akım çekimi ve neden Uno `5V` pininden uzun süre beslenmemeli:**
    - `lastminuteengineers.com`: tipik çalışma akımı **faz başına ~240 mA**'dir ve step motorlar dönmezken bile konumu tutmak için **tutma akımı (holding current)** çekmeye devam eder.
    - `makerguides.com`: `"It is possible to directly power the stepper motor from the 5 V output of the Arduino. This however, is not recommended. When the stepper motor draws too much current you can damage the Arduino."` (USB portu `500 mA` ile sınırlı olduğundan — bkz. [SOURCES_EP3.md](SOURCES_EP3.md) — uzun süreli perde hareketi ve tutma akımı için harici 5 V güç kaynağı kullanılmalıdır.)

## ULN2003 sürücü entegresi (TI resmi datasheet)
- **Texas Instruments `ULN2003A` Datasheet (PDF):** https://www.ti.com/lit/ds/symlink/uln2003a.pdf
- Doğrulanmış teknik veriler (`uln2003a.pdf` s.1):
  - **Darlington dizisi:** **7 adet NPN Darlington transistör çiftinden** oluşan yüksek gerilim, yüksek akım sürücüsüdür.
  - **Dahili geri tepme (flyback) diyotları:** Motor/röle gibi endüktif yükleri anahtarlamak için entegre **ortak katotlu koruma (clamp) diyotları** içerir (`"high-voltage outputs with common-cathode clamp diodes for switching inductive loads"`).
  - **Maksimum akım ve gerilim:** Tek çıkış başına **`500 mA`** kolektör akımı ve **`50 V`** çıkış gerilimi.

## Arduino resmi `Stepper` kütüphanesi ve `8, 10, 9, 11` pin sırası tuhaflığı
- **Resmi referans ve kaynak kodu:**
  - https://raw.githubusercontent.com/arduino-libraries/Stepper/master/docs/api.md (yayınlanan: https://docs.arduino.cc/libraries/stepper/)
  - https://raw.githubusercontent.com/arduino-libraries/Stepper/master/docs/readme.md
  - https://raw.githubusercontent.com/arduino-libraries/Stepper/master/src/Stepper.cpp
- **Kullanımı:** IDE ile yerleşik gelir (`#include <Stepper.h>`).
  - `Stepper myStepper(steps, pin1, pin2, pin3, pin4);`
  - `myStepper.setSpeed(rpms);` (devir/dakika cinsinden hızı ayarlar, motoru döndürmez)
  - `myStepper.step(steps);` (**bloklayıcıdır** — hedef adım bitene kadar sonraki satıra geçmez; pozitif bir yöne, negatif ters yöne çevirir — `api.md`).
- **Neden birçok 28BYJ-48 örneğinde `Stepper(2048, 8, 10, 9, 11)` yazılır?**
  - `Stepper.cpp` içindeki `stepMotor()` fonksiyonu (`4` pinli modda) H-köprülü bipolar sargı varsayımıyla **`1010 → 0110 → 0101 → 1001`** sırasıyla pin sürer (`Stepper.cpp`).
  - ULN2003 kartına sırayla `IN1=8, IN2=9, IN3=10, IN4=11` bağlandığında motorun sargı sırası `IN1 → IN2 → IN3 → IN4` olduğu için kurucuya **`8, 10, 9, 11`** (`IN1, IN3, IN2, IN4`) sırasıyla verilmelidir (`lastminuteengineers.com`: `"Pins entered in sequence IN1-IN3-IN2-IN4 for proper step sequence"`, `makerguides.com`). `8, 9, 10, 11` yazılırsa sargılar yanlış sırayla tetiklenir ve mil dönmek yerine titrer.

## LDR (foto-direnç) ve gerilim bölücü temelleri
- **Kaynaklar:** https://learn.adafruit.com/photocells/using-a-photocell , https://arduinogetstarted.com/tutorials/arduino-light-sensor
- **Nasıl çalışır?** LDR (CdS foto-direnç), üzerine düşen ışık arttıkça direnci düşen bir bileşendir (`adafruit.com`: karanlıkta `> 600 kΩ` değerinden aydınlıkta `~10 kΩ` düzeyine düşer).
- **Gerilim bölücü ve `analogRead()`:** Uno analog pini direnci değil **gerilimi** okuduğu için LDR ile `GND` (veya `5V`) arasına sabit bir direnç (tipik **`10 kΩ`**) bağlanarak **gerilim bölücü** kurulur; iki direncin ortak ucu analog pine (`A0`) verilir ve `analogRead()` ile `0–1023` arası okunur (`adafruit.com`; 10-bit ADC için bkz. [SOURCES_EP7.md](SOURCES_EP7.md)).

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"`Stepper(2048, 8, 9, 10, 11)` yazınca motor kesinlikle düzgün döner" — YANLIŞ:** `Stepper.cpp` çıkış sırası nedeniyle `IN1..IN4` sırasıyla `8..11`'e takıldıysa kodda **`8, 10, 9, 11`** verilmelidir; aksi halde motor sadece titrer (`Stepper.cpp`, `lastminuteengineers.com`).
- **"28BYJ-48'in dişli oranı kesin 64:1 olduğu için 2048 adımda 0 hatayla tam tur atar" — YANLIŞ:** Yaygın 28BYJ-48'lerde gerçek dişli oranı **`63.68395:1`**'dir; çok turlu uygulamalarda `2048` yerine ~`2038` (`4076` yarım adım) kullanılmazsa her turda küçük bir sapma birikir (`makerguides.com`).
- **"`myStepper.step(2048)` çalışırken aynı anda buton veya LDR okumaya devam edebiliriz" — YANLIŞ:** Resmi `Stepper::step()` fonksiyonu **bloklayıcıdır** (`api.md`: `"This function is blocking; that is, it will wait until the motor has finished moving to pass control to the next line in your sketch"`). Çok görevli okuma gerekiyorsa `step(1)` ile adım adım ilerlemek gerekir (`api.md`).
- **"Step motor durduğunda hiç akım çekmez" — YANLIŞ:** `Stepper` kütüphanesi bobinleri enerjili bıraktığı için dururken de tutma akımı çeker (`lastminuteengineers.com`).

## Doğrulanmadı (Unverified)
- Başlangıç setinden çıkan belirli bir 28BYJ-48 kopyasının içindeki dişlilerin tam olarak `64:1` mi `63.68395:1` mi (yoksa `16:1` mi) olduğu: üreticiye göre değişebildiği için (`makerguides.com`, `cookierobotics.com/042/`) perde açma/kapama tur sayısı uygulamada limit/adım testiyle doğrulanmalıdır.
- Perde mekanizmasının kesin ağırlık/tork sınırı: `28BYJ-48` torku `> 34.3 mN·m` (`stepd-01-data-sheet-1143075.pdf`) ile sınırlı olduğundan yalnızca hafif maket/perde mekanizması için uygundur; gerçek ağır ev perdesi taşıyıp taşımayacağı mekanik sürtünmeye bağlıdır.
