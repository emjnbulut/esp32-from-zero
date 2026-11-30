# Bölüm 4 (radar ekranı: seri port + Processing / Python + servo tarama) — doğrulanmış bilgiler ve kaynaklar

Kontrol tarihi: 30 Kasım 2026. Videoda söylenen her teknik cümle bu listeden gelir; buraya girmeyen ya da "Doğrulanmadı" altında kalan bilgi videoya kesin bilgi olarak girmez.

## HC-SR04 ve servo temelleri
- HC-SR04 ultrasonik sensör verileri ve sınırları için bkz. [SOURCES_EP2.md](SOURCES_EP2.md).
- SG90 servo ve `Servo` kütüphanesi verileri için bkz. [SOURCES_EP3.md](SOURCES_EP3.md).

## Arduino seri haberleşme (`Serial`) resmi referansı
İncelenen resmi kaynaklar (`arduino/reference-en`, `docs.arduino.cc` kaynak metinleri):
- **`Serial` ana sayfası:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Serial.adoc (yayınlanan: https://docs.arduino.cc/language-reference/en/functions/communication/Serial/)
- **`Serial.begin()`:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Serial/begin.adoc
- **`Serial.print()`:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Serial/print.adoc
- **`Serial.println()`:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Serial/println.adoc
- **`Serial.write()`:** https://raw.githubusercontent.com/arduino/reference-en/master/Language/Functions/Communication/Serial/write.adoc

Doğrulanmış teknik veriler:
- **Pinler (Uno R3):** Uno R3'te USB-seri haberleşme (`Serial`) dijital pin **`0 (RX)`** ve **`1 (TX)`** ile paylaşılır (`Serial.adoc`).
- **Baud hızı (`Serial.begin(speed)`):** Veri aktarım hızını **saniyedeki bit sayısı (bits per second / baud)** olarak ayarlar; varsayılan çerçeve `SERIAL_8N1`'dir (8 veri biti, eşlik yok, 1 dur biti). Seri Monitör / Çizici ile konuşmak için karşı tarafta **aynı baud hızı** seçilmelidir (`"For communicating with Serial Monitor, make sure to use one of the baud rates listed in the menu at the bottom right corner of its screen."` — `begin.adoc`).
- **`Serial.print()` vs `Serial.println()` vs `Serial.write()`:**
  - `Serial.print(val)`: veriyi insan tarafından okunabilir **ASCII metin** olarak gönderir (ör. `78` sayısı `"78"` karakterleri olarak; ondalıklı sayılar varsayılan 2 basamakla gönderilir) (`print.adoc`).
  - `Serial.println(val)`: `print()` ile aynı biçimde ASCII metin yazar ve sonuna satır başı + yeni satır (**`'\r\n'`**, ASCII 13 + ASCII 10) ekler (`println.adoc`).
  - `Serial.write(val)`: veriyi ASCII'ye çevirmeden **ham ikili bayt (binary byte)** veya bayt dizisi olarak yazar (`write.adoc`).
- **Asenkron gönderim ve tampon:** Seri gönderim asenkrondur; TX tamponunda yer varsa `Serial.write()` / `println()` karakterler hattan çıkmadan geri döner, tampon dolarsa yer açılana kadar bloklar (`write.adoc`, `println.adoc`).

## Arduino IDE 2 Serial Plotter (Seri Çizici) girdi biçimi
- **Resmi IDE 2 Serial Plotter kılavuzu:** https://raw.githubusercontent.com/arduino/docs-content/main/content/software/ide-v2/tutorials/ide-v2-serial-plotter/ide-v2-serial-plotter.md (yayınlanan: https://docs.arduino.cc/software/ide-v2/tutorials/ide-v2-serial-plotter/)
- **Gerekli veri türü:** Çizici, seri porttan gelen en az bir sayısal değişkeni (`int` veya `float`) çizer.
- **Satır sonu zorunluluğu:** Yalnızca **`CRLF (\r\n)`** ve **`LF (\n)`** karakterlerini satır sonu olarak tanır; `Serial.println()` sonuna otomatik olarak `\r\n` ekler (`"The Serial Plotter recognizes only CRLF(\r\n) & LF(\n) as linebreak characters."`).
- **Birden çok değişkeni ayırma:** Değişkenler arasına virgül **`,`**, sekme **`\t`** veya boşluk **` `** konur.
- **Grafik etiketleri:** Değerin önüne `isim:` öneki koyarak çizgi etiketi verilebilir (ör. `Serial.print("Variable_1:"); Serial.print(val1); Serial.print(","); Serial.print("Variable_2:"); Serial.println(val2);`); etiket verilmezse IDE varsayılan etiket üretir.

## Bilgisayardaki bir program seri portu nasıl okur?

### 1. Processing `Serial` kütüphanesi (resmi referans)
- **Kütüphane ana sayfası:** https://processing.org/reference/libraries/serial/index.html
- **`Serial` sınıfı:** https://processing.org/reference/libraries/serial/Serial.html
- **`bufferUntil()` & `readStringUntil()`:** https://processing.org/reference/libraries/serial/Serial_bufferUntil_.html , https://processing.org/reference/libraries/serial/Serial_readStringUntil_.html
- **Kullanım:** `import processing.serial.*;` ile yüklenir. `Serial.list()` mevcut portları listeler; `new Serial(this, portName, 9600)` ile Arduino ile **aynı baud hızında** port açılır (`Serial.html`).
- **Veri paketleme / okuma:** `myPort.bufferUntil(delim)` (ör. `\n` veya `'.'`) belirtilen ayırıcı gelene kadar baytları biriktirip `serialEvent(Serial p)` geri çağrısını tetikler; ardından `readStringUntil()` veya `readString()` ile tam satır/paket okunur.
- **Performans uyarısı (`index.html`):** Processing konsoluna `print()`/`println()` ile sürekli yazmak yavaştır ve 60 fps gerçek zamanlı akışa yetişemez; seri veriyi doğrudan `draw()` içinde pencereye çizmek gerekir.

### 2. Python `pyserial` (resmi dokümantasyon)
- **Kısa giriş sayfası:** https://pyserial.readthedocs.io/en/latest/shortintro.html
- **Kullanım:** `import serial` ardından `serial.Serial('COM3', 9600, timeout=1)` (varsayılan ayar `"9600,8,N,1"`).
- **Satır okuma:** `ser.readline()` satır sonu `\n` görene kadar okur (`"readline() reads up to one line, including the \n at the end. Be careful when using readline(). Do specify a timeout when opening the serial port otherwise it could block forever if no newline character is received."`).

## Tarama radarı (sweep radar) nasıl çalışır?
- **Referans proje (HowToMechatronics):** https://howtomechatronics.com/projects/arduino-radar-project/
- **Çalışma döngüsü:**
  1. HC-SR04 sensörü servonun şaftına monte edilir.
  2. Arduino, `Servo` kütüphanesi ile servoyu adım adım döndürür (örnek projede `15°`–`165°` arası ileri-geri, her adımda kısa bir yerleşme beklemesi ör. `delay(30)`).
  3. Her açı adımında HC-SR04 ile mesafe ölçülür ve seri port üzerinden **`açı,mesafe.`** (veya satır bazlı `açı,mesafe\n`) metni bilgisayara gönderilir (`Serial.print` / `Serial.println`).
  4. Bilgisayardaki Processing uygulaması `bufferUntil('.')` / `readStringUntil('.')` ile paketi okuyup virgül konumundan `angle` ve `distance` tam sayılarını ayırır; kutupsal koordinattan ekran koordinatına dönüştürerek yeşil radar yayları, dönen tarama çizgisi ve algılanan nesne izlerini (blip) ekrana çizer.

## Videoda söylenmeyecekler (yaygın yanılgılar ve sınırlar)
- **"Ultrasonik radar nesnelerin keskin nokta / şekil haritasını çıkarır" — YANLIŞ:** HC-SR04'ün etkin ölçüm konisi **15°**'dir ([SOURCES_EP2.md](SOURCES_EP2.md)). Bu yüzden küçük bir nesne bile ardışık birçok servo açısında yankı döndürür ve radar ekranında nokta yerine **geniş yaylar / lekeler (blobs)** görünür.
- **"Aynı anda hem Arduino IDE Serial Monitor hem Processing / Python aynı seri portu açabilir" — YANLIŞ:** Seri port tek bir program tarafından tutulur; başka pencere (ör. Serial Monitor) portu açık tutarken diğer program portu açamaz (bkz. `SOURCES_EP1.md`: access denied / port busy).
- **"Tarama hızında `delay(30)` kullanmak HC-SR04 için her zaman sorunsuzdur" — YANLIŞ / DİKKAT:** HowToMechatronics örneği hızlı tarama için `delay(30)` kullansa da HC-SR04 datasheet'leri yankıların birbirine karışmaması için **> 60 ms** ölçüm döngüsü önerir ([SOURCES_EP2.md](SOURCES_EP2.md)).
- **"Baud hızı sadece süs sayısıdır, iki tarafta farklı seçilse de okunur" — YANLIŞ:** Arduino `Serial.begin()` ile karşıdaki Serial Monitor / Processing / Python aynı baud hızına ayarlanmazsa veri bozuk karakter olarak gelir (`begin.adoc`).

## Doğrulanmadı (Unverified)
- HC-SR04'ün gerçek radar testinde kaç derecelik açı adımının (`1°`, `2°` veya `5°`) en temiz görsel sonucu verdiği: bu, fiziksel montaj, servo titreşimi ve ölçüm gecikmesine bağlı deneysel bir seçimdir; tek bir birincil datasheet sabiti olarak doğrulanmadı.
- Processing `Serial.list()[0]` indeksinin Windows/Mac/Linux'ta her zaman Arduino portunu seçtiği garantisi: bilgisayarda birden fazla seri cihaz varsa `[0]` yanlış portu seçebilir; kullanıcının doğru portu (`COMx` / `/dev/tty...`) seçmesi gerekir.
