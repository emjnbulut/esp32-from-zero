# Bölüm 11 (engelden kaçan araba: L298N + TT redüktörlü motor + tarayan sensör) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## Tarayan HC-SR04 + servo ve haberleşme yeniden kullanımı
- Ön taraftaki HC-SR04 ultrasonik sensör için bkz. [SOURCES_EP2.md](SOURCES_EP2.md).
- Sensörü sağa-sola döndüren SG90 mikro servo için bkz. [SOURCES_EP3.md](SOURCES_EP3.md).
- Açı + mesafe tarama mantığı için bkz. [SOURCES_EP4.md](SOURCES_EP4.md).

## L298N çift H-köprüsü sürücü (STMicroelectronics resmi datasheet)
- **ST Resmi Datasheet (`l298.pdf`, DS0218 Rev 5, PDF):** https://www.st.com/resource/en/datasheet/l298.pdf
- Doğrulanmış teknik veriler (`l298.pdf` s.1, s.3, s.5):
  - **Motor besleme aralığı (`VS`):** Çalışma aralığı **`VIH + 2.5 V` ile `46 V` arası** (mutlak maksimum `50 V`).
  - **Mantık beslemesi (`VSS`):** **`4.5 V – 7 V`** (tipik **`5 V`**).
  - **Kanal başına akım:** Sürekli DC çalışma **`2 A`** / kanal (tekrarlı tepe `2.5 A`, tekil tepe `3 A`; iki kanal toplam DC `4 A`).
  - **~2 V gerilim düşümü / doyma kayıpları (`VCEsat Total drop`, Tablo 4 s.5):** L298N BJT transistörlü eski nesil bir köprü olduğu için iki transistör üstünde toplam **`1.80 V` tipik (`3.2 V` max) @ `1 A`**, ve **`4.9 V` max @ `2 A`** gerilim düşümü (ısı kaybı) oluşur!

## Yaygın L298N modülü (`5V-EN` jumper'ı ve `IN1/IN2/ENA` kontrolü)
- **Kaynaklar:**
  - https://howtomechatronics.com/tutorials/arduino/arduino-dc-motor-control-tutorial-l298n-pwm-h-bridge/
  - https://dronebotworkshop.com/dc-motors-l298n-h-bridge/
  - https://www.handsontec.com/dataspecs/L298N%20Motor%20Driver.pdf
- **Dahili 5 V regülatör jumper'ı (ne zaman takılı, ne zaman çıkarılır?):**
  - Modülde `78M05` tabanlı dahili 5 V regülatör vardır (`howtomechatronics.com`, `HandsOn L298N.pdf`).
  - Motor beslemesi **`≤ 12 V`** (ve regülatörün çalışabilmesi için `DroneBot`'a göre en az **`~7.5 V`**) ise jumper **takılı bırakılabilir**; bu durumda kartın `+5V` klemensi **5 V çıkış** verir (Uno'yu da besleyebilir).
  - Motor beslemesi **`> 12 V`** ise regülatörün yanmaması için **bu jumper MUTLAKA çıkarılmalıdır**; jumper çıkarıldığında `+5V` klemensi **giriş** olur ve mantık devresi için dışarıdan regüleli `5 V` verilmesi gerekir (`howtomechatronics.com`: `"But if the motor voltage is greater than 12V we must disconnect the jumper because those voltages will cause damage to the onboard 5V regulator. In this case the 5V pin will be used as input"`).
  - Arduino `GND` ile L298N `GND` mutlaka birleştirilmelidir.
- **H-köprüsü yön ve hız kontrolü (`IN1`, `IN2`, `ENA` doğruluk tablosu):**
  - `IN1 = HIGH`, `IN2 = LOW` → Motor bir yöne (ör. ileri) döner (`howtomechatronics.com`, `HandsOn L298N.pdf` s.5).
  - `IN1 = LOW`, `IN2 = HIGH` → Motor ters yöne döner (`howtomechatronics.com`, `HandsOn L298N.pdf` s.5).
  - `IN1 = IN2` (`LOW/LOW` veya `HIGH/HIGH`) → Motor durur / frenler (`HandsOn L298N.pdf` s.5).
  - **`ENA` / `ENB` PWM hız kontrolü:** `ENA` üzerindeki jumper takılıysa motor daima %100 hızda etkindir; değişken hız için **`ENA` jumper'ı çıkarılıp** Uno'nun bir PWM pinine (`analogWrite(pin, 0..255)` — bkz. [SOURCES_EP9.md](SOURCES_EP9.md)) bağlanır (`howtomechatronics.com`).

## TT redüktörlü DC motor (satıcı datasheet / ölçüm verileri)
- **SparkFun / DAGU `DG01D` Datasheet PDF:** https://cdn.sparkfun.com/datasheets/Robotics/DG01D.pdf
- **Adafruit TT Motor (`#3777`) ürün ve ölçüm sayfası:** https://www.adafruit.com/product/3777
- Doğrulanmış veriler:
  - **Tipik çalışma gerilim aralığı:** **`3.0 V – 6.0 V DC`** (`adafruit.com/product/3777`, önerilen nominal `4.5 V DC` — `DG01D.pdf`).
  - **Akım ve hız ölçümleri (`adafruit.com/product/3777`):**
    - `3 V DC`: `150 mA` yüksüz (`120 RPM`), **`1.1 A` durma (stall)**
    - `4.5 V DC`: `155 mA` yüksüz (`185 RPM`), **`1.2 A` durma (stall)** (`DG01D.pdf`: `190 mA` / max `250 mA` yüksüz, `90 ± 10 RPM` farklı dişli oranı versiyonunda)
    - `6 V DC`: `160 mA` yüksüz (`250 RPM`), **`1.5 A` durma (stall)**

## Pil seçimi uyarıları
- **Kaynaklar:** `l298.pdf`, `adafruit.com/product/3777`, `dronebotworkshop.com/dc-motors-l298n-h-bridge/`, `https://learn.sparkfun.com/tutorials/battery-technologies/alkaline`
- **Neden L298N + 2 TT motor için biraz yüksek giriş gerilimi (~7.4–9 V) gerekir?** L298N kendi içinde yaklaşık **`1.4–2+ V`** gerilim düşürdüğü için (`l298.pdf` `VCEsat` @ `1 A` tipik `1.80 V`, `dronebotworkshop.com` en az `1.4 V` düşüm + `6 V` motorlar için `~7.4 V` giriş önerir), örneğin **2× 18650 Li-ion (`~7.4 V` nominal)** veya **5–6× AA (`~7.5–9 V`)** paket kullanıldığında motor uçlarına yaklaşık `5.5–6 V` ulaşır ve dahili 5 V regülatör de çalışabilir (`dronebotworkshop.com`).
- **Dikdörtgen 9 V alkalin pil (PP3) uyarısı:** İki TT motor kalkışta veya engele takıldığında toplam **`2–3 A`** tepe akımı çekebilir (`adafruit.com/product/3777`). Küçük 9 V alkalin piller düşük akımlı cihazlar için üretilmiştir ve yüksek iç dirençleri nedeniyle motor akımı çekildiği anda gerilimi çökerek Arduino'nun sıfırlanmasına (brownout) yol açar; AA pil yuvası veya 18650 paketi tercih edilmelidir.

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"L298N'ye 6 V pil takarsak 6 V motorlara tam 6 V gider" — YANLIŞ:** L298N üstünde `~1.8 V` (`1 A`'de, max `3.2 V`) düşüm olur; `6 V` girişle motorlara yalnızca `~4 V` kalır (`l298.pdf` Tablo 4, `dronebotworkshop.com`).
- **"12 V'un üstünde bir akü/pil bağlarken L298N üzerindeki 5 V jumper'ını takılı bırakabiliriz" — YANLIŞ:** `12 V` üstünde jumper çıkarılmalıdır, yoksa dahili `78M05` regülatör aşırı ısınıp yanabilir (`howtomechatronics.com`).
- **"Araba projesi için ucuz 9 V'luk tek kare pil yeterlidir" — YANLIŞ:** İki TT motorun `1.1–1.5 A` stall akımları altında küçük 9 V pilin gerilimi çöker, araba gitmez veya Arduino sürekli reset atar.
- **"TT motorlar enkoder olmadan PWM ile milimetrik düz gider" — YANLIŞ:** `adafruit.com/product/3777`: `"these are very basic motors, and have no built-in encoders, speed control or positional feedback... There will be variation from motor to motor"`; iki motor arasında ufak hız farkı olabilir.

## Doğrulanmadı (Unverified)
- Klasik 9 V alkalin PP3 pilin (ör. Duracell/Energizer) kesin iç direnç (Ω) ve kısa devre akım grafiği: bu oturumda özel bir pil üreticisi PDF'i açılmadığı için videoda 9 V pile özel kesin Ω değeri söylenmeyecek; yalnızca TT motorların `1.1–1.5 A` tepe çektiği ve 9 V pilin yüksek akım veremeyip geriliminin düştüğü anlatılacak.
- Klon kırmızı L298N modül kartındaki dahili `78M05` regülatörünün tam maksimum çıkış akımı (`500 mA` mı `1 A` mı): `ST l298.pdf` yalnızca L298N yongasını kapsar, harici modül üzerindeki `78M05` kılıfı üreticiden üreticiye değişebilir; Uno + HC-SR04 + SG90 aynı anda beslenirken regülatör ısınabileceği için servo için ayrı 5 V kaynağı (bkz. `SOURCES_EP3.md`) her zaman daha güvenlidir.
