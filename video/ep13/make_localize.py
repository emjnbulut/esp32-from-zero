"""DRAFT (English script not approved by the creator yet).
Episode 13 metadata: regenerate after the final schedule.
When no schedule exists, chapter times are provisional EN-based estimates (times to be filled after the edit).
PREVURL is a placeholder (EP12_URL) until episode 12 is uploaded: replace it, then re-run.
Usage: python video/ep13/make_localize.py
"""
import json,sys
from pathlib import Path
here=Path(__file__).parent
root=here.parent.parent
sys.path.insert(0,str(root/'tools'))
import bumpers
chapters=json.loads((here/'chapters.json').read_text(encoding='utf-8'))
script=json.loads((here/'script.json').read_text(encoding='utf-8'))
schedule=here/'build/schedule.json'
provisional=not schedule.exists()
if provisional:
    audio=here/'build/audio/timings.json'
    timings=json.loads(audio.read_text(encoding='utf-8')) if audio.exists() else {}
    t=script.get('lead_in',0.8);segs={}
    for s in script['segments']:
        d=timings.get(s['id'],{}).get('duration',len(s['text'].split())/2.5)
        segs[s['id']]={'start':t,'end':t+d}
        t+=d+0.45+s.get('pad',0)
    ids=[s['id'] for s in script['segments']]
    tc=segs[ids[ids.index(script['sting_after'])+1]]['start']-0.1
else:
    segs=json.loads(schedule.read_text(encoding='utf-8'))['segments']
    tc=bumpers.cut(here)
starts=[0]+[int(bumpers.shift(segs[c]['start'],tc)) for c in chapters[1:]]
assert all(b-a>=10 for a,b in zip(starts,starts[1:])), 'YouTube chapters must be >= 10 seconds'
times=['%d:%02d'%divmod(v,60) for v in starts]
# Titles are result-first (guidelines section 12); every title ends with the series tag.
TAG=' | ESP32 From Zero #13'
TITLES={
 "en":"I Built a Weather Station You Can Check from Your Phone (ESP32 + DHT11)",
 "tr":"Telefonundan Bakabileceğin Hava İstasyonu Yaptım (ESP32 + DHT11)",
 "hi":"फ़ोन से दिखने वाला वेदर स्टेशन बनाया (ESP32 + DHT11)",
 "pt":"Estação do Tempo para Ver no Celular (ESP32 + DHT11)",
 "es":"Estación del Clima para Ver en tu Celular (ESP32 + DHT11)",
 "de":"Wetterstation fürs Handy gebaut (ESP32 + DHT11)",
 "fr":"Station météo consultable sur téléphone (ESP32 + DHT11)",
 "ar":"صنعت محطة طقس تتابعها من هاتفك (ESP32 + DHT11)",
 "id":"Stasiun Cuaca yang Bisa Dicek dari Ponsel (ESP32 + DHT11)",
 "ja":"スマホで見られる気象ステーションを作った (ESP32 + DHT11)",
 "ru":"Сделал метеостанцию с проверкой с телефона (ESP32 + DHT11)",
 "vi":"Làm trạm thời tiết xem trên điện thoại (ESP32 + DHT11)",
}
START={
 "en":"New here? Start with Episode 1:",
 "tr":"Yeni misin? Bölüm 1'den başla:",
 "hi":"नए हैं? एपिसोड 1 से शुरू करें:",
 "pt":"Novo por aqui? Comece pelo Episódio 1:",
 "es":"¿Eres nuevo? Empieza por el Episodio 1:",
 "de":"Neu hier? Starte mit Folge 1:",
 "fr":"Nouveau ici ? Commence par l'épisode 1 :",
 "ar":"جديد هنا؟ ابدأ من الحلقة 1:",
 "id":"Baru di sini? Mulai dari Episode 1:",
 "ja":"初めての方は第1回から：",
 "ru":"Вы здесь впервые? Начните с эпизода 1:",
 "vi":"Bạn mới đến? Hãy bắt đầu từ tập 1:",
}
PREV={
 "en":"Previous episode:","tr":"Önceki bölüm:","hi":"पिछला एपिसोड:","pt":"Episódio anterior:","es":"Episodio anterior:","de":"Vorherige Folge:","fr":"Épisode précédent :","ar":"الحلقة السابقة:","id":"Episode sebelumnya:","ja":"前回：","ru":"Предыдущий эпизод:","vi":"Tập trước:",
}
PREVURL='https://youtu.be/U6xyZDmtq6o'
PL={
 "en":"Full course playlist:","tr":"Tüm kurs oynatma listesi:","hi":"पूरे कोर्स की प्लेलिस्ट:","pt":"Playlist do curso completo:","es":"Lista de reproducción del curso completo:","de":"Playlist zum ganzen Kurs:","fr":"Playlist du cours complet :","ar":"قائمة تشغيل الدورة كاملة:","id":"Playlist kursus lengkap:","ja":"コース全体の再生リスト：","ru":"Плейлист всего курса:","vi":"Danh sách phát toàn khóa:",
}
PLID='PLEhjjsUBtWDk'
T={
 "en": [
  "Build a weather station for your room that you can check from your phone with no app and no router. A DHT11 sensor measures temperature and humidity, the phone page from episode 12 (at 192.168.4.1) shows the values and reloads itself every five seconds, and the color LED from episode 6 shows the comfort at a glance: green nice, red hot, blue cold, purple damp, yellow dry. The wiring is shown step by step from straight above, with a wiring card. You'll install your first library (like a phrase book someone else wrote) in the Arduino IDE Library Manager, wire the three-pin module on GPIO 4, poll it every two seconds with millis(), and catch failed readings with isnan(). Plus: common problems (\"no answer\" and ESP32 self-heating), and your turn: track the highest and lowest temperature since power-on.",
  ["The result","Inside the DHT11","Your first library","Wiring","Three lines of code","Colors and phone","Common problems and your turn"]
 ],
 "tr": [
  "Uygulama ve modem olmadan telefonundan bakabileceğin bir oda hava istasyonu yap. Bir DHT11 sensörü sıcaklık ve nemi ölçüyor, değerler 12. bölümdeki telefon sayfasında (192.168.4.1) görünüyor ve sayfa beş saniyede bir kendini yeniliyor; 6. bölümdeki renkli LED de konforu bir bakışta gösteriyor: yeşil rahat, kırmızı sıcak, mavi soğuk, mor nemli, sarı kuru. Bağlantılar adım adım, tam yukarıdan ve bir bağlantı kartıyla gösteriliyor. Arduino IDE Kütüphane Yöneticisi'nden ilk kütüphaneni (başkasının yazdığı bir konuşma kılavuzu gibi) kuracak, üç pinli modülü GPIO 4'e bağlayacak, millis() ile iki saniyede bir okuyacak ve hatalı okumaları isnan() ile yakalayacaksın. Ayrıca: yaygın sorunlar (\"cevap yok\" ve ESP32 ısınması) ve sıra sende: açılıştan beri en yüksek ve en düşük sıcaklığı tut.",
  ["Sonuç","DHT11'in içi","İlk kütüphanen","Bağlantı","Üç satır kod","Renkler ve telefon","Yaygın sorunlar ve sıra sende"]
 ],
 "hi": [
  "बिना ऐप और बिना राउटर के अपने फ़ोन से दिखने वाला कमरे का वेदर स्टेशन बनाएँ। एक DHT11 सेंसर तापमान और नमी मापता है, मान एपिसोड 12 वाले फ़ोन पेज (192.168.4.1) पर दिखते हैं, जो हर पाँच सेकंड में खुद रीलोड होता है, और एपिसोड 6 वाली रंगीन LED कमरे का हाल एक नज़र में बताती है: हरा अच्छा, लाल गरम, नीला ठंडा, बैंगनी नम, पीला सूखा। वायरिंग ऊपर से कदम-दर-कदम और एक वायरिंग कार्ड के साथ दिखाई गई है। आप Arduino IDE Library Manager में अपनी पहली लाइब्रेरी (किसी और की लिखी बोलचाल की किताब जैसी) डालेंगे, तीन पिन वाले मॉड्यूल को GPIO 4 पर जोड़ेंगे, millis() से हर दो सेकंड में पढ़ेंगे, और isnan() से ख़ाली जवाब पकड़ेंगे। साथ में: आम समस्याएँ (\"no answer\" और बोर्ड की गर्मी), और आपकी बारी: शुरू से अब तक का अधिकतम और न्यूनतम तापमान दिखाएँ।",
  ["नतीजा","DHT11 के अंदर","आपकी पहली लाइब्रेरी","वायरिंग","कोड की तीन लाइनें","रंग और फ़ोन","आम समस्याएँ और आपकी बारी"]
 ],
 "pt": [
  "Monte uma estação do tempo para o seu quarto que você pode ver pelo celular sem app e sem roteador. Um sensor DHT11 mede temperatura e umidade, os valores aparecem na página do celular do episódio 12 (em 192.168.4.1), que se recarrega a cada cinco segundos, e o LED colorido do episódio 6 mostra o conforto num relance: verde bom, vermelho quente, azul frio, roxo úmido, amarelo seco. A ligação é mostrada passo a passo, vista de cima, com um cartão de ligações. Você vai instalar sua primeira biblioteca (como um livro de frases que outra pessoa escreveu) no Gerenciador de Bibliotecas da Arduino IDE, ligar o módulo de três pinos no GPIO 4, ler a cada dois segundos com millis() e detectar falhas com isnan(). Também: problemas comuns (\"sem resposta\" e aquecimento do ESP32) e sua vez: guardar a maior e a menor temperatura.",
  ["O resultado","Por dentro do DHT11","Sua primeira biblioteca","Ligação","Três linhas de código","Cores e celular","Problemas comuns e sua vez"]
 ],
 "es": [
  "Arma una estación del clima para tu cuarto que puedes revisar desde tu celular sin app y sin router. Un sensor DHT11 mide temperatura y humedad, los valores aparecen en la página del celular del episodio 12 (en 192.168.4.1), que se recarga sola cada cinco segundos, y el LED de color del episodio 6 muestra el confort de un vistazo: verde bien, rojo calor, azul frío, morado húmedo, amarillo seco. El cableado se muestra paso a paso, visto desde arriba, con una tarjeta de conexiones. Instalarás tu primera librería (como un libro de frases que alguien más escribió) en el Gestor de Librerías de Arduino IDE, conectarás el módulo de tres pines al GPIO 4, leerás cada dos segundos con millis() y detectarás fallos con isnan(). Además: problemas comunes (\"sin respuesta\" y el calor de la placa) y tu turno: guardar la temperatura máxima y mínima.",
  ["El resultado","Por dentro del DHT11","Tu primera librería","Conexión","Tres líneas de código","Colores y celular","Problemas comunes y tu turno"]
 ],
 "de": [
  "Bau eine Wetterstation für dein Zimmer, die du ohne App und ohne Router am Handy ablesen kannst. Ein DHT11 misst Temperatur und Luftfeuchtigkeit, die Werte stehen auf der Handyseite aus Folge 12 (unter 192.168.4.1), die sich alle fünf Sekunden selbst neu lädt, und die Farb-LED aus Folge 6 zeigt den Komfort auf einen Blick: Grün angenehm, Rot heiß, Blau kalt, Lila feucht, Gelb trocken. Die Verkabelung wird Schritt für Schritt von direkt oben gezeigt, mit einer Verdrahtungskarte. Du installierst deine erste Bibliothek (wie ein Sprachführer, den jemand anderes geschrieben hat) im Library Manager der Arduino IDE, schließt das Dreipin-Modul an GPIO 4 an, fragst alle zwei Sekunden mit millis() ab und fängst fehlende Antworten mit isnan() ab. Dazu: häufige Probleme (\"keine Antwort\" und Eigenerwärmung) und du bist dran: Höchst- und Tiefsttemperatur merken.",
  ["Das Ergebnis","Im Inneren des DHT11","Deine erste Bibliothek","Verkabelung","Drei Zeilen Code","Farben und Handy","Häufige Probleme und du bist dran"]
 ],
 "fr": [
  "Construis une station météo pour ta chambre, consultable sur ton téléphone sans appli et sans box. Un capteur DHT11 mesure température et humidité, les valeurs s'affichent sur la page téléphone de l'épisode 12 (sur 192.168.4.1), qui se recharge toute seule toutes les cinq secondes, et la LED de couleur de l'épisode 6 montre le confort d'un coup d'œil : vert agréable, rouge chaud, bleu froid, violet humide, jaune sec. Le câblage est montré pas à pas, vu de dessus, avec une fiche de câblage. Tu installeras ta première bibliothèque (comme un guide de conversation écrit par quelqu'un d'autre) dans le Library Manager d'Arduino IDE, brancheras le module à trois broches sur GPIO 4, liras toutes les deux secondes avec millis() et repéreras les ratés avec isnan(). En plus : problèmes courants (\"pas de réponse\" et chauffe de la carte) et à toi : retenir le max et le min.",
  ["Le résultat","Dans le DHT11","Ta première bibliothèque","Câblage","Trois lignes de code","Couleurs et téléphone","Problèmes courants et à toi"]
 ],
 "ar": [
  "اصنع محطة طقس لغرفتك تتابعها من هاتفك بلا تطبيق وبلا راوتر. يقيس حساس DHT11 الحرارة والرطوبة، وتظهر القيم على صفحة الهاتف من الحلقة 12 (على 192.168.4.1) التي تُحدّث نفسها كل خمس ثوانٍ، ويُظهر الـ LED الملوّن من الحلقة 6 الراحة بنظرة واحدة: أخضر مريح، أحمر حار، أزرق بارد، بنفسجي رطب، أصفر جاف. ويُعرض التوصيل خطوة بخطوة من الأعلى مع بطاقة توصيل. ستثبّت أول مكتبة لك (مثل كتاب عبارات كتبه شخص آخر) من Library Manager في Arduino IDE، وتوصّل الوحدة ذات الأطراف الثلاثة على GPIO 4، وتقرأ كل ثانيتين بـ millis()، وتكتشف القراءات الفاشلة بـ isnan(). وأيضًا: المشاكل الشائعة (\"لا توجد إجابة\" وسخونة اللوحة)، ودورك: حفظ أعلى وأدنى درجة حرارة.",
  ["النتيجة","داخل DHT11","مكتبتك الأولى","التوصيل","ثلاثة أسطر برمجية","الألوان والهاتف","المشاكل الشائعة ودورك"]
 ],
 "id": [
  "Buat stasiun cuaca untuk kamarmu yang bisa dicek dari ponsel tanpa aplikasi dan tanpa router. Sensor DHT11 mengukur suhu dan kelembapan, nilainya tampil di halaman ponsel dari episode 12 (di 192.168.4.1) yang memuat ulang sendiri setiap lima detik, dan LED warna dari episode 6 menunjukkan kenyamanan sekilas: hijau nyaman, merah panas, biru dingin, ungu lembap, kuning kering. Pengkabelan ditunjukkan langkah demi langkah dari tepat di atas, dengan kartu pengkabelan. Kamu akan memasang library pertamamu (seperti buku frasa yang ditulis orang lain) di Library Manager Arduino IDE, menyambung modul tiga pin ke GPIO 4, membaca tiap dua detik dengan millis(), dan menangkap bacaan gagal dengan isnan(). Plus: masalah umum (\"tidak ada jawaban\" dan panas board), serta giliranmu: catat suhu tertinggi dan terendah.",
  ["Hasilnya","Di dalam DHT11","Library pertamamu","Pengkabelan","Tiga baris kode","Warna dan ponsel","Masalah umum dan giliranmu"]
 ],
 "ja": [
  "アプリもルーターもなしでスマホから見られる部屋用の気象ステーションを作ります。DHT11センサーが温度と湿度を測り、値は第12回のスマホページ（192.168.4.1）に表示され、5秒ごとに自動更新されます。第6回のカラーLEDは快適さをひと目で示します：緑は快適、赤は暑い、青は寒い、紫は湿気、黄色は乾燥。配線は真上から順を追って示し、配線カードも付けます。Arduino IDEのLibrary Managerで初めてのライブラリ（誰かが書いた会話集のようなもの）を入れ、3ピンのモジュールをGPIO 4につなぎ、millis()で2秒ごとに読み取り、isnan()で応答なしを判定します。さらに、よくある問題（「応答なし」とボードの熱）と、あなたの番：最高・最低温度を記録しよう。",
  ["完成イメージ","DHT11の仕組み","初めてのライブラリ","配線","3行のコード","色とスマホ","よくある問題とあなたの番"]
 ],
 "ru": [
  "Соберите комнатную метеостанцию, которую можно проверять с телефона без приложения и без роутера. Датчик DHT11 измеряет температуру и влажность, значения видны на странице для телефона из эпизода 12 (на 192.168.4.1), которая сама обновляется каждые пять секунд, а цветной светодиод из эпизода 6 показывает комфорт с одного взгляда: зелёный приятно, красный жарко, синий холодно, фиолетовый сыро, жёлтый сухо. Подключение показано шаг за шагом строго сверху, с карточкой подключения. Вы установите свою первую библиотеку (как разговорник, написанный кем-то другим) в Library Manager Arduino IDE, подключите трёхвыводный модуль к GPIO 4, будете опрашивать его раз в две секунды через millis() и отлавливать сбои с isnan(). Плюс: частые проблемы (\"нет ответа\" и нагрев платы) и ваша очередь: запомнить максимум и минимум температуры.",
  ["Результат","Внутри DHT11","Ваша первая библиотека","Подключение","Три строки кода","Цвета и телефон","Частые проблемы и ваша очередь"]
 ],
 "vi": [
  "Làm một trạm thời tiết cho phòng của bạn có thể xem từ điện thoại, không ứng dụng và không router. Cảm biến DHT11 đo nhiệt độ và độ ẩm, các giá trị hiện trên trang điện thoại từ tập 12 (tại 192.168.4.1) tự tải lại mỗi năm giây, còn đèn LED màu từ tập 6 cho thấy độ dễ chịu chỉ trong một cái nhìn: xanh lá dễ chịu, đỏ nóng, xanh dương lạnh, tím ẩm, vàng khô. Đấu dây được chỉ từng bước từ trên xuống, kèm thẻ đấu dây. Bạn sẽ cài thư viện đầu tiên (như một cuốn sách mẫu câu do người khác viết) trong Library Manager của Arduino IDE, nối mô-đun ba chân vào GPIO 4, đọc mỗi hai giây bằng millis() và bắt lỗi không trả lời bằng isnan(). Thêm nữa: các lỗi thường gặp (\"không trả lời\" và nhiệt từ bo mạch), và đến lượt bạn: lưu nhiệt độ cao nhất và thấp nhất.",
  ["Kết quả","Bên trong DHT11","Thư viện đầu tiên","Đấu dây","Ba dòng mã","Màu sắc và điện thoại","Lỗi thường gặp và đến lượt bạn"]
 ]
}
repo='https://github.com/emjnbulut/esp32-from-zero'
links='\n\nCode + lesson: '+repo+'/tree/main/lessons/13-weather-station\nLearning Lab: https://emjnbulut.github.io/esp32-learning-lab/\nCourse source: '+repo
credit='\n\nMusic: "Lobby Time" by Kevin MacLeod (incompetech.com), CC BY 4.0: https://creativecommons.org/licenses/by/4.0/\nNarration: Chatterbox TTS (Resemble AI, MIT), with the creator\'s own voice. Accent references: LibriVox (public domain) and Google FLEURS (CC BY 4.0). https://creativecommons.org/licenses/by/4.0/\n\n#ESP32 #Arduino #DHT11 #WeatherStation #Electronics'
TAGS='ESP32 weather station, ESP32 DHT11, DHT11 Arduino IDE, ESP32 temperature humidity, ESP32 phone weather station, DHT sensor library, ESP32 softAP, ESP32 web server, ESP32 millis, ESP32 isnan, DHT11 wiring, ESP32 project, ESP32 projects for beginners, ESP32 for beginners, ESP32 tutorial, ESP32 From Zero, ESP32 starter kit, ESP32 Arduino IDE'
assert 15<=len(TAGS.split(', '))<=25 and len(TAGS)<=500
loc={}
for lang,(intro,names) in T.items():
    title=TITLES[lang]+TAG
    assert len(names)==len(times)==len(chapters),(lang,len(names))
    assert len(title)<=100,(lang,len(title))
    NL='\n'
    loc[lang]={'draft':True,'title':title,'description':intro+NL+NL+START[lang]+' https://youtu.be/RyR4OEA7ESA'+NL+PREV[lang]+' '+PREVURL+links+NL+PL[lang]+' https://www.youtube.com/playlist?list='+PLID+NL+NL+NL.join(t+' '+n for t,n in zip(times,names))+credit}
assert set(loc)==set(TITLES)==set("en tr hi pt es de fr ar id ja ru vi".split())
(here/'localize.json').write_text(json.dumps(loc,ensure_ascii=False,indent=1)+'\n',encoding='utf-8')
md='# Episode 13 (DRAFT) - DHT11 weather station: first library, millis() 2 s read, isnan(), color LED comfort and auto-refresh phone page\n\n> **DRAFT**: English script is not approved by the creator yet.\n\nChapter times: '+('PROVISIONAL (times to be filled after the edit); regenerate after final schedule.' if provisional else 'generated from final schedule with the channel bumper offset.')+'\n\n'
md+='Original language: English. Category: Education.\n\n'
md+='## English\n\n'+loc['en']['title']+'\n\n'+loc['en']['description']+'\n\n## Turkish\n\n'+loc['tr']['title']+'\n\n'+loc['tr']['description']
md+='\n\n## Tags\n\n'+TAGS+'\n'
md+='\n\n## Upload checklist\n\n- Replace EP12_URL with the real episode 12 link, then re-run make_localize.py.\n- Remove "draft": true from localize.json (update make_localize.py and re-run) before live tools/publish.py.\n- Final EN video, four separate dub tracks, 12 subtitle languages.\n- Re-run make_localize.py after all narration and final schedule (times to be filled after the edit).\n- Review final video/audio and thumbnail before uploading.\n'
(here/'youtube.md').write_text(md,encoding='utf-8')
print('ep13 metadata:',len(loc),'languages;', 'PROVISIONAL (times to be filled after the edit)' if provisional else 'final schedule',times)
