# Episode 13 (DRAFT) - DHT11 weather station: first library, millis() 2 s read, isnan(), color LED comfort and auto-refresh phone page

> **DRAFT**: English script is not approved by the creator yet.

Chapter times: generated from final schedule with the channel bumper offset.

Original language: English. Category: Education.

## English

I Built a Weather Station You Can Check from Your Phone (ESP32 + DHT11) | ESP32 From Zero #13

Build a weather station for your room that you can check from your phone with no app and no router. A DHT11 sensor measures temperature and humidity, the phone page from episode 12 (at 192.168.4.1) shows the values and reloads itself every five seconds, and the color LED from episode 6 shows the comfort at a glance: green nice, red hot, blue cold, purple damp, yellow dry. The wiring is shown step by step from straight above, with a wiring card. You'll install your first library (like a phrase book someone else wrote) in the Arduino IDE Library Manager, wire the three-pin module on GPIO 4, poll it every two seconds with millis(), and catch failed readings with isnan(). Plus: common problems ("no answer" and ESP32 self-heating), and your turn: track the highest and lowest temperature since power-on.

New here? Start with Episode 1: https://youtu.be/RyR4OEA7ESA
Previous episode: https://youtu.be/U6xyZDmtq6o

Code + lesson: https://github.com/emjnbulut/esp32-from-zero/tree/main/lessons/13-weather-station
Learning Lab: https://emjnbulut.github.io/esp32-learning-lab/
Course source: https://github.com/emjnbulut/esp32-from-zero
Full course playlist: https://www.youtube.com/playlist?list=PLEhjjsUBtWDk

0:00 The result
0:33 Inside the DHT11
1:08 Your first library
1:41 Wiring
2:31 Three lines of code
3:12 Colors and phone
4:08 Common problems and your turn

Music: "Lobby Time" by Kevin MacLeod (incompetech.com), CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
Narration: Chatterbox TTS (Resemble AI, MIT), with the creator's own voice. Accent references: LibriVox (public domain) and Google FLEURS (CC BY 4.0). https://creativecommons.org/licenses/by/4.0/

#ESP32 #Arduino #DHT11 #WeatherStation #Electronics

## Turkish

Telefonundan Bakabileceğin Hava İstasyonu Yaptım (ESP32 + DHT11) | ESP32 From Zero #13

Uygulama ve modem olmadan telefonundan bakabileceğin bir oda hava istasyonu yap. Bir DHT11 sensörü sıcaklık ve nemi ölçüyor, değerler 12. bölümdeki telefon sayfasında (192.168.4.1) görünüyor ve sayfa beş saniyede bir kendini yeniliyor; 6. bölümdeki renkli LED de konforu bir bakışta gösteriyor: yeşil rahat, kırmızı sıcak, mavi soğuk, mor nemli, sarı kuru. Bağlantılar adım adım, tam yukarıdan ve bir bağlantı kartıyla gösteriliyor. Arduino IDE Kütüphane Yöneticisi'nden ilk kütüphaneni (başkasının yazdığı bir konuşma kılavuzu gibi) kuracak, üç pinli modülü GPIO 4'e bağlayacak, millis() ile iki saniyede bir okuyacak ve hatalı okumaları isnan() ile yakalayacaksın. Ayrıca: yaygın sorunlar ("cevap yok" ve ESP32 ısınması) ve sıra sende: açılıştan beri en yüksek ve en düşük sıcaklığı tut.

Yeni misin? Bölüm 1'den başla: https://youtu.be/RyR4OEA7ESA
Önceki bölüm: https://youtu.be/U6xyZDmtq6o

Code + lesson: https://github.com/emjnbulut/esp32-from-zero/tree/main/lessons/13-weather-station
Learning Lab: https://emjnbulut.github.io/esp32-learning-lab/
Course source: https://github.com/emjnbulut/esp32-from-zero
Tüm kurs oynatma listesi: https://www.youtube.com/playlist?list=PLEhjjsUBtWDk

0:00 Sonuç
0:33 DHT11'in içi
1:08 İlk kütüphanen
1:41 Bağlantı
2:31 Üç satır kod
3:12 Renkler ve telefon
4:08 Yaygın sorunlar ve sıra sende

Music: "Lobby Time" by Kevin MacLeod (incompetech.com), CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
Narration: Chatterbox TTS (Resemble AI, MIT), with the creator's own voice. Accent references: LibriVox (public domain) and Google FLEURS (CC BY 4.0). https://creativecommons.org/licenses/by/4.0/

#ESP32 #Arduino #DHT11 #WeatherStation #Electronics

## Tags

ESP32 weather station, ESP32 DHT11, DHT11 Arduino IDE, ESP32 temperature humidity, ESP32 phone weather station, DHT sensor library, ESP32 softAP, ESP32 web server, ESP32 millis, ESP32 isnan, DHT11 wiring, ESP32 project, ESP32 projects for beginners, ESP32 for beginners, ESP32 tutorial, ESP32 From Zero, ESP32 starter kit, ESP32 Arduino IDE


## Upload checklist

- Replace EP12_URL with the real episode 12 link, then re-run make_localize.py.
- Remove "draft": true from localize.json (update make_localize.py and re-run) before live tools/publish.py.
- Final EN video, four separate dub tracks, 12 subtitle languages.
- Re-run make_localize.py after all narration and final schedule (times to be filled after the edit).
- Review final video/audio and thumbnail before uploading.
