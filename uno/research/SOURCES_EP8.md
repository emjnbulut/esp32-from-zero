# Bölüm 8 (Simon hafıza oyunu: diziler + 4 buton + 4 LED + buzzer) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## Ses (`tone()`) ve LED dirençleri
- 4 nota için pasif buzzer + `tone()` kullanımı (ve Timer 2 / pin 3–11 PWM uyarısı) ile LED'ler için `220 Ω` seri direnç kuralı için bkz. [SOURCES_EP2.md](SOURCES_EP2.md).
- Rastgele dizi üretimi (`random()` / `randomSeed(analogRead(...))`) için bkz. [SOURCES_EP7.md](SOURCES_EP7.md).

## Diziler (`array`) — resmi Arduino referansı
- **Resmi referans:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Variables/Data%20Types/array.adoc (yayınlanan: https://docs.arduino.cc/language-reference/en/variables/data-types/array/)
- **Temel kurallar (`array.adoc`):**
  - Diziler **sıfır indeksli** (`zero indexed`)dir: 10 elemanlı bir dizide ilk eleman `[0]`, son eleman `[9]`'dur.
  - Dizi sınırının dışına taşan indeks okumak/yazmak (`myArray[10]`) geçersizdir ve bellekteki başka verileri okur/bozar (`array.adoc`: `"Accessing past the end of an array ... is reading from memory that is in use for other purposes"`).

## `INPUT_PULLUP` ile buton bağlantısı — resmi Arduino referansı ve örneği
- **`pinMode()` referansı:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Digital%20IO/pinMode.adoc
- **`InputPullupSerial` resmi örneği:** https://raw.githubusercontent.com/arduino/docs-content/main/content/built-in-examples/02.digital/InputPullupSerial/InputPullupSerial.md (yayınlanan: https://docs.arduino.cc/built-in-examples/digital/InputPullupSerial/)
- **Nasıl bağlanır ve okunur?**
  - Harici direnç gerekmez: butonun bir bacağı **`GND`**'ye, diğer bacağı Arduino dijital pinine bağlanır (`InputPullupSerial.md`).
  - `pinMode(pin, INPUT_PULLUP)` dahili çekme direncini `5 V`'a bağlar; bu yüzden **buton basılı değilken `HIGH`**, **butona basıldığında (`GND`'ye bağlandığı için) `LOW`** okunur (`InputPullupSerial.md`).

## Buton sıçraması önleme (`Debounce`) — resmi Arduino örneği
- **Resmi `Debounce` örneği:** https://raw.githubusercontent.com/arduino/docs-content/main/content/built-in-examples/02.digital/Debounce/Debounce.md (yayınlanan: https://docs.arduino.cc/built-in-examples/digital/Debounce/)
- **Neden gerekir?** Mekanik butonlar basıldığında veya bırakıldığında fiziksel kontak sıçraması yüzünden çok kısa sürede sahte açılıp kapanma darbeleri üretir; program tek basışı birden fazla basış sanabilir (`Debounce.md`).
- **Çözüm:** Resmi `Debounce` örneği, butonun gerçekten basılı kaldığından emin olmak için **`millis()`** ile kısa bir bekleme aralığı boyunca durumu iki kez kontrol eder (`Debounce.md`).

## Orijinal 1978 Simon oyununun dört rengi ve notaları
- **Kaynak:** https://en.wikipedia.org/wiki/Simon_(game)
- 1978 Milton Bradley **Simon** oyununda dört tuşun renkleri ve (hangi sırayla çalınırsa çalınsın uyumlu tınlaması için seçilmiş, ikinci çevrimde **La majör üçlüsü** / trompet fanfarı oluşturan) notaları şöyledir (`en.wikipedia.org/wiki/Simon_(game)`):
  - **Yeşil** (sol üst): **Mi (`E`)** (mavinin bir oktav altı)
  - **Kırmızı** (sağ üst): **La (`A`)**
  - **Sarı** (sol alt): **Do diyez (`C♯`)**
  - **Mavi** (sağ alt): **Mi (`E`)**
  - *(Not: Wikipedia makalesi ayrıca ilk 1978 üretimlerinin bir kısmında `B♭` minör üçlüsü — `B♭, D♭, F, B♭` — kullanıldığını da belirtir.)*

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"`INPUT_PULLUP` kullanırken butona basılınca `digitalRead()` `HIGH` döner" — YANLIŞ:** Mantık terstir; buton basılınca pini `GND`'ye çektiği için **`LOW`** okunur (`InputPullupSerial.md`).
- **"Buton basışı tek bir `digitalRead()` ile her zaman temiz okunur, debounce gerekmez" — YANLIŞ:** Kontak sıçraması yüzünden Simon oyununda tek basış iki adım gibi algılanıp oyuncuyu haksız yere yakabilir (`Debounce.md`).
- **"Dizi boyutu `N` ise `sequence[N]` güvenle yazılabilir" — YANLIŞ:** Sıfır indeksleme nedeniyle son geçerli indeks `N - 1`'dir (`array.adoc`).

## Doğrulanmadı (Unverified)
- Orijinal 1978 Simon donanımındaki dört notanın kesin Hz karşılıkları (`164.81 / 220 / 277.18 / 329.63 Hz` mi yoksa bir oktav üstü `329.63 / 440 / 554.37 / 659.25 Hz` mi olduğu): açılan Wikipedia makalesi nota adlarını (`E`, `A`, `C♯`, `E`) verse de kesin oktav numarasını / Hz değerini yazmadığından videoda "La majör akoru notaları (`E, A, C♯, E`)" denebilir veya kendi uyumlu `tone()` frekanslarımız olduğu belirtilir, orijinal cihaza kesin Hz atfedilmez.
- Dört LED aynı anda kısa süre yakıldığında Uno'nun toplam akım sınırı: her LED `220 Ω` dirençle güvenli akımda olsa da (bkz. `SOURCES_EP2.md`), Uno ATmega328P toplam port akımı limitleri için ayrı MCU datasheet tablosu bu bölümde açılmadı.
