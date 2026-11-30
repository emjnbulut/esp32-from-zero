# Bölüm 3 (otomatik bariyer: SG90 mikro servo + HC-SR04) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## HC-SR04 yeniden kullanımı
- Bu bölümdeki HC-SR04 ultrasonik sensör bağlantısı, zamanlama ve fiziksel sınırlar için ayrıntılar tekrar edilmez; bkz. [SOURCES_EP2.md](SOURCES_EP2.md).

## SG90 mikro servo (datasheet verileri)
İncelenen birincil belgeler:
- **TowerPro SG90 Datasheet derlemesi (PDF):** https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf
- **TowerPro resmi SG90 ürün sayfası:** https://www.towerpro.com.tw/product/sg90-7/

Doğrulanmış teknik veriler:
- **Çalışma gerilimi:** `4.8 V (~5 V)` (datasheet s.1: `"Operating voltage: 4.8 V (~5V)"`; TowerPro ürün sayfası: `"Operating voltage: 4.8v"`, ayrıca aynı sayfadaki üretici yanıtı: `"Voltages from 4.8V – 6V are fine"` — https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf , https://www.towerpro.com.tw/product/sg90-7/).
- **Durma torku (stall torque):** **1,8 kgf·cm** (`4.8 V`'ta) (`"Stall torque: 1.8 kgf·cm"`, s.1–2: https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf ; TowerPro: `"Stall torque: 1.8kg/cm(4.8v)"` — https://www.towerpro.com.tw/product/sg90-7/).
- **Çalışma hızı (no-load):** **0,1 sn / 60°** (`4.8 V`'ta) (`"Operating speed: 0.1 s/60 degree"`, s.1–2: https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf ; https://www.towerpro.com.tw/product/sg90-7/).
- **Dönüş aralığı:** Yaklaşık **180°** (her iki yöne 90°) (`"Servo can rotate approximately 180 degrees (90 in each direction)"`, s.1–2).
- **Darbe periyodu (pulse cycle):** Yaklaşık **20 ms** (**50 Hz**) (`"Pulse Cycle: ca. 20 ms"`, s.2: https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf ; ayrıca Arduino `Servo.h` içinde `REFRESH_INTERVAL = 20000` µs).
- **Darbe genişliği ve açı eşlemesi:**
  - Datasheet s.1: `~1 ms` darbe = bir uç (`"-90"`), `1,5 ms` darbe = orta (`"0"`), `~2 ms` darbe = diğer uç (`"90"`). Datasheet s.2 ek özelliklerde tam aralık **`500–2400 µs`** olarak verilir (https://www.friendlywire.com/projects/ne555-servo-safe/SG90-datasheet.pdf).
  - Ölü bant (dead band width): datasheet s.1'de `10 μs` (TowerPro dijital SG90 sayfasında `1us`).
- **Kablo renkleri:** Kırmızı = `+` (besleme), Kahverengi = `-` (GND), Turuncu = Sinyal (datasheet s.3: `"Red = Battery(+) Brown = Battery(-) Orange = Signal"`).
- **Akım tüketimi ve neden harici 5 V güç önerildiği:**
  - TowerPro ürün sayfası güç kaynağı için `"Power Supply: Through External Adapter"` yazar; aynı sayfadaki resmi admin yanıtında SG90 çalışma akımı **`0.5A – 2A`** olarak belirtilir (https://www.towerpro.com.tw/product/sg90-7/).
  - Arduino'nun resmi Servo Motor Basics kılavuzu (benzer 9 g mini servo `4.8–6 V` örneğiyle): boşta beklerken `5–6 mA` çektiğini, ancak hareket ederken ve özellikle yük altında / sıkıştığında (stall) **`800 mA`**'e kadar akım çekebildiğini belirterek şu uyarıyı verir: `"This high current-draw is generally not safe to draw from an Arduino board. To avoid damaging our board we need to power the servo motor through an external power supply."` (https://raw.githubusercontent.com/arduino/docs-content/main/content/learn/04.electronics/05.servo-motors/servo-motors.md , yayınlanan sayfa: https://docs.arduino.cc/learn/electronics/servo-motors/).
  - Arduino Power Pins sayfası, bilgisayar USB portlarından gelen akımın genellikle **`500 mA`** ile sınırlı olduğunu belirtir (`"Current from USB ports of computers is usually limited to 500mA."` — https://raw.githubusercontent.com/arduino/docs-content/main/content/learn/04.electronics/10.power-pins/power-pins.md , yayınlanan sayfa: https://docs.arduino.cc/learn/electronics/power-pins/).
  - Harici 5 V güç kullanıldığında **ortak GND (Arduino GND ile güç kaynağı GND birleştirilmesi)** zorunludur (`"Be sure to connect the grounds of the Arduino and external power supply together."` — https://raw.githubusercontent.com/arduino-libraries/Servo/master/docs/readme.md).

## Arduino `Servo` kütüphanesi resmi referansı
İncelenen resmi kaynaklar:
- **API referansı:** https://raw.githubusercontent.com/arduino-libraries/Servo/master/docs/api.md (yayınlanan: https://docs.arduino.cc/libraries/servo/)
- **Genel kılavuz:** https://raw.githubusercontent.com/arduino-libraries/Servo/master/docs/readme.md
- **Başlık ve zamanlayıcı dosyaları:** https://raw.githubusercontent.com/arduino-libraries/Servo/master/src/Servo.h , https://raw.githubusercontent.com/arduino-libraries/Servo/master/src/avr/ServoTimers.h

Doğrulanmış bilgiler:
- **`attach(pin)` / `attach(pin, min, max)`:** Servo nesnesini bir dijital pine bağlar. Varsayılan darbe aralığı **`min = 544 µs`** (0°) ve **`max = 2400 µs`** (180°)'dir (`Servo.h`: `MIN_PULSE_WIDTH 544`, `MAX_PULSE_WIDTH 2400`, `DEFAULT_PULSE_WIDTH 1500`; `api.md`).
- **`write(angle)`:** Standart servoda şaft açısını `0–180` derece olarak ayarlar. AVR çekirdeğinde eşik altındaki değerler (`< 544`) açı, eşik ve üstü değerler mikrosaniye darbe genişliği olarak yorumlanır; doğrudan mikrosaniye yazmak için `writeMicroseconds(us)` kullanılır (`api.md`).
- **`read()` geri bildirim vermez:** Servo fiziksel konumunu geri bildirmez; `read()` yalnızca en son `write()` ile istenen hedef açıyı döndürür (`"Note that the servo has no way of reporting its current physical orientation."` — `api.md`).
- **Uno'da kullanılan zamanlayıcı ve PWM (pin 9 ve 10) uyarısı:**
  - AVR'da `ServoTimers.h` Uno/ATmega328P için **Timer 1**'i (`_useTimer1`, 16-bit) seçer (`SERVOS_PER_TIMER = 12`).
  - `readme.md`: `"On boards other than the Mega, use of the library disables analogWrite() (PWM) functionality on pins 9 and 10, whether or not there is a Servo on those pins."`
  - Tüm servo nesneleri `detach()` edilirse pin 9 ve 10'da `analogWrite()` yeniden kullanılabilir (`api.md`).
- **Tek servo bağlantısı hakkında resmi belgelerdeki nüans:** `Servo` `docs/readme.md` devre örneğinde tek servoyu `5V` pinine bağlayıp `"if you need to drive more than one or two, you'll probably need to power them from a separate supply"` derken, Arduino Learn `servo-motors.md` ve TowerPro sayfası tek bir mikro servoda bile yük altında `800 mA – 2 A` tepe akım olabileceği için harici 5 V güç (ve gerekirse `100 µF` kondansatör) önerir.

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"Servoyu herhangi bir PWM pinine takmazsak çalışmaz" — YANLIŞ:** `Servo` kütüphanesi donanım PWM yerine **Timer 1** kesmeleriyle darbe üretir; yani Uno'da herhangi bir dijital pine `attach()` edilebilir, ancak `Servo` kullanıldığı sürece **pin 9 ve 10'da `analogWrite()` çalışmaz** (`ServoTimers.h`, `readme.md`).
- **"`servo.read()` servonun gerçekte kaç derecede durduğunu ölçer" — YANLIŞ:** Standart hobici servolarda Arduino'ya geri bildirim hattı yoktur; `read()` sadece yazılımdaki son hedef değeri verir (`api.md`).
- **"0° ve 180° uçlarına veya mekanik engelin üstüne zorlamak zararsızdır" — YANLIŞ:** `api.md` (`writeMicroseconds`): `"attempting to drive a servo past its endpoints (often indicated by a growling sound) is a high-current state, and should be avoided."` Fiziksel bariyer kolu engele çarpıp durursa akım durma (stall) seviyesine fırlar.
- **"HC-SR04'ü doğrudan USB ile, servoyu ise harici güçle bağlarken GND'leri birleştirmeye gerek yok" — YANLIŞ:** Ortak GND olmadan kontrol sinyali referansını kaybeder (`readme.md`).

## Doğrulanmadı (Unverified)
- **"Yüksüz tek bir SG90 için Uno'nun USB üzerinden 5 V pini her bilgisayarda kesin yeterlidir" iddiası:** Hiçbir birincil SG90 datasheet'i veya `servo-motors.md` bunu garanti etmez (`towerpro.com.tw` harici adaptör ve `0.5A–2A` belirtir; `servo-motors.md` 9 g servoda `800 mA`'e kadar akım ve harici güç uyarısı yapar; bilgisayar USB portu `500 mA` ile sınırlıdır). Bu nedenle videoda "USB ile tek yüksüz servoda çoğu zaman çalışsa da güvenli yol harici 5 V adaptör/pil kullanmaktır" dışında kesin yeterlilik iddiası söylenmeyecek.
- **SG90'ın yüksüz/boşta kesin akım tablosu (mA):** İncelenen `SG90-datasheet.pdf` içinde mA cinsinden boşta/çalışma/stall akım tablosu yer almıyor (yalnızca `towerpro.com.tw` admin yanıtında `0.5A–2A` ve `servo-motors.md`'de benzer 9 g Feetech servo için `5–6 mA` idle / `800 mA` max verilmiş). Videoda SG90'a özel kesin mA rakamı verilmeyecek.
