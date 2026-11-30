"""DRAFT (English script not approved by the creator yet) — source of uno/video/ep01/subs/<lang>.json.
Subtitle-only languages: ar, de, fr, id, ja, ru, vi.
Translated from the English subtitle text ("sub" if present in script.json, else "text").
en/tr subtitles come from script.json; hi/pt/es subtitles are the dub texts in uno/video/ep01/dub/*.json.
Usage: python uno/video/ep01/make_subs.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
IDS = [s["id"] for s in SCRIPT["segments"]]

L = {}
L["ar"] = [
    # s01
    "هذه اللوحة الصغيرة تنبض مثل القلب. وبعد عشر دقائق، ستنبض لوحتك أيضًا.",
    # s02
    "بل ستتحدث مع حاسوبك. لا خبرة مطلوبة: فقط اللوحة، وكابل، وحاسوب.",
    # s03
    "لنقم بإعدادها خطوة بخطوة.",
    # s04
    "إليك كل ما تحتاجه. أولًا، لوحة Arduino Uno. قد تكون أصلية، أو نسخة مقلّدة من طقم مبتدئين. كلاهما يعمل.",
    # s05
    "ثانيًا، كابل USB. تستخدم لوحة Uno مقبس USB-B المربع، وهو نفسه المستخدم في كثير من الطابعات.",
    # s06
    "تفصيل واحد مهم: يجب أن ينقل الكابل البيانات. بعض الكابلات للشحن فقط. تحصل اللوحة على الطاقة، لكن حاسوبك لا يستطيع التحدث معها.",
    # s07
    "داخل كابل البيانات أربعة أسلاك: اثنان للطاقة، واثنان للبيانات. كابل الشحن فقط يفتقد سلكي البيانات.",
    # s08
    "ثالثًا، حاسوب: Windows 10 أو أحدث، أو Mac بنظام macOS Catalina أو أحدث، أو Linux. كلها 64 بت.",
    # s09
    "الآن البرنامج. تخيّله كورشة عمل تكتب فيها التعليمات للوحة. يُسمى Arduino IDE، وهو مجاني.",
    # s10
    "ادخل إلى arduino.cc/software، وحمّل أحدث إصدار من Arduino IDE 2 لنظامك.",
    # s11
    "على Windows، شغّل الملف واتّبع خطوات المثبّت. قد يستغرق بضع دقائق.",
    # s12
    "على Mac، اسحب التطبيق إلى مجلد Applications. وعلى Linux، اجعل ملف AppImage قابلًا للتنفيذ وشغّله. لدى Linux خطوة إضافية للمنفذ؛ ستجدها في الوصف.",
    # s13
    "افتحه. على اليسار علامة صح وسهم. بجانبهما مربع لاختيار اللوحة. والصفحة الكبيرة في الوسط هي مكان كتابة الكود.",
    # s14
    "الآن وصّل اللوحة. يضيء ضوء أخضر مكتوب عليه ON. هذا ضوء الطاقة: اللوحة تتلقى الكهرباء.",
    # s15
    "مع Uno الأصلية، يتعرّف IDE عليها تلقائيًا. سترى Arduino Uno ومنفذًا، مثل COM3، بخط عريض.",
    # s16
    "اللوحات المقلّدة تختلف قليلًا. للتحدث عبر USB، تحتوي كل لوحة Uno على شريحة مترجم صغيرة. الأصلية تستخدم شريحة برمجها فريق Arduino. أما معظم المقلّدة فتستخدم شريحة أرخص اسمها CH340.",
    # s17
    "لهذا تظهر اللوحة المقلّدة غالبًا كـ Unknown. لا شيء معطّل. انقر على Select other board and port، اكتب Uno، اختر Arduino Uno، حدد المنفذ، واضغط OK.",
    # s18
    "غير متأكد أي منفذ هو منفذك؟ افصل اللوحة وراقب أي منفذ يختفي. أعد توصيلها. هذا هو.",
    # s19
    "وإذا لم تُظهر اللوحة المقلّدة أي منفذ جديد، فبرنامج التشغيل مفقود. حمّله من شركة الشريحة WCH. الرابط في الوصف. ثبّته، وأعد توصيل اللوحة، وتحقق من قائمة المنافذ.",
    # s20
    "سؤال سريع: الضوء الأخضر يعمل، لكن لا يظهر أي منفذ. ما الأمران اللذان ستجربهما؟ أوقف الفيديو وفكّر.",
    # s21
    "كابل بيانات بدلًا من كابل الشحن فقط. وعلى اللوحة المقلّدة، برنامج تشغيل CH340.",
    # s22
    "حان وقت برنامجك الأول. في IDE، افتح File > Examples > Basics > Blink. يسمّي Arduino البرنامج sketch.",
    # s23
    "لكل sketch جزءان. تخيّل روتين صباح تفعله مرة واحدة، ثم يومًا يتكرر. الدالة setup تعمل مرة واحدة عند تشغيل اللوحة. والدالة loop تتكرر باستمرار، إلى الأبد.",
    # s24
    "داخل setup، تجعل pinMode المنفذ 13 مخرجًا، كي ترسل اللوحة طاقة عبره. المنفذ 13 متصل بمصباح LED صغير على اللوحة مكتوب عليه L.",
    # s25
    "الجزء loop فيه أربع خطوات. أولًا، digitalWrite مع HIGH تشعل مصباح LED الصغير. ثم delay(1000) تنتظر ثانية واحدة. LOW تطفئه، وتمر ثانية أخرى. أثناء delay، لا تفعل اللوحة أي شيء آخر.",
    # s26
    "قبل الرفع: ماذا تتوقع أن يفعل مصباح LED؟ أوقف الفيديو وخمّن.",
    # s27
    "انقر على علامة الصح أولًا. هذا Verify: يفحص الكود ويترجمه للوحة. ثم انقر على السهم: Upload.",
    # s28
    "إليك ما يحدث في الداخل. ينتقل كودك عبر الكابل، ويمر بشريحة المترجم إلى الشريحة الرئيسية ATmega328P. يومض ضوءا TX وRX أثناء تدفق البيانات.",
    # s29
    "وها هو ذا. يضيء ثانية وينطفئ ثانية. رسالة صغيرة في الزاوية تقول إن الرفع اكتمل. لقد برمجت شريحة للتو.",
    # s30
    "الآن لنجعله خاصًا بك بتغيير الأرقام فقط. تشغيل 100 مللي ثانية، إطفاء 150، تشغيل 100 مرة أخرى، ثم راحة 650.",
    # s31
    "اجمعها: ثانية واحدة بالضبط. كيف سيبدو؟ أوقف الفيديو وتخيّل.",
    # s32
    "نبضة قلب. نفس اللوحة، ونفس سطور الكود. الأرقام فقط تغيّرت.",
    # s33
    "أوقف الفيديو وقلها بكلماتك: في الـ sketch الأول، لماذا يبقى LED مضاءً لثانية كاملة؟",
    # s34
    "لأنه بعد HIGH تأتي delay(1000)، وخلال تلك الثانية لا يعمل أي شيء آخر.",
    # s35
    "شيء أخير: تستطيع اللوحة الرد عليك. Serial.begin 9600 تفتح محادثة مع حاسوبك بسرعة محددة.",
    # s36
    "Serial.println ترسل سطرًا من النص. في loop، نعدّ الثواني ونرسل الرقم في كل مرة.",
    # s37
    "ارفعه، ثم انقر على زر Serial Monitor في أعلى اليمين. في الأسفل، اضبط السرعة على 9600، نفس الرقم الموجود في الكود.",
    # s38
    "فتقول اللوحة: Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    # s39
    "أخيرًا، المشكلات الأربع التي يواجهها الجميع تقريبًا، وكيفية حلها.",
    # s40
    "أولًا: لا يوجد منفذ. استخدم كابل بيانات، جرّب منفذ USB آخر، وصّل اللوحة مباشرة بدلًا من الموزّع، وعلى المقلّدة ثبّت برنامج التشغيل.",
    # s41
    "ثانيًا: خطأ يقول not in sync. تحقق من اللوحة والمنفذ في قائمة Tools. أغلق البرامج الأخرى التي تستخدم المنفذ، واضغط زر reset، وافصل أي شيء عن المنفذين 0 و1. هذان المنفذان ينقلان الرفع.",
    # s42
    "ثالثًا: access is denied أو المنفذ مشغول. نافذة أخرى، وغالبًا Serial Monitor، تحتجز المنفذ. أغلقها أو أعد تشغيل الحاسوب.",
    # s43
    "رابعًا، على Linux: permission denied. أضف مستخدمك إلى مجموعة dialout، ثم سجّل الخروج وأعد الدخول.",
    # s44
    "الآن يمكنك تثبيت Arduino IDE، وتوصيل لوحة Uno أصلية أو مقلّدة، ورفع sketch، وقراءة ما تخبرك به اللوحة.",
    # s45
    "في المرة القادمة، تقيس هذه اللوحة المسافة بالصوت، وتصدر صفيرًا أسرع كلما اقتربت. حساس ركن سيارات.",
    # s46
    "الكود وجميع الروابط في الوصف. أي خطوة استغرقت منك أطول وقت؟ أخبرني في التعليقات.",
]

L["de"] = [
    # s01
    "Dieses kleine Board schlägt wie ein Herz. Und in zehn Minuten deines auch.",
    # s02
    "Es wird sogar mit deinem Computer sprechen. Keine Vorkenntnisse nötig: nur das Board, ein Kabel und ein Computer.",
    # s03
    "Richten wir es Schritt für Schritt ein.",
    # s04
    "Das ist alles, was du brauchst. Erstens, ein Arduino Uno. Du hast vielleicht das Original oder einen Klon aus einem Starter-Kit. Beide funktionieren.",
    # s05
    "Zweitens, ein USB-Kabel. Der Uno nutzt den quadratischen USB-B-Stecker, denselben wie viele Drucker.",
    # s06
    "Ein Detail zählt: Das Kabel muss Daten übertragen. Manche Kabel laden nur. Das Board bekommt zwar Strom, aber dein Computer kann nicht mit ihm sprechen.",
    # s07
    "In einem Datenkabel sind vier Adern: zwei für Strom, zwei für Daten. Ein reines Ladekabel lässt die beiden Datenadern weg.",
    # s08
    "Drittens, ein Computer: Windows 10 oder neuer, ein Mac mit macOS Catalina oder neuer oder Linux. Alles 64-Bit.",
    # s09
    "Jetzt die Software. Stell sie dir als Werkstatt vor, in der du Anweisungen fürs Board schreibst. Sie heißt Arduino IDE und ist kostenlos.",
    # s10
    "Geh auf arduino.cc/software und lade die neueste Arduino IDE 2 für dein System herunter.",
    # s11
    "Unter Windows startest du die Datei und folgst dem Installer. Das kann ein paar Minuten dauern.",
    # s12
    "Auf dem Mac ziehst du die App in den Programme-Ordner. Unter Linux machst du das AppImage ausführbar und startest es. Linux hat einen Extraschritt für den Port; der steht in der Beschreibung.",
    # s13
    "Öffne sie. Links ein Häkchen und ein Pfeil. Daneben ein Feld zur Board-Auswahl. Die große Fläche in der Mitte ist für deinen Code.",
    # s14
    "Schließ jetzt das Board an. Eine grüne LED leuchtet auf, beschriftet mit ON. Das ist die Power-LED: Das Board bekommt Strom.",
    # s15
    "Einen originalen Uno erkennt die IDE von selbst. Du siehst Arduino Uno und einen Port wie COM3 fett gedruckt.",
    # s16
    "Klone sind etwas anders. Für USB hat jeder Uno einen kleinen Übersetzer-Chip. Das Original nutzt einen vom Arduino-Team programmierten. Die meisten Klone nutzen einen günstigeren Chip namens CH340.",
    # s17
    "Deshalb erscheint ein Klon oft als Unknown. Nichts ist kaputt. Klick auf Select other board and port, tippe Uno, wähle Arduino Uno, wähle den Port und drück OK.",
    # s18
    "Nicht sicher, welcher Port deiner ist? Zieh das Board ab und schau, welcher verschwindet. Steck es wieder an. Das ist er.",
    # s19
    "Und zeigt ein Klon gar keinen neuen Port, fehlt der Treiber. Lade ihn vom Chiphersteller WCH herunter. Link in der Beschreibung. Installieren, Board wieder anstecken und Portliste prüfen.",
    # s20
    "Kurze Frage: Die grüne LED leuchtet, aber kein Port erscheint. Welche zwei Dinge würdest du probieren? Pausiere und überlege.",
    # s21
    "Ein Datenkabel statt eines reinen Ladekabels. Und beim Klon den CH340-Treiber.",
    # s22
    "Zeit für dein erstes Programm. Öffne in der IDE File > Examples > Basics > Blink. Arduino nennt ein Programm Sketch.",
    # s23
    "Jeder Sketch hat zwei Teile. Wie eine Morgenroutine einmal am Anfang und ein Tag, der sich wiederholt. setup läuft einmal beim Start. loop läuft immer wieder, endlos.",
    # s24
    "In setup macht pinMode Pin 13 zum Ausgang, damit das Board Strom senden kann. Pin 13 hängt an einer kleinen LED auf dem Board, markiert mit L.",
    # s25
    "Der Teil loop hat vier Schritte. Erst schaltet digitalWrite mit HIGH die kleine LED ein. Dann wartet delay tausend eine Sekunde. LOW schaltet sie aus, und noch eine Sekunde vergeht. Während delay tut das Board nichts anderes.",
    # s26
    "Vor dem Hochladen: Was glaubst du, macht die LED? Pausiere und rate.",
    # s27
    "Klick zuerst auf das Häkchen. Das ist Verify: Es prüft deinen Code und übersetzt ihn fürs Board. Dann klick auf den Pfeil: Upload.",
    # s28
    "Das passiert innen. Dein Code wandert durchs Kabel, durch den Übersetzer-Chip, in den Hauptchip, den ATmega328P. TX und RX blinken, während Daten fließen.",
    # s29
    "Und da ist es. Eine Sekunde an, eine Sekunde aus. Eine kleine Meldung in der Ecke sagt, der Upload ist fertig. Du hast gerade einen Chip programmiert.",
    # s30
    "Mach es jetzt zu deinem, nur durch Ändern von Zahlen. 100 Millisekunden an, 150 aus, wieder 100 an, dann 650 Pause.",
    # s31
    "Rechne zusammen: genau eine Sekunde. Wie wird es aussehen? Pausiere und stell es dir vor.",
    # s32
    "Ein Herzschlag. Gleiches Board, gleiche Codezeilen. Nur die Zahlen haben sich geändert.",
    # s33
    "Pausiere und sag es in eigenen Worten: Warum bleibt die LED im ersten Sketch eine ganze Sekunde an?",
    # s34
    "Weil nach HIGH ein delay von tausend kommt und in dieser Sekunde nichts anderes läuft.",
    # s35
    "Noch etwas: Das Board kann antworten. Serial.begin 9600 startet ein Gespräch mit deinem Computer in fester Geschwindigkeit.",
    # s36
    "Serial.println sendet eine Zeile Text. In loop zählen wir die Sekunden und senden jedes Mal die Zahl.",
    # s37
    "Lade es hoch und klick oben rechts auf Serial Monitor. Unten stellst du die Geschwindigkeit auf 9600, dieselbe Zahl wie im Code.",
    # s38
    "Und das Board sagt: Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    # s39
    "Zum Schluss die vier Probleme, auf die fast jeder stößt, und wie man sie löst.",
    # s40
    "Eins: kein Port. Datenkabel nutzen, anderen USB-Port testen, direkt statt über einen Hub anschließen und beim Klon den Treiber installieren.",
    # s41
    "Zwei: ein Fehler namens not in sync. Board und Port im Tools-Menü prüfen. Andere Programme schließen, die den Port nutzen, Reset drücken und alles von Pin 0 und 1 abziehen. Diese beiden Pins tragen den Upload.",
    # s42
    "Drei: Zugriff verweigert oder Port belegt. Ein anderes Fenster, oft ein Serial Monitor, hält den Port. Schließ es oder starte den Computer neu.",
    # s43
    "Vier, unter Linux: permission denied. Füge deinen Benutzer zur Gruppe dialout hinzu, dann ab- und wieder anmelden.",
    # s44
    "Jetzt kannst du die Arduino IDE installieren, einen originalen oder Klon-Uno anschließen, einen Sketch hochladen und lesen, was das Board dir sagt.",
    # s45
    "Nächstes Mal misst dieses Board Entfernungen mit Schall und piept schneller, je näher du kommst. Ein Parksensor.",
    # s46
    "Der Code und alle Links stehen in der Beschreibung. Welcher Schritt hat bei dir am längsten gedauert? Schreib es in die Kommentare.",
]

L["fr"] = [
    # s01
    "Cette petite carte bat comme un cœur. Et dans dix minutes, la tienne aussi.",
    # s02
    "Elle va même répondre à ton ordinateur. Aucune expérience requise : juste la carte, un câble et un ordinateur.",
    # s03
    "Installons-la, étape par étape.",
    # s04
    "Voici tout ce qu'il te faut. D'abord, un Arduino Uno. Tu as peut-être l'original ou un clone d'un kit de démarrage. Les deux fonctionnent.",
    # s05
    "Ensuite, un câble USB. L'Uno utilise la prise carrée USB-B, la même que sur beaucoup d'imprimantes.",
    # s06
    "Un détail compte : le câble doit transporter les données. Certains chargent seulement. La carte reçoit du courant, mais ton ordinateur ne peut pas lui parler.",
    # s07
    "Dans un câble de données, il y a quatre fils : deux pour l'alimentation, deux pour les données. Un câble de charge omet ces deux fils de données.",
    # s08
    "Troisièmement, un ordinateur : Windows 10 ou plus récent, un Mac sous macOS Catalina ou plus récent, ou Linux. Tous en 64 bits.",
    # s09
    "Passons au logiciel. Vois-le comme l'atelier où tu écris des instructions pour la carte. Il s'appelle Arduino IDE, et il est gratuit.",
    # s10
    "Va sur arduino.cc/software et télécharge la dernière version d'Arduino IDE 2 pour ton système.",
    # s11
    "Sous Windows, lance le fichier et suis l'installateur. Cela peut prendre quelques minutes.",
    # s12
    "Sur Mac, glisse l'application dans le dossier Applications. Sous Linux, rends le fichier AppImage exécutable et lance-le. Linux a une étape en plus pour le port ; elle est en description.",
    # s13
    "Ouvre-le. À gauche, une coche et une flèche. À côté, une case pour choisir ta carte. La grande page au centre accueille ton code.",
    # s14
    "Branche maintenant la carte. Une LED verte s'allume, marquée ON. C'est le voyant d'alimentation : la carte reçoit du courant.",
    # s15
    "Avec un Uno original, l'IDE le reconnaît tout seul. Tu verras Arduino Uno et un port, comme COM3, en gras.",
    # s16
    "Les clones sont un peu différents. Pour parler en USB, chaque Uno a une petite puce traductrice. L'original utilise celle programmée par l'équipe Arduino. La plupart des clones utilisent une puce moins chère, la CH340.",
    # s17
    "C'est pourquoi un clone apparaît souvent comme Unknown. Rien n'est cassé. Clique sur Select other board and port, tape Uno, choisis Arduino Uno, prends le port et appuie sur OK.",
    # s18
    "Tu ne sais pas quel port est le tien ? Débranche la carte et regarde lequel disparaît. Rebranche-la. C'est celui-là.",
    # s19
    "Et si un clone n'affiche aucun nouveau port, son pilote manque. Télécharge-le chez le fabricant, WCH. Le lien est en description. Installe-le, rebranche la carte et vérifie la liste.",
    # s20
    "Petite question : le voyant vert est allumé, mais aucun port n'apparaît. Quelles deux choses essaierais-tu ? Mets en pause et réfléchis.",
    # s21
    "Un câble de données au lieu d'un câble de charge. Et sur un clone, le pilote CH340.",
    # s22
    "Place à ton premier programme. Dans l'IDE, ouvre File > Examples > Basics > Blink. Arduino appelle un programme un sketch.",
    # s23
    "Chaque sketch a deux parties. Pense à une routine matinale faite une fois, puis à une journée qui se répète. setup s'exécute une fois au démarrage. loop tourne encore et encore, sans fin.",
    # s24
    "Dans setup, pinMode met la broche 13 en sortie pour que la carte envoie du courant. La broche 13 est reliée à une petite LED sur la carte, marquée L.",
    # s25
    "La partie loop a quatre étapes. D'abord, digitalWrite avec HIGH allume la petite LED. Puis delay mille attend une seconde. LOW l'éteint, et une autre seconde passe. Pendant delay, la carte ne fait rien d'autre.",
    # s26
    "Avant de téléverser : que va faire la LED à ton avis ? Pause et devine.",
    # s27
    "Clique d'abord sur la coche. C'est Verify : il vérifie ton code et le traduit pour la carte. Puis clique sur la flèche : Upload.",
    # s28
    "Voici ce qui se passe dedans. Ton code descend le câble, traverse la puce traductrice et entre dans la puce principale, l'ATmega328P. Les LED TX et RX clignotent pendant l'envoi.",
    # s29
    "Et voilà. Allumée une seconde, éteinte une seconde. Un petit message dans le coin indique que le téléversement est fini. Tu viens de programmer une puce.",
    # s30
    "Maintenant personnalise-le en ne changeant que les nombres. Allumée 100 millisecondes, éteinte 150, rallumée 100, puis pause de 650.",
    # s31
    "Additionne-les : exactement une seconde. À quoi cela va-t-il ressembler ? Pause et imagine.",
    # s32
    "Un battement de cœur. Même carte, mêmes lignes de code. Seuls les nombres ont changé.",
    # s33
    "Mets en pause et dis-le avec tes mots : dans le premier sketch, pourquoi la LED reste-t-elle allumée une seconde entière ?",
    # s34
    "Parce qu'après HIGH vient delay mille, et pendant cette seconde rien d'autre ne s'exécute.",
    # s35
    "Encore une chose : la carte peut te répondre. Serial.begin 9600 ouvre une conversation avec ton ordinateur à une vitesse donnée.",
    # s36
    "Serial.println envoie une ligne de texte. Dans loop, on compte les secondes et on envoie le nombre à chaque tour.",
    # s37
    "Téléverse-le, puis clique sur le bouton Serial Monitor en haut à droite. En bas, règle la vitesse sur 9600, le même nombre que dans le code.",
    # s38
    "Et la carte dit : Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    # s39
    "Enfin, les quatre problèmes que presque tout le monde rencontre, et comment les régler.",
    # s40
    "Un : pas de port. Utilise un câble de données, essaie un autre port USB, branche directement sans hub, et sur un clone, installe le pilote.",
    # s41
    "Deux : une erreur qui dit not in sync. Vérifie la carte et le port dans le menu Tools. Ferme les autres logiciels utilisant le port, appuie sur reset et débranche tout des broches 0 et 1. Ces deux broches gèrent l'envoi.",
    # s42
    "Trois : accès refusé ou port occupé. Une autre fenêtre, souvent un Serial Monitor, garde le port. Ferme-la ou redémarre l'ordinateur.",
    # s43
    "Quatre, sous Linux : permission denied. Ajoute ton utilisateur au groupe dialout, puis déconnecte-toi et reconnecte-toi.",
    # s44
    "Maintenant tu sais installer Arduino IDE, connecter un Uno original ou clone, envoyer un sketch et lire ce que la carte te dit.",
    # s45
    "La prochaine fois, cette carte mesure la distance par le son et bipe plus vite quand tu approches. Un radar de recul.",
    # s46
    "Le code et tous les liens sont en description. Quelle étape t'a pris le plus de temps ? Dis-le en commentaire.",
]

L["id"] = [
    # s01
    "Board kecil ini berdetak seperti jantung. Sepuluh menit lagi, punyamu juga.",
    # s02
    "Ia bahkan akan berbicara balik ke komputermu. Tidak perlu pengalaman: cukup board, kabel, dan komputer.",
    # s03
    "Ayo siapkan, langkah demi langkah.",
    # s04
    "Ini semua yang kamu butuhkan. Pertama, sebuah Arduino Uno. Kamu mungkin punya yang asli, atau klon dari starter kit. Keduanya bisa.",
    # s05
    "Kedua, kabel USB. Uno memakai colokan USB-B persegi, sama seperti yang dipakai banyak printer.",
    # s06
    "Satu hal penting: kabel harus bisa membawa data. Beberapa kabel hanya mengisi daya. Board tetap dapat listrik, tapi komputermu tidak bisa berbicara dengannya.",
    # s07
    "Di dalam kabel data ada empat kawat: dua untuk daya, dua untuk data. Kabel isi daya saja tidak punya dua kawat data itu.",
    # s08
    "Ketiga, komputer: Windows 10 atau lebih baru, Mac dengan macOS Catalina atau lebih baru, atau Linux. Semuanya 64-bit.",
    # s09
    "Sekarang perangkat lunaknya. Anggap ini bengkel tempatmu menulis instruksi untuk board. Namanya Arduino IDE, dan gratis.",
    # s10
    "Buka arduino.cc/software, lalu unduh Arduino IDE 2 terbaru untuk sistemmu.",
    # s11
    "Di Windows, jalankan filenya dan ikuti installer. Ini bisa memakan beberapa menit.",
    # s12
    "Di Mac, seret aplikasi ke folder Applications. Di Linux, buat file AppImage executable lalu jalankan. Linux punya satu langkah tambahan untuk port; ada di deskripsi.",
    # s13
    "Buka aplikasinya. Di kiri ada tanda centang dan panah. Di sebelahnya kotak untuk memilih board. Halaman besar di tengah adalah tempat kodemu.",
    # s14
    "Sekarang colokkan board. Lampu hijau bertuliskan ON menyala. Itu lampu daya: board sudah mendapat listrik.",
    # s15
    "Dengan Uno asli, IDE mengenalinya sendiri. Kamu akan melihat Arduino Uno dan sebuah port, seperti COM3, tercetak tebal.",
    # s16
    "Klon agak berbeda. Untuk berbicara lewat USB, setiap Uno punya chip penerjemah kecil. Yang asli memakai chip buatan tim Arduino. Kebanyakan klon memakai chip lebih murah bernama CH340.",
    # s17
    "Karena itu klon sering muncul sebagai Unknown. Tidak ada yang rusak. Klik Select other board and port, ketik Uno, pilih Arduino Uno, pilih port-nya, lalu tekan OK.",
    # s18
    "Tidak yakin port mana milikmu? Cabut board dan lihat mana yang menghilang. Colokkan lagi. Itulah port-nya.",
    # s19
    "Dan jika klon tidak memunculkan port baru sama sekali, drivernya belum ada. Unduh dari pembuat chip, WCH. Tautannya ada di deskripsi. Pasang, colokkan lagi board, lalu cek daftar port.",
    # s20
    "Pertanyaan singkat: lampu hijau menyala, tapi port tidak muncul. Dua hal apa yang akan kamu coba? Jeda video dan pikirkan.",
    # s21
    "Kabel data sebagai pengganti kabel daya saja. Dan pada klon, driver CH340.",
    # s22
    "Waktunya program pertamamu. Di IDE, buka File > Examples > Basics > Blink. Arduino menyebut program sebagai sketch.",
    # s23
    "Setiap sketch punya dua bagian. Bayangkan rutinitas pagi yang dilakukan sekali, lalu hari yang berulang terus. setup berjalan sekali saat board menyala. loop berjalan berulang kali, selamanya.",
    # s24
    "Di dalam setup, pinMode menjadikan pin 13 sebagai output, agar board bisa mengirim listrik lewat situ. Pin 13 terhubung ke LED kecil di board bertanda L.",
    # s25
    "Bagian loop punya empat langkah. Pertama, digitalWrite dengan HIGH menyalakan LED kecil. Lalu delay seribu menunggu satu detik. LOW mematikannya, dan satu detik lagi berlalu. Selama delay, board tidak melakukan hal lain.",
    # s26
    "Sebelum kita unggah: menurutmu apa yang akan dilakukan LED? Jeda dan tebak.",
    # s27
    "Klik tanda centang dulu. Itu Verify: ia memeriksa kodemu dan menerjemahkannya untuk board. Lalu klik panah: Upload.",
    # s28
    "Ini yang terjadi di dalam. Kodemu mengalir lewat kabel, melewati chip penerjemah, masuk ke chip utama, ATmega328P. Lampu TX dan RX berkedip saat data mengalir.",
    # s29
    "Dan itu dia. Menyala satu detik, mati satu detik. Pesan kecil di sudut memberi tahu unggahan selesai. Kamu baru saja memprogram sebuah chip.",
    # s30
    "Sekarang buat jadi milikmu, cukup ubah angkanya. Nyala 100 milidetik, mati 150, nyala lagi 100, lalu jeda 650.",
    # s31
    "Jumlahkan: tepat satu detik. Seperti apa jadinya? Jeda dan bayangkan.",
    # s32
    "Detak jantung. Board sama, baris kode sama. Hanya angkanya yang berubah.",
    # s33
    "Jeda dan jelaskan dengan katamu sendiri: di sketch pertama, kenapa LED menyala selama satu detik penuh?",
    # s34
    "Karena setelah HIGH ada delay seribu, dan selama detik itu tidak ada hal lain yang berjalan.",
    # s35
    "Satu lagi: board bisa membalas. Serial.begin 9600 membuka percakapan dengan komputermu pada kecepatan tertentu.",
    # s36
    "Serial.println mengirim satu baris teks. Di loop, kita menghitung detik dan mengirim angkanya setiap kali.",
    # s37
    "Unggah, lalu klik tombol Serial Monitor di kanan atas. Di bawah, atur kecepatannya ke 9600, angka yang sama seperti di kode.",
    # s38
    "Dan board berkata: Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    # s39
    "Terakhir, empat masalah yang hampir selalu ditemui semua orang, dan cara mengatasinya.",
    # s40
    "Satu: tidak ada port. Pakai kabel data, coba port USB lain, colok langsung tanpa hub, dan pada klon, pasang drivernya.",
    # s41
    "Dua: error bertuliskan not in sync. Cek board dan port di menu Tools. Tutup program lain yang memakai port, tekan tombol reset, dan cabut apa pun di pin 0 dan 1. Kedua pin itu membawa proses unggah.",
    # s42
    "Tiga: akses ditolak, atau port sedang sibuk. Jendela lain, seringnya Serial Monitor, sedang menahan port. Tutup jendela itu, atau restart komputer.",
    # s43
    "Empat, di Linux: permission denied. Masukkan user-mu ke grup dialout, lalu keluar dan masuk lagi.",
    # s44
    "Sekarang kamu bisa memasang Arduino IDE, menyambungkan Uno asli atau klon, mengunggah sketch, dan membaca pesan dari board.",
    # s45
    "Lain kali, board ini mengukur jarak dengan suara, dan berbunyi lebih cepat saat kamu mendekat. Sensor parkir.",
    # s46
    "Kode dan semua tautan ada di deskripsi. Langkah mana yang paling lama untukmu? Tulis di komentar.",
]

L["ja"] = [
    # s01
    "この小さなボードが心臓のように鼓動しています。十分後には、あなたのボードも同じように動きます。",
    # s02
    "パソコンと会話することまでできます。経験は不要。必要なのはボードとケーブル、パソコンだけです。",
    # s03
    "一歩ずつセットアップしましょう。",
    # s04
    "必要なものはこれだけです。まずArduino Uno。純正でも、スターターキットの互換機でも、どちらでも動きます。",
    # s05
    "二つ目はUSBケーブル。Unoは多くのプリンターと同じ、四角いUSB-Bプラグを使います。",
    # s06
    "大事な点が一つ。データ通信できるケーブルが必要です。充電専用のケーブルでは電源は入っても、パソコンと話せません。",
    # s07
    "データケーブルの中には四本の線があります。電源が二本、データが二本。充電専用にはデータ線がありません。",
    # s08
    "三つ目はパソコン。Windows 10以降、macOS Catalina以降のMac、またはLinux。すべて64ビットです。",
    # s09
    "次はソフトウェア。ボードへの命令を書く作業場だと思ってください。Arduino IDEといい、無料です。",
    # s10
    "arduino.cc/software にアクセスし、お使いのOS向けの最新Arduino IDE 2をダウンロードします。",
    # s11
    "Windowsではファイルを実行し、インストーラーに従います。数分かかることがあります。",
    # s12
    "MacではアプリをApplicationsフォルダへドラッグします。LinuxではAppImageに実行権限を付けて起動します。Linuxはポート用の追加手順が概要欄にあります。",
    # s13
    "開きましょう。左にチェックマークと矢印。その横にボードを選ぶ箱。真ん中の大きな画面にコードを書きます。",
    # s14
    "ではボードをつなぎます。ONと書かれた緑のランプが点灯します。これが電源ランプで、電気が来ている印です。",
    # s15
    "純正のUnoならIDEが自動で認識します。Arduino UnoとCOM3のようなポート名が太字で表示されます。",
    # s16
    "互換機は少し違います。USBで話すため、どのUnoにも小さな翻訳チップが載っています。純正はArduinoチーム製、多くの互換機はCH340という安価なチップを使います。",
    # s17
    "そのため互換機はよくUnknownと表示されます。故障ではありません。Select other board and portをクリックし、Unoと入力してArduino Unoとポートを選び、OKを押します。",
    # s18
    "どのポートか分からない？ ボードを抜いて消えるものを確認し、もう一度つなぎます。それがあなたのポートです。",
    # s19
    "互換機で新しいポートが全く出ないなら、ドライバーがありません。チップメーカーのWCHからダウンロードします。リンクは概要欄に。インストールしてつなぎ直し、ポート一覧を確認します。",
    # s20
    "ここで質問です。緑のランプは点くのにポートが出ません。試す二つのことは？ 動画を止めて考えてみてください。",
    # s21
    "充電専用ではなくデータケーブルを使うこと。そして互換機ならCH340ドライバーです。",
    # s22
    "いよいよ最初のプログラムです。IDEで File > Examples > Basics > Blink を開きます。Arduinoではプログラムをスケッチと呼びます。",
    # s23
    "スケッチはすべて二つの部分でできています。一度きりの朝の支度と、毎日繰り返す一日のようなものです。setupは起動時に一度だけ実行され、loopは何度もずっと繰り返されます。",
    # s24
    "setupの中で、pinModeが13番ピンを出力にし、電気を出せるようにします。13番ピンはボード上のLと書かれた小さなLEDにつながっています。",
    # s25
    "loopには四つの手順があります。まずdigitalWriteのHIGHで小さなLEDを点灯。次にdelay千で一秒待ちます。LOWで消し、もう一秒待ちます。delayの間、ボードは他のことをしません。",
    # s26
    "書き込む前に予想しましょう。LEDはどう動くでしょうか？ 止めて考えてみてください。",
    # s27
    "まずチェックマークをクリック。これがVerifyで、コードを確認しボード用に翻訳します。次に矢印、Uploadをクリックします。",
    # s28
    "内部で起きていることです。コードはケーブルを通り、翻訳チップを経てメインチップのATmega328Pへ届きます。データが流れる間、TXとRXのランプが点滅します。",
    # s29
    "できました。一秒点灯、一秒消灯。隅の小さな表示で書き込み完了が分かります。今、チップをプログラムしました。",
    # s30
    "今度は数字だけ変えて自分のものにしましょう。100ミリ秒点灯、150消灯、また100点灯、そして650休み。",
    # s31
    "足すとちょうど一秒。どう見えるでしょうか？ 止めてイメージしてください。",
    # s32
    "心臓の鼓動です。同じボード、同じコードの行。数字を変えただけです。",
    # s33
    "動画を止めて自分の言葉で説明してみましょう。最初のスケッチでLEDが一秒間ずっと点いているのはなぜ？",
    # s34
    "HIGHの後にdelay千が来て、その一秒間は他の処理が一切動かないからです。",
    # s35
    "もう一つ。ボードは返事もできます。Serial.begin 9600で、決まった速度でパソコンとの会話を始めます。",
    # s36
    "Serial.printlnはテキストを一行送ります。loopの中で秒数を数え、毎回その数字を送ります。",
    # s37
    "書き込んだら、右上のSerial Monitorボタンをクリック。下の速度をコードと同じ9600に設定します。",
    # s38
    "するとボードが言います。Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    # s39
    "最後に、ほぼ誰もがぶつかる四つのトラブルと直し方です。",
    # s40
    "一つ目：ポートが出ない。データケーブルを使い、別のUSBポートを試し、ハブを通さず直接つなぎ、互換機ならドライバーを入れます。",
    # s41
    "二つ目：not in syncというエラー。Toolsメニューでボードとポートを確認。ポートを使う他のソフトを閉じ、resetボタンを押し、0番と1番ピンの配線を外します。書き込みはこの二本を使います。",
    # s42
    "三つ目：アクセス拒否、またはポート使用中。別のウィンドウ、多くはSerial Monitorがポートを掴んでいます。閉じるかパソコンを再起動します。",
    # s43
    "四つ目、Linuxでのpermission denied。ユーザーをdialoutグループに追加し、ログアウトして入り直します。",
    # s44
    "これでArduino IDEを入れ、純正や互換のUnoをつなぎ、スケッチを書き込んでボードのメッセージを読めるようになりました。",
    # s45
    "次回はこのボードが音で距離を測り、近づくほど速く鳴ります。バックセンサーを作ります。",
    # s46
    "コードとリンクはすべて概要欄にあります。どの手順に一番時間がかかりましたか？ コメントで教えてください。",
]

L["ru"] = [
    # s01
    "Эта маленькая плата бьётся как сердце. И через десять минут ваша будет так же.",
    # s02
    "Она даже заговорит с вашим компьютером. Опыт не нужен: только плата, кабель и компьютер.",
    # s03
    "Давайте настроим её шаг за шагом.",
    # s04
    "Вот всё, что понадобится. Сначала Arduino Uno. Это может быть оригинал или клон из стартового набора. Подойдут оба.",
    # s05
    "Второе — USB-кабель. У Uno квадратный разъём USB-B, такой же стоит во многих принтерах.",
    # s06
    "Важная деталь: кабель должен передавать данные. Некоторые только заряжают. Питание на плату пойдёт, но компьютер не сможет с ней говорить.",
    # s07
    "В кабеле для данных четыре провода: два для питания, два для данных. В кабеле только для зарядки проводов данных нет.",
    # s08
    "Третье — компьютер: Windows 10 или новее, Mac с macOS Catalina или новее, или Linux. Всё 64-битное.",
    # s09
    "Теперь программа. Представьте её как мастерскую, где вы пишете инструкции для платы. Она называется Arduino IDE и она бесплатна.",
    # s10
    "Перейдите на arduino.cc/software и скачайте свежую Arduino IDE 2 для вашей системы.",
    # s11
    "В Windows запустите файл и следуйте установщику. Это может занять несколько минут.",
    # s12
    "На Mac перетащите приложение в папку Программы. В Linux сделайте файл AppImage исполняемым и запустите его. Для Linux есть один лишний шаг с портом — он в описании.",
    # s13
    "Откройте её. Слева галочка и стрелка. Рядом с ними поле выбора платы. Большой лист в центре — место для вашего кода.",
    # s14
    "Теперь подключите плату. Загорится зелёный светодиод с надписью ON. Это индикатор питания: на плату поступает ток.",
    # s15
    "Оригинальную Uno среда IDE узнаёт сама. Вы увидите Arduino Uno и порт, например COM3, жирным шрифтом.",
    # s16
    "С клонами чуть иначе. Для общения по USB на каждой Uno есть маленький чип-переводчик. В оригинале стоит чип от команды Arduino. В большинстве клонов используют более дешёвый чип CH340.",
    # s17
    "Поэтому клон часто отображается как Unknown. Ничего не сломано. Нажмите Select other board and port, введите Uno, выберите Arduino Uno, порт и нажмите OK.",
    # s18
    "Не уверены, какой порт ваш? Отключите плату и посмотрите, какой пропадёт. Подключите снова. Это он.",
    # s19
    "А если клон вообще не добавляет порт, не хватает драйвера. Скачайте его у производителя чипа WCH. Ссылка в описании. Установите, подключите плату снова и проверьте список портов.",
    # s20
    "Быстрый вопрос: зелёный свет горит, но порт не появляется. Какие две вещи вы проверите? Поставьте на паузу и подумайте.",
    # s21
    "Кабель для данных вместо зарядного. И на клоне — драйвер CH340.",
    # s22
    "Время вашей первой программы. В IDE откройте File > Examples > Basics > Blink. Программу в Arduino называют скетчем.",
    # s23
    "В каждом скетче две части. Как утренний ритуал, который делают один раз, и день, который повторяется. setup выполняется один раз при старте платы. loop крутится снова и снова, бесконечно.",
    # s24
    "Внутри setup команда pinMode делает пин 13 выходом, чтобы плата могла подавать туда ток. К 13-му пину на плате подключён маленький светодиод с буквой L.",
    # s25
    "В части loop четыре шага. Сначала digitalWrite с HIGH зажигает маленький светодиод. Потом delay тысяча ждёт секунду. LOW выключает его, и проходит ещё секунда. Во время delay плата больше ничего не делает.",
    # s26
    "Перед загрузкой: как думаете, что сделает светодиод? Пауза и догадка.",
    # s27
    "Сначала нажмите галочку. Это Verify: проверяет код и переводит его для платы. Затем нажмите стрелку: Upload.",
    # s28
    "Вот что происходит внутри. Код идёт по кабелю, через чип-переводчик в главный чип ATmega328P. Пока идут данные, мигают светодиоды TX и RX.",
    # s29
    "И готово. Секунду горит, секунду не горит. Маленькое сообщение в углу говорит, что загрузка завершена. Вы только что запрограммировали чип.",
    # s30
    "Теперь сделаем по-своему, изменив лишь числа. Горит 100 миллисекунд, не горит 150, снова горит 100, затем пауза 650.",
    # s31
    "Сложите их: ровно одна секунда. Как это будет выглядеть? Пауза — представьте.",
    # s32
    "Биение сердца. Та же плата, те же строки кода. Изменились только числа.",
    # s33
    "Поставьте на паузу и скажите своими словами: в первом скетче почему светодиод горит целую секунду?",
    # s34
    "Потому что после HIGH идёт delay тысяча, и в эту секунду больше ничего не выполняется.",
    # s35
    "Ещё кое-что: плата умеет отвечать. Serial.begin 9600 открывает разговор с компьютером на заданной скорости.",
    # s36
    "Serial.println отправляет строку текста. В loop мы считаем секунды и каждый раз отправляем число.",
    # s37
    "Загрузите код и нажмите кнопку Serial Monitor в правом верхнем углу. Внизу выберите скорость 9600 — то же число, что и в коде.",
    # s38
    "И плата говорит: Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    # s39
    "Наконец, четыре проблемы, с которыми сталкивается почти каждый, и как их решить.",
    # s40
    "Первая: нет порта. Возьмите кабель с данными, попробуйте другой порт USB, включите напрямую без хаба, а на клоне поставьте драйвер.",
    # s41
    "Вторая: ошибка not in sync. Проверьте плату и порт в меню Tools. Закройте другие программы, использующие порт, нажмите кнопку reset и отключите всё от пинов 0 и 1. По этим двум пинам идёт загрузка.",
    # s42
    "Третья: доступ запрещён или порт занят. Другое окно, часто Serial Monitor, держит порт. Закройте его или перезагрузите компьютер.",
    # s43
    "Четвёртая, в Linux: permission denied. Добавьте пользователя в группу dialout, затем выйдите из системы и войдите снова.",
    # s44
    "Теперь вы умеете ставить Arduino IDE, подключать оригинальную или клон Uno, загружать скетч и читать ответы платы.",
    # s45
    "В следующий раз эта плата измерит расстояние звуком и запищит быстрее, когда вы подойдёте ближе. Парктроник.",
    # s46
    "Код и все ссылки в описании. Какой шаг занял у вас больше всего времени? Напишите в комментариях.",
]

L["vi"] = [
    # s01
    "Bo mạch nhỏ này đang đập như một trái tim. Mười phút nữa, bo mạch của bạn cũng vậy.",
    # s02
    "Nó thậm chí sẽ nói chuyện lại với máy tính của bạn. Không cần kinh nghiệm: chỉ cần bo mạch, một sợi cáp và một máy tính.",
    # s03
    "Hãy cùng cài đặt, từng bước một.",
    # s04
    "Đây là mọi thứ bạn cần. Đầu tiên, một chiếc Arduino Uno. Bạn có thể dùng bản gốc, hoặc bản sao từ bộ kit khởi đầu. Cả hai đều chạy được.",
    # s05
    "Thứ hai, một cáp USB. Uno dùng đầu cắm USB-B hình vuông, giống loại nhiều máy in hay dùng.",
    # s06
    "Một chi tiết quan trọng: cáp phải truyền được dữ liệu. Một số cáp chỉ sạc. Bo mạch vẫn có điện, nhưng máy tính không thể nói chuyện với nó.",
    # s07
    "Bên trong cáp dữ liệu có bốn dây: hai dây nguồn, hai dây dữ liệu. Cáp chỉ sạc bỏ trống hai dây dữ liệu đó.",
    # s08
    "Thứ ba, một máy tính: Windows 10 trở lên, máy Mac chạy macOS Catalina trở lên, hoặc Linux. Tất cả đều 64-bit.",
    # s09
    "Giờ đến phần mềm. Hãy coi nó như xưởng làm việc nơi bạn viết lệnh cho bo mạch. Nó tên là Arduino IDE, và hoàn toàn miễn phí.",
    # s10
    "Vào arduino.cc/software, và tải bản Arduino IDE 2 mới nhất cho hệ thống của bạn.",
    # s11
    "Trên Windows, chạy tệp và làm theo trình cài đặt. Việc này có thể mất vài phút.",
    # s12
    "Trên Mac, kéo ứng dụng vào thư mục Applications. Trên Linux, cấp quyền thực thi cho tệp AppImage rồi chạy. Linux có thêm một bước cho cổng; hướng dẫn nằm trong phần mô tả.",
    # s13
    "Mở nó lên. Bên trái có dấu tick và mũi tên. Bên cạnh là ô chọn bo mạch. Trang lớn ở giữa là nơi viết mã.",
    # s14
    "Giờ cắm bo mạch vào. Một đèn xanh lá bật sáng, có chữ ON. Đó là đèn nguồn: bo mạch đang có điện.",
    # s15
    "Với Uno bản gốc, IDE tự nhận diện được. Bạn sẽ thấy Arduino Uno và một cổng, như COM3, được in đậm.",
    # s16
    "Bản sao hơi khác một chút. Để nói chuyện qua USB, mọi Uno đều có một chip phiên dịch nhỏ. Bản gốc dùng chip do đội ngũ Arduino lập trình. Hầu hết bản sao dùng chip rẻ hơn tên là CH340.",
    # s17
    "Vì thế bản sao thường hiện là Unknown. Không có gì hỏng cả. Nhấn Select other board and port, gõ Uno, chọn Arduino Uno, chọn cổng rồi nhấn OK.",
    # s18
    "Không chắc cổng nào là của bạn? Rút bo mạch ra và xem cổng nào biến mất. Cắm lại. Chính là nó.",
    # s19
    "Và nếu bản sao không hiện thêm cổng nào, tức là thiếu driver. Tải từ hãng sản xuất chip, WCH. Liên kết nằm trong phần mô tả. Cài đặt, cắm lại bo mạch và kiểm tra danh sách cổng.",
    # s20
    "Câu hỏi nhanh: đèn xanh đã sáng, nhưng không thấy cổng nào. Bạn sẽ thử hai điều gì? Tạm dừng video và suy nghĩ.",
    # s21
    "Dùng cáp dữ liệu thay cho cáp chỉ sạc. Và trên bản sao, cài driver CH340.",
    # s22
    "Đến lúc viết chương trình đầu tiên. Trong IDE, mở File > Examples > Basics > Blink. Arduino gọi chương trình là sketch.",
    # s23
    "Mỗi sketch có hai phần. Hãy nghĩ đến thói quen buổi sáng chỉ làm một lần, rồi một ngày lặp lại mãi. setup chạy một lần khi bo mạch khởi động. loop chạy đi chạy lại, mãi mãi.",
    # s24
    "Trong setup, pinMode đặt chân 13 thành ngõ ra, để bo mạch có thể xuất điện ra đó. Chân 13 nối với một đèn LED nhỏ trên bo mạch, ký hiệu chữ L.",
    # s25
    "Phần loop có bốn bước. Đầu tiên, digitalWrite với HIGH làm sáng đèn LED nhỏ. Rồi delay một nghìn chờ một giây. LOW tắt nó đi, và một giây nữa trôi qua. Trong lúc delay, bo mạch không làm việc gì khác.",
    # s26
    "Trước khi nạp: bạn đoán đèn LED sẽ làm gì? Tạm dừng và đoán thử.",
    # s27
    "Nhấn dấu tick trước. Đó là Verify: nó kiểm tra mã và dịch cho bo mạch hiểu. Rồi nhấn mũi tên: Upload.",
    # s28
    "Đây là chuyện xảy ra bên trong. Mã của bạn đi qua cáp, qua chip phiên dịch, vào chip chính là ATmega328P. Đèn TX và RX nhấp nháy khi dữ liệu đang truyền.",
    # s29
    "Và kia rồi. Sáng một giây, tắt một giây. Một thông báo nhỏ ở góc báo đã nạp xong. Bạn vừa lập trình xong một con chip.",
    # s30
    "Giờ hãy biến nó thành của riêng bạn, chỉ bằng cách đổi các con số. Sáng 100 mili giây, tắt 150, sáng lại 100, rồi nghỉ 650.",
    # s31
    "Cộng lại: vừa tròn một giây. Nó sẽ trông như thế nào? Tạm dừng và hình dung.",
    # s32
    "Một nhịp tim. Vẫn bo mạch đó, vẫn những dòng mã đó. Chỉ các con số thay đổi.",
    # s33
    "Tạm dừng và nói bằng lời của bạn: ở sketch đầu tiên, vì sao đèn LED sáng suốt một giây?",
    # s34
    "Vì sau HIGH là delay một nghìn, và trong một giây đó không có lệnh nào khác chạy.",
    # s35
    "Thêm một điều nữa: bo mạch có thể trả lời lại. Serial.begin 9600 mở một cuộc trò chuyện với máy tính của bạn ở tốc độ định sẵn.",
    # s36
    "Serial.println gửi đi một dòng chữ. Trong loop, ta đếm số giây và gửi con số đó mỗi lần.",
    # s37
    "Nạp mã lên, rồi nhấn nút Serial Monitor ở góc trên bên phải. Ở phía dưới, đặt tốc độ về 9600, đúng bằng con số trong mã.",
    # s38
    "Và bo mạch nói: Hello! I am your Arduino. Seconds awake: 1, 2, 3.",
    # s39
    "Cuối cùng, bốn lỗi gần như ai cũng gặp, và cách khắc phục.",
    # s40
    "Một: không có cổng. Dùng cáp dữ liệu, thử cổng USB khác, cắm thẳng thay vì qua hub, và trên bản sao thì cài driver.",
    # s41
    "Hai: lỗi báo not in sync. Kiểm tra bo mạch và cổng trong menu Tools. Đóng các chương trình khác đang dùng cổng, nhấn nút reset và rút mọi thứ khỏi chân 0 và 1. Hai chân đó dùng để nạp mã.",
    # s42
    "Ba: bị từ chối truy cập, hoặc cổng đang bận. Một cửa sổ khác, thường là Serial Monitor, đang giữ cổng. Hãy đóng nó hoặc khởi động lại máy tính.",
    # s43
    "Bốn, trên Linux: permission denied. Thêm người dùng của bạn vào nhóm dialout, rồi đăng xuất và đăng nhập lại.",
    # s44
    "Giờ bạn đã biết cài Arduino IDE, kết nối Uno gốc hoặc bản sao, nạp sketch và đọc những gì bo mạch gửi về.",
    # s45
    "Lần tới, bo mạch này sẽ đo khoảng cách bằng âm thanh, và kêu bíp nhanh hơn khi bạn lại gần. Một cảm biến lùi xe.",
    # s46
    "Mã nguồn và mọi liên kết đều ở phần mô tả. Bước nào khiến bạn mất nhiều thời gian nhất? Hãy kể ở phần bình luận.",
]

if __name__ == "__main__":
    out = ROOT / "subs"
    out.mkdir(exist_ok=True)
    for lang, lines in L.items():
        assert len(lines) == len(IDS), (lang, len(lines), len(IDS))
        seg = dict(zip(IDS, lines))
        payload = {"draft": True, "lang": lang, "segments": seg}
        (out / f"{lang}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("subs written:", ", ".join(L), f"({len(IDS)} segments each)")
