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
    "Hari ini kita membuat stasiun cuaca untuk kamarmu. Layarnya dari episode sepuluh, halaman ponselnya dari episode dua belas.",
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
    "Pengkabelan. Layar tetap di pin dua puluh satu dan dua puluh dua, sama seperti di episode sepuluh.",
    # s12
    "Modul ini punya tiga pin: plus ke tiga koma tiga volt, minus ke ground, dan out ke pin empat.",
    # s13
    "Resistor kecil yang dibutuhkan jalur data sudah ada di modulnya, jadi cukup tiga kabel saja.",
    # s14
    "Di kode, satu baris membuat sensornya: pin mana, dan model apa. Di setup, dht.begin membangunkannya.",
    # s15
    "Lalu tiga baris yang penting: baca suhu (readTemperature), baca kelembapan (readHumidity), dan cetak keduanya.",
    # s16
    "Satu aturan: DHT11 berbicara pelan. Ia hanya bisa menjawab sekitar dua detik sekali, jadi timer millis menanyainya setiap dua detik, tidak lebih cepat.",
    # s17
    "Kadang ia tidak menjawab sama sekali. Saat itu nilainya bukan angka, dan isnan memeriksa tepat hal itu. Kita tampilkan tidak ada jawaban, alih-alih suhu yang salah.",
    # s18
    "Di layar: suhu dengan angka besar, kelembapan di bawahnya, dan wajah kecil yang tersenyum saat ruangan terasa nyaman.",
    # s19
    "Wajah itu mengikuti aturan sederhana: di atas dua puluh tujuh itu panas, di bawah delapan belas itu dingin, lalu lembap atau kering. Ubah angkanya sesuai seleramu.",
    # s20
    "Halaman ponselnya memakai ide episode dua belas: board membuka Wi-Fi sendiri. Di nomor rumahnya, satu sembilan dua titik satu enam delapan titik empat titik satu, kamu melihat nilai yang sama.",
    # s21
    "Satu baris tambahan di halaman membuatnya memuat ulang sendiri setiap lima detik, jadi kamu tidak pernah menekan segarkan.",
    # s22
    "Sekarang tiup sensornya, dan lihat kelembapan naik: empat puluh, enam puluh, sembilan puluh persen. Tunggu semenit, dan ia perlahan mengering kembali.",
    # s23
    "Masalah umum: layar bilang tidak ada jawaban. Sering kali kabel datanya tidak di pin empat, atau plus dan minus tertukar.",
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
    "اليوم نبني محطة طقس لغرفتك. الشاشة من الحلقة العاشرة، وصفحة الهاتف من الحلقة الثانية عشرة.",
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
    "التوصيل. تبقى الشاشة على الطرفين واحد وعشرين واثنين وعشرين، تمامًا كما في الحلقة العاشرة.",
    # s12
    "للوحدة ثلاثة أطراف: الموجب إلى ثلاثة فاصلة ثلاثة فولت، والسالب إلى الأرضي، وout إلى الطرف أربعة.",
    # s13
    "المقاومة الصغيرة التي يحتاجها خط البيانات موجودة بالفعل على الوحدة، لذا تكفي ثلاثة أسلاك فقط.",
    # s14
    "في الكود، سطر واحد ينشئ الحساس: أي طرف، وأي طراز. وفي setup، يوقظه dht.begin.",
    # s15
    "ثم الأسطر الثلاثة المهمة: اقرأ الحرارة readTemperature، واقرأ الرطوبة readHumidity، واطبعهما.",
    # s16
    "قاعدة واحدة: DHT11 بطيء الكلام. لا يستطيع الإجابة إلا مرة كل ثانيتين تقريبًا، لذا يسأله مؤقت millis كل ثانيتين، لا أسرع.",
    # s17
    "أحيانًا لا يجيب إطلاقًا. عندها تكون القيمة ليست رقمًا، وisnan تتحقق من ذلك تمامًا. نعرض لا توجد إجابة، بدلًا من حرارة خاطئة.",
    # s18
    "على الشاشة: الحرارة بأرقام كبيرة، والرطوبة تحتها، ووجه صغير يبتسم عندما يكون الجو لطيفًا في الغرفة.",
    # s19
    "يتبع الوجه قاعدة بسيطة: فوق سبعة وعشرين حار، وتحت ثمانية عشر بارد، ثم رطب أو جاف. غيّر الأرقام حسب ذوقك.",
    # s20
    "صفحة الهاتف هي فكرة الحلقة الثانية عشرة: تفتح اللوحة شبكة Wi-Fi خاصة بها. وعلى رقم بيتها، واحد تسعة اثنان نقطة واحد ستة ثمانية نقطة أربعة نقطة واحد، ترى القيم نفسها.",
    # s21
    "سطر إضافي واحد في الصفحة يجعلها تعيد تحميل نفسها كل خمس ثوانٍ، فلا تضغط تحديث أبدًا.",
    # s22
    "الآن انفخ عليه، وشاهد الرطوبة تصعد: أربعين، ستين، تسعين في المئة. امنحه دقيقة، وسيجف ببطء عائدًا للأسفل.",
    # s23
    "مشكلة شائعة: تقول الشاشة لا توجد إجابة. في معظم الأحيان لا يكون سلك البيانات على الطرف أربعة، أو أن الموجب والسالب معكوسان.",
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
    "Сегодня мы соберём метеостанцию для вашей комнаты. Экран из десятого эпизода, страница для телефона из двенадцатого.",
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
    "Подключение. Экран остаётся на пинах двадцать один и двадцать два, как в десятом эпизоде.",
    # s12
    "У модуля три вывода: плюс к трём целым трём десятым вольта, минус к земле, а out к четвёртому пину.",
    # s13
    "Маленький резистор, нужный линии данных, уже стоит на самом модуле, так что достаточно трёх проводов.",
    # s14
    "В коде одна строка создаёт датчик: какой пин и какая модель. В setup его будит dht.begin.",
    # s15
    "Затем три главные строки: readTemperature, readHumidity и вывод на экран.",
    # s16
    "Одно правило: DHT11 говорит медленно. Он может отвечать примерно раз в две секунды, поэтому таймер millis опрашивает его каждые две секунды, не чаще.",
    # s17
    "Иногда он вообще не отвечает. Тогда значение не является числом, и isnan проверяет именно это. Мы показываем нет ответа вместо неверной температуры.",
    # s18
    "На экране: температура крупными цифрами, влажность под ней и маленькая рожица, которая улыбается, когда в комнате комфортно.",
    # s19
    "Рожица следует простому правилу: выше двадцати семи жарко, ниже восемнадцати холодно, дальше сыро или сухо. Меняйте числа по своему вкусу.",
    # s20
    "Страница на телефоне это идея из двенадцатого эпизода: плата открывает собственный Wi-Fi. По её номеру дома, один девять два точка один шесть восемь точка четыре точка один, вы видите те же значения.",
    # s21
    "Одна дополнительная строка на странице заставляет её перезагружаться каждые пять секунд, так что вам не нужно нажимать обновление.",
    # s22
    "Теперь подышите на датчик и смотрите, как растёт влажность: сорок, шестьдесят, девяносто процентов. Подождите минуту, и она медленно вернётся назад.",
    # s23
    "Частая проблема: экран пишет нет ответа. Чаще всего провод данных не на четвёртом пине или перепутаны плюс и минус.",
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
    "Heute bauen wir eine Wetterstation für dein Zimmer. Das Display kommt aus Folge zehn, die Handyseite aus Folge zwölf.",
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
    "Verkabelung. Das Display bleibt an den Pins einundzwanzig und zweiundzwanzig, genau wie in Folge zehn.",
    # s12
    "Das Modul hat drei Pins: Plus an drei Komma drei Volt, Minus an Ground und out an Pin vier.",
    # s13
    "Der kleine Widerstand, den die Datenleitung braucht, sitzt schon auf dem Modul, also reichen drei Kabel.",
    # s14
    "Im Code legt eine Zeile den Sensor an: welcher Pin und welches Modell. Im setup weckt dht.begin ihn auf.",
    # s15
    "Dann die drei wichtigen Zeilen: readTemperature, readHumidity und beides ausgeben.",
    # s16
    "Eine Regel: Der DHT11 redet langsam. Er kann nur etwa alle zwei Sekunden antworten, darum fragt ihn ein millis-Timer alle zwei Sekunden, nicht öfter.",
    # s17
    "Manchmal antwortet er gar nicht. Dann ist der Wert keine Zahl, und isnan prüft genau das. Wir zeigen keine Antwort statt einer falschen Temperatur.",
    # s18
    "Auf dem Display: die Temperatur in großen Ziffern, darunter die Luftfeuchtigkeit und ein kleines Gesicht, das lächelt, wenn sich der Raum gut anfühlt.",
    # s19
    "Das Gesicht folgt einer einfachen Regel: über siebenundzwanzig ist heiß, unter achtzehn ist kalt, dann feucht oder trocken. Ändere die Zahlen nach deinem Geschmack.",
    # s20
    "Die Handyseite ist die Idee aus Folge zwölf: Das Board öffnet sein eigenes Wi-Fi. Unter seiner Hausnummer, eins neun zwei Punkt eins sechs acht Punkt vier Punkt eins, siehst du dieselben Werte.",
    # s21
    "Eine extra Zeile in der Seite lässt sie sich alle fünf Sekunden selbst neu laden, du tippst also nie auf Aktualisieren.",
    # s22
    "Hauche jetzt darauf und sieh zu, wie die Feuchtigkeit steigt: vierzig, sechzig, neunzig Prozent. Gib ihr eine Minute, und sie trocknet langsam wieder herunter.",
    # s23
    "Ein häufiges Problem: Auf dem Display steht keine Antwort. Meist steckt die Datenleitung nicht an Pin vier, oder Plus und Minus sind vertauscht.",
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
    "Aujourd'hui, on construit une station météo pour ta chambre. L'écran vient de l'épisode dix, la page téléphone de l'épisode douze.",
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
    "Câblage. L'écran reste sur les broches vingt et un et vingt-deux, comme dans l'épisode dix.",
    # s12
    "Le module a trois broches : plus sur trois virgule trois volts, moins à la masse, et out sur la broche quatre.",
    # s13
    "La petite résistance dont la ligne de données a besoin est déjà sur le module, donc trois fils suffisent.",
    # s14
    "Dans le code, une ligne crée le capteur : quelle broche et quel modèle. Dans setup, dht.begin le réveille.",
    # s15
    "Puis les trois lignes essentielles : readTemperature, readHumidity, et les afficher.",
    # s16
    "Une règle : le DHT11 parle lentement. Il ne peut répondre qu'environ toutes les deux secondes, donc un minuteur millis l'interroge toutes les deux secondes, pas plus vite.",
    # s17
    "Parfois il ne répond pas du tout. Alors la valeur n'est pas un nombre, et isnan vérifie exactement cela. On affiche pas de réponse au lieu d'une fausse température.",
    # s18
    "À l'écran : la température en grands chiffres, l'humidité dessous, et un petit visage qui sourit quand la pièce est agréable.",
    # s19
    "Le visage suit une règle simple : au-dessus de vingt-sept il fait chaud, sous dix-huit il fait froid, puis humide ou sec. Change les chiffres à ton goût.",
    # s20
    "La page téléphone reprend l'idée de l'épisode douze : la carte ouvre son propre Wi-Fi. À son numéro de maison, un neuf deux point un six huit point quatre point un, tu vois les mêmes valeurs.",
    # s21
    "Une ligne en plus dans la page la fait se recharger toute seule toutes les cinq secondes, donc tu n'appuies jamais sur actualiser.",
    # s22
    "Maintenant souffle dessus et regarde l'humidité grimper : quarante, soixante, quatre-vingt-dix pour cent. Laisse-lui une minute, et elle redescend doucement.",
    # s23
    "Un problème courant : l'écran indique pas de réponse. La plupart du temps, le fil de données n'est pas sur la broche quatre, ou le plus et le moins sont inversés.",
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
    "Hôm nay chúng ta làm một trạm thời tiết cho phòng của bạn. Màn hình từ tập mười, trang điện thoại từ tập mười hai.",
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
    "Đấu dây. Màn hình vẫn ở chân hai mươi mốt và hai mươi hai, giống như ở tập mười.",
    # s12
    "Mô-đun có ba chân: cộng vào ba phẩy ba vôn, trừ vào đất, và out vào chân bốn.",
    # s13
    "Điện trở nhỏ mà đường dữ liệu cần đã có sẵn trên mô-đun, nên chỉ cần ba dây là đủ.",
    # s14
    "Trong mã, một dòng tạo cảm biến: chân nào và mẫu nào. Trong setup, dht.begin đánh thức nó.",
    # s15
    "Rồi ba dòng quan trọng nhất: readTemperature, readHumidity, và in chúng ra.",
    # s16
    "Một quy tắc: DHT11 nói chậm. Nó chỉ có thể trả lời khoảng hai giây một lần, nên bộ đếm millis hỏi nó mỗi hai giây, không nhanh hơn.",
    # s17
    "Đôi khi nó không trả lời chút nào. Khi đó giá trị không phải là số, và isnan kiểm tra đúng điều đó. Ta hiện không có câu trả lời thay vì nhiệt độ sai.",
    # s18
    "Trên màn hình: nhiệt độ bằng số lớn, độ ẩm ở dưới, và một khuôn mặt nhỏ mỉm cười khi phòng dễ chịu.",
    # s19
    "Khuôn mặt tuân theo quy tắc đơn giản: trên hai mươi bảy là nóng, dưới mười tám là lạnh, rồi ẩm hoặc khô. Hãy đổi các con số theo ý bạn.",
    # s20
    "Trang điện thoại là ý tưởng từ tập mười hai: bo mạch tự mở Wi-Fi riêng. Ở số nhà của nó, một chín hai chấm một sáu tám chấm bốn chấm một, bạn thấy cùng các giá trị đó.",
    # s21
    "Một dòng thêm trong trang giúp nó tự tải lại mỗi năm giây, nên bạn không bao giờ phải bấm làm mới.",
    # s22
    "Bây giờ hãy thổi vào nó, và xem độ ẩm leo lên: bốn mươi, sáu mươi, chín mươi phần trăm. Chờ một phút, nó sẽ từ từ khô trở lại.",
    # s23
    "Một lỗi thường gặp: màn hình báo không có câu trả lời. Phần lớn là do dây dữ liệu không ở chân bốn, hoặc cộng và trừ bị đảo ngược.",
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
    "今日は部屋用の気象ステーションを作ります。画面は第十回、スマホのページは第十二回のものです。",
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
    "配線です。画面は第十回と同じく二十一番と二十二番ピンのままにします。",
    # s12
    "モジュールには三本のピンがあります。プラスを三・三ボルト、マイナスをGND、outを四番ピンにつなぎます。",
    # s13
    "データ線に必要な小さな抵抗はモジュールにすでに付いているので、三本の線だけで足ります。",
    # s14
    "コードでは、一行でピンと機種を指定してセンサーを作ります。setupの中でdht.beginがセンサーを起こします。",
    # s15
    "そして肝心な三行、readTemperatureとreadHumidityで読み取り、表示します。",
    # s16
    "ルールがひとつ。DHT11は話し方がゆっくりです。およそ二秒に一度しか答えられないので、millisタイマーで二秒ごとに尋ね、それ以上速くしません。",
    # s17
    "ときにはまったく答えないこともあります。そのとき値は数値ではなくなり、isnanがまさにそれを調べます。間違った温度の代わりに「応答なし」と表示します。",
    # s18
    "画面には大きな数字の温度、その下に湿度、そして部屋が快適なときに微笑む小さな顔を出します。",
    # s19
    "顔は単純なルールに従います。二十七度より上なら暑い、十八度より下なら寒い、その次は湿気か乾燥です。数字は好みに合わせて変えてください。",
    # s20
    "スマホのページは第十二回のアイデアです。ボードが自分のWi-Fiを開き、家の番地であるいち・きゅう・に・ドット・いち・ろく・はち・ドット・よん・ドット・いちで同じ値を見られます。",
    # s21
    "ページに一行足すだけで五秒ごとに自動で再読み込みされるので、更新をタップする必要はありません。",
    # s22
    "さあ息を吹きかけて、湿度が四十、六十、九十パーセントと上がるのを見てください。一分ほど待つとゆっくり乾いて戻ります。",
    # s23
    "よくある問題です。画面に応答なしと出たら、たいていデータ線が四番ピンにないか、プラスとマイナスが逆です。",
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
