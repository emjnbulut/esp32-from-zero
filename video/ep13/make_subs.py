"""DRAFT (English script not approved by the creator yet).
Source of video/ep13/subs/<lang>.json (subtitle-only languages: id ar ru de fr vi ja).
Follows the "sub" field of script.json where present, else "text" (none in ep13: numbers are words,
the IP address is written digit by digit in words like the English narration; code names stay in Latin letters:
DHT11, isnan, millis, dht.begin, readTemperature, readHumidity, Library Manager).
en/tr subtitles come from script.json; hi/pt/es subtitles are the dub texts themselves (video/ep13/dub/*.json),
see PRODUCTION_GUIDELINES.md section 6.
Usage: python video/ep13/make_subs.py"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
IDS = [s["id"] for s in json.loads((ROOT / "script.json").read_text(encoding="utf-8"))["segments"]]

L = {}
L["id"] = [
    # s01
    "Aku meniup kotak biru kecil ini... dan kelembapannya melonjak dari empat puluh menjadi sembilan puluh persen.",
    # s02
    "Ponselku menampilkan angka yang sama, dan angkanya diperbarui sendiri. Tanpa aplikasi, tanpa router.",
    # s03
    "Satu sensor murah, satu kabel data, dan tiga baris kode yang mengerjakan tugas utamanya.",
    # s04
    "Hari ini kita membuat stasiun cuaca untuk kamarmu. LED warnanya dari episode enam, halaman ponselnya dari episode dua belas.",
    # s05
    "Ini DHT11. Di dalam sangkar birunya ada dua sensor: satu untuk suhu, satu untuk kelembapan.",
    # s06
    "Bagian kelembapannya adalah pelat kecil yang menyerap air dari udara. Udara makin basah, makin banyak air di pelat, dan nilai listriknya berubah.",
    # s07
    "Bagian suhunya adalah termistor mungil: resistor yang nilainya berubah mengikuti panas.",
    # s08
    "Sebuah chip kecil di dalamnya mengukur keduanya, lalu mengirimkannya lewat satu kabel sebagai deretan cepat pulsa pendek dan panjang.",
    # s09
    "Menerjemahkan pulsa itu secara manual itu sulit. Jadi kita memakai library: buku frasa yang ditulis orang lain. Sensor berbicara dengan pulsa, library mengubahnya menjadi angka. Bedanya: kode buku frasa itu disalin ke sketch-mu saat kamu mengunggah.",
    # s10
    "Di Arduino IDE, buka Library Manager, cari DHT sensor library, dan pasang yang dibuat oleh Adafruit. Saat ditanya soal Unified Sensor, pilih install all.",
    # s11
    "Ini pengkabelannya dari tepat di atas. LED warna tetap di breadboard depan, persis seperti episode lalu: pin 25, 26, dan 27.",
    # s12
    "DHT11 dipasang di breadboard belakang. Baca label pada tiga pinnya: plus ke 3,3 volt, minus ke ground, dan out ke pin 4.",
    # s12b
    "Pin lurus? Tekan saja langsung. Pin bengkok atau pendek? Pakai tiga kabel female-to-male dari kit.",
    # s13
    "Resistor kecil yang dibutuhkan jalur data sudah ada di modulnya, jadi cukup tiga kabel saja.",
    # s13b
    "Sedang merakit bersama? Jeda di sini: ini semua sambungannya.",
    # s14
    "Di kode, satu baris membuat sensornya: pin mana, dan model apa. Di setup, dht.begin membangunkannya.",
    # s15
    "Lalu tiga baris yang penting: baca suhu (readTemperature), baca kelembapan (readHumidity), dan cetak keduanya.",
    # s16
    "Satu aturan: DHT11 berbicara pelan. Ia hanya bisa menjawab sekitar dua detik sekali, jadi timer millis menanyainya setiap dua detik, tidak lebih cepat.",
    # s17
    "Kadang ia tidak menjawab sama sekali. Saat itu nilainya bukan angka, dan isnan memeriksa tepat hal itu. Kita tampilkan tidak ada jawaban, alih-alih suhu yang salah.",
    # s18
    "LED warna memberi tahu bagaimana rasanya ruangan sekilas saja: hijau nyaman, merah panas, biru dingin, ungu lembap, dan kuning kering.",
    # s19
    "Warnanya mengikuti aturan sederhana: di atas 27 itu panas, di bawah 18 itu dingin, lalu lembap atau kering. Ubah angkanya sesuai seleramu.",
    # s20
    "Halaman ponselnya memakai ide episode dua belas: board membuka Wi-Fi sendiri. Di nomor rumahnya, satu sembilan dua titik satu enam delapan titik empat titik satu, kamu melihat nilai yang sama.",
    # s21
    "Satu baris tambahan di halaman membuatnya memuat ulang sendiri setiap lima detik, jadi kamu tidak pernah menekan segarkan.",
    # s22
    "Sekarang tiup sensornya, dan lihat kelembapan naik di ponsel: 40, 60, 90 persen, dan lampunya berubah ungu. Tunggu semenit, dan ia perlahan mengering kembali.",
    # s23
    "Masalah umum: halaman bilang tidak ada jawaban, dan lampunya tetap mati. Sering kali kabel datanya tidak di pin 4, atau plus dan minus tertukar.",
    # s24
    "Satu lagi: suhunya terbaca agak tinggi. Board menghangatkan udara di sekitarnya, jadi beri sensor sedikit jarak. Dan DHT11 adalah sensor kasar: kurang lebih selisih dua derajat.",
    # s25
    "Giliranmu: ingat suhu tertinggi dan terendah sejak dinyalakan, lalu tampilkan di halaman ponsel.",
    # s26
    "Kode lengkap dan solusinya ada di folder pelajaran, tautannya di bawah. Berapa kelembapan di kamarmu sekarang? Tulis di komentar.",
    # s27
    "Lain kali, kita ubah pisang menjadi piano. Sampai jumpa di sana.",
]
L["ar"] = [
    # s01
    "أنفخ على هذه العلبة الزرقاء الصغيرة... فتقفز الرطوبة من أربعين إلى تسعين في المئة.",
    # s02
    "يعرض هاتفي الأرقام نفسها، وتتحدث من تلقاء نفسها. بلا تطبيق، بلا راوتر.",
    # s03
    "حساس رخيص واحد، وسلك بيانات واحد، وثلاثة أسطر برمجية تؤدي العمل الحقيقي.",
    # s04
    "اليوم نبني محطة طقس لغرفتك. الـ LED الملوّن من الحلقة السادسة، وصفحة الهاتف من الحلقة الثانية عشرة.",
    # s05
    "هذا هو DHT11. داخل القفص الأزرق يوجد حساسان: واحد للحرارة وواحد للرطوبة.",
    # s06
    "جزء الرطوبة عبارة عن صفيحة صغيرة تمتص الماء من الهواء. هواء أكثر بللًا يعني ماءً أكثر في الصفيحة، وتتغير قيمتها الكهربائية.",
    # s07
    "وجزء الحرارة هو ثيرمستور صغير: مقاومة تتغير قيمتها مع الحرارة.",
    # s08
    "شريحة صغيرة بالداخل تقيس الاثنين، وترسلهما عبر سلك واحد كسلسلة سريعة من النبضات القصيرة والطويلة.",
    # s09
    "فك شيفرة تلك النبضات يدويًا صعب. لذلك نستخدم مكتبة: كتاب عبارات كتبه شخص آخر. يتحدث الحساس بالنبضات، وتحوّلها المكتبة إلى أرقام. الفرق هو أن كود كتاب العبارات يُنسخ إلى السكتش عند الرفع.",
    # s10
    "في Arduino IDE، افتح Library Manager، وابحث عن DHT sensor library، وثبّت المكتبة التي من Adafruit. وعندما يسأل عن Unified Sensor، اختر install all.",
    # s11
    "هذه هي التوصيلات من الأعلى مباشرة. يبقى الـ LED الملوّن على لوحة التجارب الأمامية تمامًا كما في الحلقة الماضية: الأطراف 25 و26 و27.",
    # s12
    "يوضع DHT11 على لوحة التجارب الخلفية. اقرأ الكتابة على أطرافه الثلاثة: الموجب إلى 3,3 فولت، والسالب إلى GND، وout إلى الطرف 4.",
    # s12b
    "الأطراف مستقيمة؟ ادفعه مباشرة. معوجّة أو قصيرة؟ استخدم ثلاثة أسلاك أنثى-ذكر من الطقم.",
    # s13
    "المقاومة الصغيرة التي يحتاجها خط البيانات موجودة بالفعل على الوحدة، لذا تكفي ثلاثة أسلاك فقط.",
    # s13b
    "تبني معي؟ توقف هنا: هذه كل التوصيلات.",
    # s14
    "في الكود، سطر واحد ينشئ الحساس: أي طرف، وأي طراز. وفي setup، يوقظه dht.begin.",
    # s15
    "ثم الأسطر الثلاثة المهمة: اقرأ الحرارة readTemperature، واقرأ الرطوبة readHumidity، واطبعهما.",
    # s16
    "قاعدة واحدة: DHT11 بطيء الكلام. لا يستطيع الإجابة إلا مرة كل ثانيتين تقريبًا، لذا يسأله مؤقت millis كل ثانيتين، لا أسرع.",
    # s17
    "أحيانًا لا يجيب إطلاقًا. عندها تكون القيمة ليست رقمًا، وisnan تتحقق من ذلك تمامًا. نعرض لا توجد إجابة، بدلًا من حرارة خاطئة.",
    # s18
    "يخبرك الـ LED الملوّن بحال الغرفة بنظرة واحدة: الأخضر مريح، والأحمر حار، والأزرق بارد، والبنفسجي رطب، والأصفر جاف.",
    # s19
    "تتبع الألوان قاعدة بسيطة: فوق 27 حار، وتحت 18 بارد، ثم رطب أو جاف. غيّر الأرقام حسب ذوقك.",
    # s20
    "صفحة الهاتف هي فكرة الحلقة الثانية عشرة: تفتح اللوحة شبكة Wi-Fi خاصة بها. وعلى رقم بيتها، واحد تسعة اثنان نقطة واحد ستة ثمانية نقطة أربعة نقطة واحد، ترى القيم نفسها.",
    # s21
    "سطر إضافي واحد في الصفحة يجعلها تعيد تحميل نفسها كل خمس ثوانٍ، فلا تضغط تحديث أبدًا.",
    # s22
    "الآن انفخ عليه وشاهد الرطوبة ترتفع على الهاتف: 40 ثم 60 ثم 90 في المئة، ويتحول الضوء إلى البنفسجي. انتظر دقيقة فتجف ببطء من جديد.",
    # s23
    "مشكلة شائعة: تقول الصفحة لا توجد إجابة، ويبقى الضوء مطفأً. في الغالب سلك البيانات ليس على الطرف 4، أو الموجب والسالب مقلوبان.",
    # s24
    "مشكلة أخرى: قراءة الحرارة أعلى قليلًا. فاللوحة تسخّن الهواء حولها، لذا امنح الحساس مسافة صغيرة. وDHT11 حساس تقريبي: بزيادة أو نقصان درجتين.",
    # s25
    "دورك: تذكّر أعلى وأدنى درجة حرارة منذ التشغيل، واعرضهما على صفحة الهاتف.",
    # s26
    "الكود الكامل والحل موجودان في مجلد الدرس، والرابط أدناه. كم تبلغ الرطوبة في غرفتك الآن؟ أخبرني في التعليقات.",
    # s27
    "في المرة القادمة، نحوّل الموز إلى بيانو. أراكم هناك.",
]
L["ru"] = [
    # s01
    "Я дышу на эту маленькую синюю коробочку... и влажность подскакивает с сорока до девяноста процентов.",
    # s02
    "Мой телефон показывает те же цифры, и они обновляются сами. Без приложения, без роутера.",
    # s03
    "Один недорогой датчик, один провод данных и три строки кода, которые делают главную работу.",
    # s04
    "Сегодня мы собираем метеостанцию для твоей комнаты. Цветной светодиод из шестого выпуска, страница на телефоне из двенадцатого.",
    # s05
    "Это DHT11. Внутри синей решётки два датчика: один для температуры, другой для влажности.",
    # s06
    "Датчик влажности это маленькая пластинка, которая впитывает влагу из воздуха. Чем влажнее воздух, тем больше воды в пластинке, и её электрическое значение меняется.",
    # s07
    "Датчик температуры это крошечный термистор: резистор, сопротивление которого меняется от тепла.",
    # s08
    "Маленький чип внутри измеряет оба значения и отправляет их по одному проводу в виде быстрой череды коротких и длинных импульсов.",
    # s09
    "Расшифровывать эти импульсы вручную тяжело. Поэтому мы берём библиотеку: разговорник, который написал кто-то другой. Датчик говорит импульсами, библиотека переводит их в числа. Разница в том, что код разговорника копируется в ваш скетч при загрузке.",
    # s10
    "В Arduino IDE откройте Library Manager, найдите DHT sensor library и установите библиотеку от Adafruit. Когда спросит про Unified Sensor, выберите install all.",
    # s11
    "Вот подключение строго сверху. Цветной светодиод остаётся на передней макетной плате, как в прошлом выпуске: пины 25, 26 и 27.",
    # s12
    "DHT11 ставим на заднюю макетную плату. Прочитай надписи на его трёх выводах: плюс к 3,3 В, минус к GND, а out к пину 4.",
    # s12b
    "Выводы прямые? Просто вставь. Погнутые или короткие? Возьми три провода «мама-папа» из набора.",
    # s13
    "Маленький резистор, нужный линии данных, уже стоит на самом модуле, так что достаточно трёх проводов.",
    # s13b
    "Собираешь вместе со мной? Поставь на паузу: вот все соединения.",
    # s14
    "В коде одна строка создаёт датчик: какой пин и какая модель. В setup его будит dht.begin.",
    # s15
    "Затем три главные строки: readTemperature, readHumidity и вывод на экран.",
    # s16
    "Одно правило: DHT11 говорит медленно. Он может отвечать примерно раз в две секунды, поэтому таймер millis опрашивает его каждые две секунды, не чаще.",
    # s17
    "Иногда он вообще не отвечает. Тогда значение не является числом, и isnan проверяет именно это. Мы показываем нет ответа вместо неверной температуры.",
    # s18
    "Цветной светодиод с одного взгляда показывает, каково в комнате: зелёный — приятно, красный — жарко, синий — холодно, фиолетовый — сыро, жёлтый — сухо.",
    # s19
    "Цвета подчиняются простому правилу: выше 27 — жарко, ниже 18 — холодно, дальше сыро или сухо. Поменяй числа под себя.",
    # s20
    "Страница на телефоне это идея из двенадцатого эпизода: плата открывает собственный Wi-Fi. По её номеру дома, один девять два точка один шесть восемь точка четыре точка один, вы видите те же значения.",
    # s21
    "Одна дополнительная строка на странице заставляет её перезагружаться каждые пять секунд, так что вам не нужно нажимать обновление.",
    # s22
    "Теперь подуй на датчик и смотри, как растёт влажность на телефоне: 40, 60, 90 процентов, и свет становится фиолетовым. Подожди минуту, и она медленно снова падает.",
    # s23
    "Частая проблема: страница пишет «нет ответа», а светодиод не горит. Чаще всего провод данных не на пине 4, или перепутаны плюс и минус.",
    # s24
    "Ещё одна: температура чуть завышена. Плата нагревает воздух вокруг себя, поэтому отодвиньте датчик немного в сторону. Да и DHT11 грубый датчик: плюс-минус два градуса.",
    # s25
    "Ваша очередь: запомните самую высокую и самую низкую температуру с момента включения и покажите их на странице в телефоне.",
    # s26
    "Полный код и решение лежат в папке урока, ссылка ниже. Какая сейчас влажность у вас в комнате? Напишите в комментариях.",
    # s27
    "В следующий раз мы превратим бананы в пианино. Увидимся там.",
]
L["de"] = [
    # s01
    "Ich hauche auf dieses kleine blaue Kästchen... und die Luftfeuchtigkeit springt von vierzig auf neunzig Prozent.",
    # s02
    "Mein Handy zeigt dieselben Zahlen, und sie aktualisieren sich von selbst. Keine App, kein Router.",
    # s03
    "Ein günstiger Sensor, eine Datenleitung und drei Zeilen Code, die die eigentliche Arbeit machen.",
    # s04
    "Heute bauen wir eine Wetterstation für dein Zimmer. Die Farb-LED kommt aus Folge sechs, die Handy-Seite aus Folge zwölf.",
    # s05
    "Das ist der DHT11. Im blauen Käfig sitzen zwei Sensoren: einer für Temperatur, einer für Luftfeuchtigkeit.",
    # s06
    "Der Feuchtigkeitsteil ist eine kleine Platte, die Wasser aus der Luft aufnimmt. Feuchtere Luft, mehr Wasser in der Platte, und ihr elektrischer Wert ändert sich.",
    # s07
    "Der Temperaturteil ist ein winziger Thermistor: ein Widerstand, dessen Wert sich mit der Wärme ändert.",
    # s08
    "Ein kleiner Chip darin misst beides und schickt es über eine Leitung als schnelle Reihe kurzer und langer Impulse.",
    # s09
    "Diese Impulse von Hand zu entschlüsseln ist schwer. Darum nutzen wir eine Bibliothek: ein Sprachführer, den jemand anderes geschrieben hat. Der Sensor spricht in Impulsen, die Bibliothek macht Zahlen daraus. Der Unterschied: Der Code des Sprachführers wird beim Hochladen in deinen Sketch kopiert.",
    # s10
    "Öffne in der Arduino IDE den Library Manager, suche nach DHT sensor library und installiere die von Adafruit. Wenn nach Unified Sensor gefragt wird, wähle install all.",
    # s11
    "Hier ist die Verkabelung von direkt oben. Die Farb-LED bleibt auf dem vorderen Breadboard, genau wie in der letzten Folge: Pins 25, 26 und 27.",
    # s12
    "Der DHT11 kommt auf das hintere Breadboard. Lies die Beschriftung an seinen drei Pins: Plus an 3,3 Volt, Minus an GND und out an Pin 4.",
    # s12b
    "Gerade Pins? Einfach reindrücken. Verbogene oder kurze Pins? Nimm drei Buchse-Stecker-Kabel aus dem Set.",
    # s13
    "Der kleine Widerstand, den die Datenleitung braucht, sitzt schon auf dem Modul, also reichen drei Kabel.",
    # s13b
    "Baust du mit? Pausiere hier: Das sind alle Verbindungen.",
    # s14
    "Im Code legt eine Zeile den Sensor an: welcher Pin und welches Modell. Im setup weckt dht.begin ihn auf.",
    # s15
    "Dann die drei wichtigen Zeilen: readTemperature, readHumidity und beides ausgeben.",
    # s16
    "Eine Regel: Der DHT11 redet langsam. Er kann nur etwa alle zwei Sekunden antworten, darum fragt ihn ein millis-Timer alle zwei Sekunden, nicht öfter.",
    # s17
    "Manchmal antwortet er gar nicht. Dann ist der Wert keine Zahl, und isnan prüft genau das. Wir zeigen keine Antwort statt einer falschen Temperatur.",
    # s18
    "Die Farb-LED zeigt dir auf einen Blick, wie sich das Zimmer anfühlt: Grün ist angenehm, Rot ist heiß, Blau ist kalt, Lila ist feucht und Gelb ist trocken.",
    # s19
    "Die Farben folgen einer einfachen Regel: über 27 ist heiß, unter 18 ist kalt, dann feucht oder trocken. Ändere die Zahlen nach deinem Geschmack.",
    # s20
    "Die Handyseite ist die Idee aus Folge zwölf: Das Board öffnet sein eigenes Wi-Fi. Unter seiner Hausnummer, eins neun zwei Punkt eins sechs acht Punkt vier Punkt eins, siehst du dieselben Werte.",
    # s21
    "Eine extra Zeile in der Seite lässt sie sich alle fünf Sekunden selbst neu laden, du tippst also nie auf Aktualisieren.",
    # s22
    "Jetzt puste darauf und sieh zu, wie die Luftfeuchtigkeit auf dem Handy steigt: 40, 60, 90 Prozent, und das Licht wird lila. Warte eine Minute, dann trocknet es langsam wieder ab.",
    # s23
    "Ein häufiges Problem: Die Seite zeigt keine Antwort, und das Licht bleibt aus. Meistens liegt die Datenleitung nicht an Pin 4, oder Plus und Minus sind vertauscht.",
    # s24
    "Noch eines: Die Temperatur wirkt etwas zu hoch. Das Board wärmt die Luft um sich herum, gib dem Sensor also etwas Abstand. Und der DHT11 ist ein grober Sensor: plus oder minus zwei Grad.",
    # s25
    "Du bist dran: Merke dir die höchste und die niedrigste Temperatur seit dem Einschalten und zeige sie auf der Handyseite.",
    # s26
    "Den vollständigen Code und die Lösung findest du im Lektionsordner, unten verlinkt. Wie hoch ist die Luftfeuchtigkeit gerade in deinem Zimmer? Schreib es in die Kommentare.",
    # s27
    "Nächstes Mal verwandeln wir Bananen in ein Klavier. Bis dann.",
]
L["fr"] = [
    # s01
    "Je souffle sur ce petit boîtier bleu... et l'humidité passe de quarante à quatre-vingt-dix pour cent.",
    # s02
    "Mon téléphone affiche les mêmes chiffres, et ils se mettent à jour tout seuls. Pas d'appli, pas de box.",
    # s03
    "Un capteur bon marché, un fil de données, et trois lignes de code qui font le vrai travail.",
    # s04
    "Aujourd'hui, nous construisons une station météo pour ta chambre. La LED de couleur vient de l'épisode six, la page du téléphone de l'épisode douze.",
    # s05
    "Voici le DHT11. Dans la cage bleue il y a deux capteurs : un pour la température, un pour l'humidité.",
    # s06
    "La partie humidité est une petite plaque qui absorbe l'eau de l'air. Plus l'air est humide, plus il y a d'eau dans la plaque, et sa valeur électrique change.",
    # s07
    "La partie température est une minuscule thermistance : une résistance dont la valeur change avec la chaleur.",
    # s08
    "Une petite puce à l'intérieur mesure les deux et les envoie sur un seul fil comme une suite rapide d'impulsions courtes et longues.",
    # s09
    "Décoder ces impulsions à la main est difficile. Alors on utilise une bibliothèque : un guide de conversation écrit par quelqu'un d'autre. Le capteur parle en impulsions, la bibliothèque les transforme en nombres. La différence : le code du guide est copié dans ton sketch au téléversement.",
    # s10
    "Dans Arduino IDE, ouvre le Library Manager, cherche DHT sensor library et installe celle d'Adafruit. Quand il demande pour Unified Sensor, choisis install all.",
    # s11
    "Voici le câblage vu de dessus. La LED de couleur reste sur la plaque d'essai avant, exactement comme dans l'épisode précédent : broches 25, 26 et 27.",
    # s12
    "Le DHT11 se place sur la plaque d'essai arrière. Lis les inscriptions de ses trois broches : plus au 3,3 V, moins à GND, et out à la broche 4.",
    # s12b
    "Broches droites ? Enfonce-le directement. Broches tordues ou courtes ? Utilise trois fils femelle-mâle du kit.",
    # s13
    "La petite résistance dont la ligne de données a besoin est déjà sur le module, donc trois fils suffisent.",
    # s13b
    "Tu construis en même temps ? Mets en pause : voici toutes les connexions.",
    # s14
    "Dans le code, une ligne crée le capteur : quelle broche et quel modèle. Dans setup, dht.begin le réveille.",
    # s15
    "Puis les trois lignes essentielles : readTemperature, readHumidity, et les afficher.",
    # s16
    "Une règle : le DHT11 parle lentement. Il ne peut répondre qu'environ toutes les deux secondes, donc un minuteur millis l'interroge toutes les deux secondes, pas plus vite.",
    # s17
    "Parfois il ne répond pas du tout. Alors la valeur n'est pas un nombre, et isnan vérifie exactement cela. On affiche pas de réponse au lieu d'une fausse température.",
    # s18
    "La LED de couleur te dit d'un coup d'œil comment se sent la pièce : vert, agréable ; rouge, chaud ; bleu, froid ; violet, humide ; jaune, sec.",
    # s19
    "Les couleurs suivent une règle simple : au-dessus de 27, c'est chaud ; en dessous de 18, c'est froid ; ensuite humide ou sec. Change les chiffres selon tes goûts.",
    # s20
    "La page téléphone reprend l'idée de l'épisode douze : la carte ouvre son propre Wi-Fi. À son numéro de maison, un neuf deux point un six huit point quatre point un, tu vois les mêmes valeurs.",
    # s21
    "Une ligne en plus dans la page la fait se recharger toute seule toutes les cinq secondes, donc tu n'appuies jamais sur actualiser.",
    # s22
    "Maintenant souffle dessus et regarde l'humidité grimper sur le téléphone : 40, 60, 90 pour cent, et la lumière devient violette. Attends une minute, elle redescend doucement.",
    # s23
    "Un problème courant : la page affiche pas de réponse, et la lumière reste éteinte. Le plus souvent, le fil de données n'est pas sur la broche 4, ou le plus et le moins sont inversés.",
    # s24
    "Un autre : la température paraît un peu élevée. La carte réchauffe l'air autour d'elle, alors éloigne un peu le capteur. Et le DHT11 est un capteur approximatif : à deux degrés près.",
    # s25
    "À toi : mémorise la température la plus haute et la plus basse depuis la mise sous tension, et affiche-les sur la page téléphone.",
    # s26
    "Le code complet et la solution sont dans le dossier de la leçon, en lien ci-dessous. Quelle est l'humidité dans ta pièce en ce moment ? Dis-le-moi en commentaire.",
    # s27
    "La prochaine fois, on transforme des bananes en piano. À tout de suite là-bas.",
]
L["vi"] = [
    # s01
    "Tôi thổi vào chiếc hộp xanh nhỏ này... và độ ẩm nhảy từ bốn mươi lên chín mươi phần trăm.",
    # s02
    "Điện thoại của tôi hiện cùng những con số đó, và chúng tự cập nhật. Không ứng dụng, không router.",
    # s03
    "Một cảm biến rẻ tiền, một dây dữ liệu, và ba dòng mã làm phần việc chính.",
    # s04
    "Hôm nay chúng ta làm một trạm thời tiết cho căn phòng của bạn. Đèn LED màu lấy từ tập sáu, trang điện thoại lấy từ tập mười hai.",
    # s05
    "Đây là DHT11. Bên trong lồng xanh có hai cảm biến: một cho nhiệt độ, một cho độ ẩm.",
    # s06
    "Phần độ ẩm là một tấm nhỏ thấm nước từ không khí. Không khí càng ẩm, càng nhiều nước trên tấm, và giá trị điện của nó thay đổi.",
    # s07
    "Phần nhiệt độ là một nhiệt điện trở tí hon: điện trở có giá trị thay đổi theo nhiệt.",
    # s08
    "Một con chip nhỏ bên trong đo cả hai, rồi gửi qua một dây thành chuỗi nhanh gồm các xung ngắn và dài.",
    # s09
    "Giải mã các xung đó bằng tay rất khó. Vì vậy ta dùng thư viện: một cuốn sách mẫu câu do người khác viết. Cảm biến nói bằng xung, thư viện biến chúng thành con số. Khác biệt là: mã của cuốn sách mẫu câu được chép vào sketch của bạn khi nạp.",
    # s10
    "Trong Arduino IDE, mở Library Manager, tìm DHT sensor library và cài bản của Adafruit. Khi nó hỏi về Unified Sensor, hãy chọn install all.",
    # s11
    "Đây là cách đấu dây nhìn thẳng từ trên xuống. Đèn LED màu vẫn ở breadboard phía trước, y như tập trước: chân 25, 26 và 27.",
    # s12
    "DHT11 được cắm lên breadboard phía sau. Đọc nhãn trên ba chân của nó: cực dương nối 3,3 V, cực âm nối GND, và out nối chân 4.",
    # s12b
    "Chân thẳng à? Cứ ấn thẳng vào. Chân cong hoặc ngắn? Dùng ba dây cái-đực trong bộ kit.",
    # s13
    "Điện trở nhỏ mà đường dữ liệu cần đã có sẵn trên mô-đun, nên chỉ cần ba dây là đủ.",
    # s13b
    "Bạn đang làm theo? Hãy tạm dừng ở đây: đây là tất cả các kết nối.",
    # s14
    "Trong mã, một dòng tạo cảm biến: chân nào và mẫu nào. Trong setup, dht.begin đánh thức nó.",
    # s15
    "Rồi ba dòng quan trọng nhất: readTemperature, readHumidity, và in chúng ra.",
    # s16
    "Một quy tắc: DHT11 nói chậm. Nó chỉ có thể trả lời khoảng hai giây một lần, nên bộ đếm millis hỏi nó mỗi hai giây, không nhanh hơn.",
    # s17
    "Đôi khi nó không trả lời chút nào. Khi đó giá trị không phải là số, và isnan kiểm tra đúng điều đó. Ta hiện không có câu trả lời thay vì nhiệt độ sai.",
    # s18
    "Đèn LED màu cho bạn biết căn phòng thế nào chỉ trong một cái nhìn: xanh lá là dễ chịu, đỏ là nóng, xanh dương là lạnh, tím là ẩm, và vàng là khô.",
    # s19
    "Các màu theo một quy tắc đơn giản: trên 27 là nóng, dưới 18 là lạnh, rồi đến ẩm hoặc khô. Hãy đổi các con số theo ý bạn.",
    # s20
    "Trang điện thoại là ý tưởng từ tập mười hai: bo mạch tự mở Wi-Fi riêng. Ở số nhà của nó, một chín hai chấm một sáu tám chấm bốn chấm một, bạn thấy cùng các giá trị đó.",
    # s21
    "Một dòng thêm trong trang giúp nó tự tải lại mỗi năm giây, nên bạn không bao giờ phải bấm làm mới.",
    # s22
    "Giờ hãy thổi vào nó và xem độ ẩm tăng trên điện thoại: 40, 60, 90 phần trăm, và đèn chuyển sang màu tím. Chờ một phút, nó sẽ từ từ khô lại.",
    # s23
    "Một vấn đề thường gặp: trang báo không có phản hồi, và đèn vẫn tắt. Thường thì dây dữ liệu không ở chân 4, hoặc cực dương và cực âm bị đảo.",
    # s24
    "Một lỗi nữa: nhiệt độ đọc hơi cao. Bo mạch làm ấm không khí xung quanh nó, nên hãy đặt cảm biến cách ra một chút. Và DHT11 là cảm biến thô: sai số khoảng hai độ.",
    # s25
    "Đến lượt bạn: ghi nhớ nhiệt độ cao nhất và thấp nhất từ lúc bật nguồn, rồi hiện chúng lên trang điện thoại.",
    # s26
    "Mã đầy đủ và lời giải nằm trong thư mục bài học, liên kết ở dưới. Độ ẩm trong phòng bạn lúc này là bao nhiêu? Hãy cho tôi biết trong phần bình luận.",
    # s27
    "Lần tới, chúng ta biến chuối thành đàn piano. Hẹn gặp lại ở đó.",
]
L["ja"] = [
    # s01
    "この小さな青い箱に息を吹きかけると... 湿度が四十から九十パーセントに跳ね上がります。",
    # s02
    "スマホにも同じ数字が出て、自動で更新されます。アプリもルーターもいりません。",
    # s03
    "安いセンサーひとつ、データ線一本、そして肝心な働きをするコード三行だけです。",
    # s04
    "今日は部屋用の気象ステーションを作ります。カラーLEDは第六回、スマホのページは第十二回のものです。",
    # s05
    "これがDHT11です。青いケージの中に、温度用と湿度用の二つのセンサーが入っています。",
    # s06
    "湿度の部分は、空気中の水分を吸う小さな板です。空気が湿るほど板の水分が増え、電気の値が変化します。",
    # s07
    "温度の部分は小さなサーミスタ、熱で値が変わる抵抗です。",
    # s08
    "中の小さなチップが両方を測り、短いパルスと長いパルスの速い列として一本の線で送ります。",
    # s09
    "そのパルスを手作業で読み解くのは大変です。そこでライブラリ、つまり誰かが書いた会話集を使います。センサーはパルスで話し、ライブラリがそれを数字に変えます。違いは、アップロード時に会話集のコードがスケッチへコピーされる点です。",
    # s10
    "Arduino IDEでLibrary Managerを開き、DHT sensor libraryを検索してAdafruitのものを入れます。Unified Sensorについて聞かれたらinstall allを選びます。",
    # s11
    "真上から見た配線です。カラーLEDは前回と同じく手前のブレッドボードに残し、25番、26番、27番ピンにつなぎます。",
    # s12
    "DHT11は奥のブレッドボードに挿します。三本のピンの表示を読んでください。プラスは3.3V、マイナスはGND、outは4番ピンです。",
    # s12b
    "ピンがまっすぐなら、そのまま差し込みます。曲がっていたり短かったりしたら、キットのメス-オスワイヤーを三本使います。",
    # s13
    "データ線に必要な小さな抵抗はモジュールにすでに付いているので、三本の線だけで足ります。",
    # s13b
    "一緒に作っていますか？ ここで一時停止してください。これが接続のすべてです。",
    # s14
    "コードでは、一行でピンと機種を指定してセンサーを作ります。setupの中でdht.beginがセンサーを起こします。",
    # s15
    "そして肝心な三行、readTemperatureとreadHumidityで読み取り、表示します。",
    # s16
    "ルールがひとつ。DHT11は話し方がゆっくりです。およそ二秒に一度しか答えられないので、millisタイマーで二秒ごとに尋ね、それ以上速くしません。",
    # s17
    "ときにはまったく答えないこともあります。そのとき値は数値ではなくなり、isnanがまさにそれを調べます。間違った温度の代わりに「応答なし」と表示します。",
    # s18
    "カラーLEDが部屋の状態をひと目で教えてくれます。緑は快適、赤は暑い、青は寒い、紫は湿気、黄色は乾燥です。",
    # s19
    "色は単純なルールに従います。27度より上なら暑い、18度より下なら寒い、その次は湿気か乾燥です。数字は好みに合わせて変えてください。",
    # s20
    "スマホのページは第十二回のアイデアです。ボードが自分のWi-Fiを開き、家の番地であるいち・きゅう・に・ドット・いち・ろく・はち・ドット・よん・ドット・いちで同じ値を見られます。",
    # s21
    "ページに一行足すだけで五秒ごとに自動で再読み込みされるので、更新をタップする必要はありません。",
    # s22
    "さあ息を吹きかけて、スマホで湿度が40、60、90パーセントと上がるのを見てください。ライトは紫になります。一分ほど待つと、ゆっくり乾いて戻ります。",
    # s23
    "よくある問題です。ページに応答なしと出て、ライトも消えたままなら、たいていデータ線が4番ピンにないか、プラスとマイナスが逆です。",
    # s24
    "もうひとつ、温度が少し高めに読まれることがあります。ボードが周りの空気を温めるので、センサーを少し離してください。またDHT11は大まかなセンサーで、誤差は二度ほどあります。",
    # s25
    "あなたの番です。電源を入れてからの最高温度と最低温度を覚えて、スマホのページに表示してください。",
    # s26
    "完全なコードと答えはレッスンフォルダにあり、リンクは下です。いまあなたの部屋の湿度は何パーセントですか？ コメントで教えてください。",
    # s27
    "次回はバナナをピアノに変えます。ではまた。",
]

if __name__ == "__main__":
    out = ROOT / "subs"
    out.mkdir(exist_ok=True)
    for lang, lines in L.items():
        assert len(lines) == len(IDS), (lang, len(lines), len(IDS))
        seg = dict(zip(IDS, lines))
        (out / f"{lang}.json").write_text(json.dumps({"draft": True, "lang": lang, "segments": seg}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("subs written:", ", ".join(L), f"({len(IDS)} segments each)")
