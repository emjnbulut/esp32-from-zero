# Animasyonlu eğitim videoları: çıta analizi (30 Kasım 2026)

Yöntem: 14 aramadan (how X works animation, arduino 3d animation…) öne çıkan kanallar; her birinin en çok izlenen
ilgili videosu 360p indirildi (yalnız yerel analiz, `dl/` ve `sheets/` gitignore). Ölçümler `analyze.py`
(kesme sayısı = ffmpeg sahne tespiti, konuşma hızı = altyazı), görsel inceleme = videonun ilk 2,5 dakikasından
12 eşit aralıklı kare (`sheets/*_sheet.jpg`).

| Video | İzlenme | Ort. kesme aralığı | Konuşma (kelime/dk) | Stil |
|---|---|---|---|---|
| Branch Education — Computer hardware 3D teardown | 4,0 M | kesme yok (tek akış) | 146 | fotogerçekçi 3D |
| The Engineering Mindset — Servo motors | 2,6 M | 14,5 sn | 150 | mavi blueprint 2D + gerçek çekim |
| Lesics — Stepper motor | 5,1 M | kesme yok (tek akış) | 131 | sade 3D kesit, renk kodlu |
| Robonyx — Arduino is easy, actually | 1,7 M | 7,7 sn | — | gerçek çekim + büyük yazılar |
| Robonyx — Ultrasonic sensor + Arduino | 0,6 M | 3,8 sn | 167 | gerçek çekim + 2D/3D karışık |
| learnchannel — Servo technical animation | 1,9 M | 43 sn | — | teknik 3D |
| **Bizim ESP32 #11** | — | **10 sn** | **120** | stilize 3D + Motion Canvas |

## Onları üstün yapan 8 şey (karelerden)

1. **Gerçekçi, detaylı modeller.** Branch'te çipin üstünde yazı, SMD parçalar, lehim, metal pinler, kenar pahları
   (bevel) var; ışık kenarlarda parlıyor. Bizde ESP32 modülü düz siyah bir dikdörtgen, PIR modülü üstünde iki turuncu
   disk olan yeşil bir plaka: oyuncak gibi duruyor.
2. **Işık ve derinlik.** Branch: koyu zemin, güçlü ana ışık + kenar ışığı, alan derinliği (arka plan bulanık),
   parlak yansımalar. Bizde düz turkuaz zemin, her yer eşit aydınlık, neredeyse hiç alan derinliği yok.
3. **Ölçek yolculuğu.** Branch kasadan karta, karttan çipe, çipten içine kesintisiz zoom yapıyor. Bizim 12 karenin
   8'i aynı açıdan, aynı uzaklıktan breadboard: tekdüze.
4. **Kesit ve renk kodu.** Lesics motoru kesip içini gösteriyor, enerji alan bobin turkuaza dönüyor, adımlar yan
   yana küçük karelerle karşılaştırılıyor. Bizde "içine bak" anı az ve yüzeysel.
5. **Büyük, az kelimeli etiketler.** Robonyx: dev beyaz yazı ("Voltage Regulator", "3.3V"); Lesics: kalın büyük
   harf; Branch: 3D'ye oturmuş parlayan yazı. Bizim etiketler küçük ve kalabalık ("VIN F 4h", "Ep 10 circuit"),
   telefonda okunmuyor.
6. **Tek ve tutarlı dünya.** Branch'in her karesi aynı stüdyoda; Lesics hep aynı gri zemin. Bizde yarı gerçekçi
   breadboard'un yanında düşük poligonlu kedi ve el var: iki farklı stil çarpışıyor.
7. **Sürekli görsel değişim.** Kesmeyen kanallar bile her 2–4 saniyede kamerayı hareket ettiriyor ya da bir nesneyi
   dönüştürüyor (açılma, patlatılmış görünüm, renk değişimi). Bizde sabit kalan kareler uzun.
8. **Daha hızlı anlatım.** 146–167 kelime/dk; biz 120. Bizim "nefes alarak anlat" kuralı kalıyor ama cümleler
   kısalıp sıklaşmalı.

(Engineering Mindset ve Robonyx gerçek çekim kullanıyor; biz çekim yapmadığımız için o kısmı 3D karşılıyor.
İlginç not: Engineering Mindset'in çekimleri mavi ızgaralı kesim matı üzerinde, yani seçtiğimiz masa nişin
tanıdık görüntüsü.)

## Uno serisi için 3D çıtası (bundan sonra her sahne bunu geçmeli)

| Alan | Kural |
|---|---|
| Model | Uno R3 resmi ölçülerde; pin yazıları (silkscreen), SMD parçalar, lehim noktaları, metal pinler, USB-B ve DC jak detaylı; **her kenarda bevel**. Logo yok. Her parça (HC-SR04, SG90…) aynı detay seviyesinde. |
| Malzeme | PBR: metal, plastik, PCB lak, bakır; hafif pürüz ve parmak izi dokusu (çok hafif). |
| Işık | 3 nokta stüdyo: yumuşak ana ışık + kenar ışığı + HDRI yansıma; zeminde yumuşak gölge, köşelerde vinyet. |
| Zemin | Mavi ızgaralı mat (koyu gri-lacivert ton, ince soluk ızgara, kenar cetveli) — marka yazısı yok. |
| Kamera | Her sahne için çekim listesi: geniş / orta / makro / içeri; 35-50-100 mm lensler; alan derinliği + odak kaydırma; yumuşak hızlanıp yavaşlayan hareket; ölçek yolculuğu zoom'ları. |
| Hareket | Parçalar yerine oturur (hafif taşma ve geri gelme), doğrusal hareket yok; 2–4 sn'de bir görsel değişim. |
| Kesit | Her bölümün "aha" anı gerçek kesit + renk kodu (akım = turkuaz, ses dalgası = bakır vb.) + adım adım durumlar. |
| Etiket | En fazla 2–3 kelime, büyük ve yüksek kontrast, ekranda aynı anda en fazla 2 etiket, 3D'ye bağlı ince çizgi. |
| Stil birliği | Tüm sahneler aynı stüdyo ve aynı gerçekçilik düzeyinde; oyuncak gibi düşük poligon nesne yok. |
| Anlatım | 140–155 kelime/dk hedef, kısa cümleler; dublaj sığdırma kuralı aynı (hızlandırma yok). |
| Render | Blender 5.2 EEVEE (ışın izleme, AO, bloom, hareket bulanıklığı) ana akış; kapak ve hero kareler Cycles. RTX 4060 bütçesi: 1 dk ≈ 1–2 saat EEVEE. |
| Ses | Hareketlere hafif "whoosh", takılmalara klik, alçak müzik yatağı; −14 LUFS. |

## İlk adım

Görünüm testi: Uno R3 hero modeli + mavi ızgaralı mat (iki ton) + 3 nokta ışık + alan derinliği, 3 kare
(geniş / makro pin yazıları / USB tarafı). Kullanıcı tonu ve genel görünümü onaylayınca diğer parçalar aynı
standartta modellenir.
