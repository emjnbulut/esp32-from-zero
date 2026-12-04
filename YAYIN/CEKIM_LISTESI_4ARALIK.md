# Açılış klipleri (4 Aralık) — Bölüm 12 ve 13

Her bölümün ilk 5–10 saniyesi artık senin gerçek çekimin olacak (3D açılışta izleyici kaçıyordu).
Klibi koyunca video kendiliğinden onunla açılır; yoksa 3D açılış kalır.

Genel: telefon **yatay**, 4K ya da 1080p, sabit dur (masaya dayamak yeter), masa ışığı açık.
Ses önemli değil, anlatımı ben koyuyorum. 12–15 saniye çek, ben keserim.

## Bölüm 12 — `footage/ep12/C0.mp4`
Devre: RGB LED (25/26/27, 220 Ω) + buzzer (32). **OLED yok.** Kod: `lessons/12-phone-control/code/phone_remote`.
1. Kadrajda hem telefon (sayfa açık: 192.168.4.1) hem breadboard görünsün.
2. Telefonda **RED**'e dokun → LED kırmızı olsun (1–2 sn bekle).
3. **RING**'e dokun → buzzer çalsın.
4. Sayfadaki üst satır "command #2: ring" gibi sayıyor; bir an telefona yaklaş ki okunsun.

## Bölüm 13 — `footage/ep13/C0.mp4`
Devre: DHT11 (+ → 3V3, − → GND, out → 4) + RGB LED (25/26/27). Kod: `lessons/13-weather-station/code/weather_station`.
1. Kadrajda DHT11 ve LED; telefon yanında, sayfa açık.
2. DHT11'e yakından **nefes ver** (2–3 kez) → LED yeşilden **mora** dönsün, telefondaki nem yükselsin (sayfa 5 sn'de bir yenilenir, bekle).

Pinleri lehimsiz/eğri modüller için kitteki **dişi-erkek** kabloları kullan; modülün üstündeki yazıya göre bağla.
Dosyaları bana gönder ya da Downloads'a koy, ben `footage/epXX/C0.mp4` olarak yerleştiririm.
