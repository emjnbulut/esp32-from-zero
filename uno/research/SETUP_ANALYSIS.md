# Kurulum videosu analizi — 29 Kasım 2026

Soru: Uno serisinin 1. bölümü (kurulum dahil) nasıl olmalı? Kaynaklar: kendi kanalımızın YouTube Studio verisi
(ESP32 Ep01/Ep02/Ep10) + 16 kurulum aramasının ilk sonuçları (EN/TR/HI/PT/ES, `setup_collect.py`, 127 video).

## 1. Bizim kanal: kurulum videosu motorumuz

| Video | İzlenme | 30. sn'de kalan | Ort. izleme | Not |
|---|---|---|---|---|
| ESP32 #1 Kurulum (10:35) | **9.300** | %53 | 3:11 (%30) | 137 paylaşım, 186 beğeni, izlenme Kasım'da hızlanıyor |
| ESP32 #2 Pinler (7:22) | 1.900 | %64 | 3:26 (%46) | izleyici çoğu #1'den geliyor |
| ESP32 #10 Refleks oyunu (6:25) | ~380 | %37 | 1:08 (%17) | yeni "önce sonuç" açılışı |

Ep01 trafik kaynakları (ömür boyu): **Göz atma (ana sayfa) %68,6**, önerilen videolar %20, YouTube arama yalnız
%2,8. Önerildiği videolar: "38 Arduino Sensors You Should Know", "How to Set Up ESP32 with Arduino IDE in 3 min",
"ESP32 DevKit v1 Explained". Arama terimleri: "arduino ide" en üstte. Dış trafik: Google, WhatsApp, meta.ai.

Çıkan dersler:
1. **Kurulum videosu ana sayfa motoru.** YouTube onu yeni başlayanlara kendisi öneriyor (arama değil). "START HERE"
   küçük resmi + başlangıç vaadi çalışıyor; insanlar onu arkadaşına/öğrencisine gönderiyor (paylaşım çok yüksek).
   Daha önce "Ep01 arama ile geliyor" sanıyorduk — veri öyle demiyor.
2. **İlk 30 saniye kaçak.** Ep01 6,7 sn sessiz giriş + kanal tanıtımı + ön koşullar + "bu 1. bölüm" ile açılıyor
   → izleyicinin %47'si gidiyor. Ep10 iyi bir sonuçla açılıyor ama 17–26. saniyeler arasında 9 sn'lik jenerik/sting
   boşluğu var → %63 gidiyor. **İlk 30 saniyede hiç ölü an olmayacak** (jenerik, sessizlik, kanal adı yok).
3. **Kalanlar kalıyor.** Ep01 ve Ep02 eğrisi 1,5. dakikadan sonra düz: adım adım takip eden öğrenen izleyici videoyu
   bırakmıyor. Paketleme öğrenme niyetiyle uyumlu olmalı. "Oyun yaptım" paketi meraklı ama sabırsız izleyici
   getiriyor (Ep10: %17).

## 2. Nişte kurulum aramaları

- **Örnek model:** MK Smart Creation "How to Install Arduino IDE and Upload Code to Arduino UNO" (2025, 12 dk,
  631 bin) EN, HI, PT ve ES aramalarının hepsinde ilk sıralarda. **Tek bir "kur + ilk kodu yükle" videosu birçok
  dilde aynı anda sıralanıyor.** Bizim 1. bölüm tam bu formatta olacak, üstüne çok dilli ses.
- **Rakiplerin çoğu eski:** ilk sonuçların medyan yılı 2022–2024. Birçoğu eski IDE 1.x ve Windows 10 ile çekilmiş.
  Güncel IDE 2.x + "2026" etiketi bir boşluk.
- **En büyük dert port ve sürücü:** "Arduino COM port not found" 766 bin, CH340 sürücü videoları her dilde var.
  Kitlerdeki Uno'ların çoğu CH340 çipli klon (Türkiye ve Hindistan setleri dahil). 1. bölüm bunu çözmeli; ayrı
  bir "sorun giderme" bölümü (chapter) hem arama hem izlenme kazandırır.
- **Türkçe neredeyse boş:** "arduino ide kurulumu" ilk sonuçların medyanı 1.822; 2025–2026'da çekilmiş Türkçe kurulum
  videoları 2–6 bin izlenmede. "arduino kurulumu" araması hâlâ Robotistan'ın 2018 videosunda (1,2 milyon, eski IDE).
- Hintçe ve İspanyolcada talep büyük (Hintçe kurulum medyanı 224 bin, İspanyolca "primeros pasos" 567 bin).

## 3. 1. bölümün tasarımı (sonuç)

**Çalışma başlığı (EN):** "Arduino Uno Setup in 10 Minutes: IDE 2, Drivers, First Code | Arduino Made Simple #1"
(ilk 60 karakterde konu + vaat; her dilde yerelleştirilir). **Küçük resim:** "START HERE" (kanıtlanmış) + 3D Uno,
başlığı tekrar etmeyen 2–3 kelime.

| Zaman | İçerik |
|---|---|
| 0:00–0:10 | Uno'da kendi deseninle yanıp sönen LED (sonuç). "10 dakika sonra bu senin kartın." Jenerik yok. |
| 0:10–0:30 | Gerekenler: Uno ya da klon, USB kablosu (yazıcı kablosu tipi, veri kablosu olmalı), bilgisayar. |
| Bölüm 1 | Arduino IDE 2'yi indir ve kur (Windows ana akış, Mac/Linux için kısa not). |
| Bölüm 2 | Kartı tak: orijinal mi klon mu? Klonun CH340 sürücüsü (port görünmüyorsa). |
| Bölüm 3 | Kart ve port seçimi. |
| Bölüm 4 | İlk yükleme: Blink, sonra tek sayıyı değiştirip kendi desenin ("aha" anı: kartı sen programladın). |
| Bölüm 5 | Kart sana cevap veriyor: Serial Monitor'de ilk mesaj. |
| Bölüm 6 | En sık 4 hata ve çözümü (port gri, `stk500_getsync(): not in sync`, erişim reddedildi, yükleme takıldı). |
| Son 15 sn | 2. bölümün (park sensörü) 5 sn'lik fragmanı. |

- Her adım ayrı bölüm (chapter): izleyici takıldığı yere atlar, eğri düz kalır.
- Kodlar (Blink, kendi desen, Serial) simülatörde doğrulanır; hata mesajları gerçek metinleriyle gösterilir.
- Her yıl başlık/küçük resim yılı güncellenir (kurulum videosu kalıcı/evergreen).
- Shorts (TR + EN): "Port görünmüyor mu? 20 saniyede çözüm" ve "İlk Arduino kodun: tek sayıyı değiştir".

## 4. ESP32 tarafı için öneri (onay gerekir — yayındaki video)

Ep01'in ilk 27 saniyesi Studio Düzenleyici ile kırpılabilir (yeniden yükleme gerekmez); 30. saniye kaçağını azaltır.
Risk: dublaj ses izleri ve altyazıların hizası — denemeden önce kontrol edilmeli. Yeni ESP32 bölümlerinde
sting/jenerik 0:30'dan sonra ya da hiç.
