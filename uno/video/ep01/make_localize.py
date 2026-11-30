"""DRAFT (English script not approved by the creator yet) — source of uno/video/ep01/localize.json and youtube.md.
Placeholder chapter times (0:00) must be replaced after the edit.
Usage: python uno/video/ep01/make_localize.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))

# Extract chapter names directly from script.json; cold open (0:00) is "The result".
CHAPTERS_EN = ["The result"] + [s["chapter"] for s in SCRIPT["segments"] if "chapter" in s]
assert CHAPTERS_EN == [
    "The result",
    "What you need",
    "Install the Arduino IDE",
    "Plug in the board",
    "Your first program",
    "Make it yours",
    "The board talks back",
    "When the upload fails",
    "What's next",
], CHAPTERS_EN

TAG = " | Arduino Made Simple #1"


def chapter_times():
    """chapter start times from build/schedule.json (no bumpers in this series, so episode time = video time);
    first chapter 0:00 (cold open). Falls back to 0:00 placeholders before the narration exists."""
    sp = ROOT / "build" / "schedule.json"
    if not sp.exists():
        return None
    sch = json.loads(sp.read_text(encoding="utf-8"))["segments"]
    times = [0.0] + [sch[s["id"]]["start"] for s in SCRIPT["segments"] if "chapter" in s]
    out = []
    for t in times:
        t = int(t)                      # floor: YouTube jumps to the chapter start, never after the first word
        out.append(f"{t // 60}:{t % 60:02d}")
    return out

TITLES = {
    "en": "Arduino Uno Setup in 10 Minutes: IDE 2, Drivers, First Code",
    "tr": "10 Dakikada Arduino Uno Kurulumu: IDE 2, Sürücü, İlk Kod",
    "hi": "10 मिनट में Arduino Uno Setup: IDE 2, Driver, पहला Code",
    "pt": "Arduino Uno em 10 Minutos: IDE 2, Drivers e Primeiro Código",
    "es": "Arduino Uno en 10 Minutos: IDE 2, Drivers y Primer Código",
    "de": "Arduino Uno in 10 Minuten einrichten: IDE 2, Treiber, Code",
    "fr": "Installer Arduino Uno en 10 min : IDE 2, pilotes, 1er code",
    "ar": "إعداد Arduino Uno في 10 دقائق: IDE 2، التعريف، أول كود",
    "id": "Setup Arduino Uno dalam 10 Menit: IDE 2, Driver, Kode Pertama",
    "ja": "10分でArduino Uno入門：IDE 2、ドライバ、最初のコード",
    "ru": "Настройка Arduino Uno за 10 минут: IDE 2, драйвер, первый код",
    "vi": "Cài đặt Arduino Uno trong 10 phút: IDE 2, Driver, Code đầu tiên",
}

HOOKS = {
    "en": (
        "Complete Arduino Uno setup in 10 minutes: install Arduino IDE 2, connect an original or clone board, and upload your first working sketches.\n"
        "Covers the CH340 driver, fixing port not showing or \"not in sync\" errors, customizing a heartbeat blink, and reading Serial Monitor output."
    ),
    "tr": (
        "10 dakikada eksiksiz Arduino Uno kurulumu: Arduino IDE 2'yi kurun, orijinal ya da klon kartı bağlayın ve ilk çalışan kodlarınızı yükleyin.\n"
        "CH340 sürücüsü, port görünmeme veya \"not in sync\" hatalarının çözümü, kalp atışı blink ve Serial Monitor çıktısı bu videoda."
    ),
    "hi": (
        "10 मिनट में पूरा Arduino Uno setup: Arduino IDE 2 install करें, original या clone board जोड़ें, और अपना पहला code upload करें।\n"
        "इसमें CH340 driver, port नहीं दिखने या \"not in sync\" error का हल, heartbeat blink, और Serial Monitor output शामिल हैं।"
    ),
    "pt": (
        "Configuração completa do Arduino Uno em 10 minutos: instale a Arduino IDE 2, conecte uma placa original ou clone e envie seus primeiros códigos.\n"
        "Inclui o driver CH340, solução para porta que não aparece ou erro \"not in sync\", pisca-pisca de batimento cardíaco e saída no Serial Monitor."
    ),
    "es": (
        "Configuración completa de Arduino Uno en 10 minutos: instala Arduino IDE 2, conecta una placa original o clon y sube tus primeros códigos.\n"
        "Incluye el driver CH340, solución si no aparece el puerto o sale \"not in sync\", parpadeo de latido y lectura en el Serial Monitor."
    ),
    "de": (
        "Komplette Arduino-Uno-Einrichtung in 10 Minuten: Arduino IDE 2 installieren, Original oder Klon verbinden und die ersten Programme hochladen.\n"
        "Mit CH340-Treiber, Hilfe bei fehlendem Port oder \"not in sync\"-Fehlern, Herzschlag-Blink und Ausgabe im Serial Monitor."
    ),
    "fr": (
        "Installation complète de l'Arduino Uno en 10 minutes : installez Arduino IDE 2, branchez une carte originale ou clone et téléversez vos premiers codes.\n"
        "Avec le pilote CH340, la résolution des erreurs de port absent ou \"not in sync\", le clignotement battement de cœur et le Serial Monitor."
    ),
    "ar": (
        "إعداد Arduino Uno كامل في 10 دقائق: ثبّت Arduino IDE 2، وصّل لوحة أصلية أو مقلّدة، وارفع أول أكوادك بنجاح.\n"
        "يشمل تعريف CH340، وحل مشكلة عدم ظهور المنفذ أو خطأ \"not in sync\"، ونبض القلب، وقراءة مخرجات Serial Monitor."
    ),
    "id": (
        "Setup lengkap Arduino Uno dalam 10 menit: pasang Arduino IDE 2, hubungkan board asli atau klon, dan unggah kode pertamamu.\n"
        "Membahas driver CH340, mengatasi port tidak muncul atau error \"not in sync\", kedipan detak jantung, serta membaca output Serial Monitor."
    ),
    "ja": (
        "10分で完了するArduino Unoのセットアップ：Arduino IDE 2の導入から、純正・互換ボードの接続、最初のスケッチ書き込みまで解説します。\n"
        "CH340ドライバの導入、ポートが出ない・\"not in sync\"エラーの対処、心拍点滅のアレンジ、Serial Monitorでの出力確認も網羅。"
    ),
    "ru": (
        "Полная настройка Arduino Uno за 10 минут: установите Arduino IDE 2, подключите оригинал или клон и загрузите первые рабочие скетчи.\n"
        "Внутри: драйвер CH340, решение проблем с отсутствующим портом и ошибкой \"not in sync\", мигание «сердцебиение» и вывод в Serial Monitor."
    ),
    "vi": (
        "Cài đặt Arduino Uno hoàn chỉnh trong 10 phút: cài Arduino IDE 2, kết nối bo mạch gốc hoặc bản sao và nạp những đoạn mã đầu tiên.\n"
        "Bao gồm cài driver CH340, sửa lỗi không hiện cổng hoặc \"not in sync\", tùy chỉnh nháy nhịp tim và đọc dữ liệu trên Serial Monitor."
    ),
}

LINKS = {
    "en": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "CH340 driver (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Linux port fix: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Code: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "tr": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "CH340 sürücüsü (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Linux port çözümü: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Kodlar: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "hi": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "CH340 driver (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Linux port fix: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Code: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "pt": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "Driver CH340 (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Correção de porta no Linux: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Código: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "es": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "Driver CH340 (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Solución de puerto en Linux: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Código: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "de": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "CH340-Treiber (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Linux-Port-Fix: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Code: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "fr": (
        "Arduino IDE : https://www.arduino.cc/en/software\n"
        "Pilote CH340 (WCH) : https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Correctif port Linux : https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Code : https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "ar": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "تعريف CH340 (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "حل المنفذ على Linux: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "الكود: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "id": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "Driver CH340 (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Perbaikan port Linux: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Kode: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "ja": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "CH340ドライバ (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Linuxポート修正: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "コード: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "ru": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "Драйвер CH340 (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Исправление порта в Linux: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Код: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
    "vi": (
        "Arduino IDE: https://www.arduino.cc/en/software\n"
        "Driver CH340 (WCH): https://www.wch-ic.com/downloads/CH341SER_EXE.html\n"
        "Sửa lỗi cổng trên Linux: https://support.arduino.cc/hc/en-us/articles/9005041052444-Fix-udev-rules-on-Linux\n"
        "Mã nguồn: https://github.com/emjnbulut/esp32-from-zero/tree/main/uno/lessons/01-setup"
    ),
}

CHAPTER_HEADER = {
    "en": "Chapters (DRAFT - times to be filled after the edit):",
    "tr": "Bölümler (TASLAK - süreler kurgudan sonra eklenecek):",
    "hi": "अध्याय (DRAFT - समय edit के बाद भरे जाएँगे):",
    "pt": "Capítulos (RASCUNHO - tempos serão preenchidos após a edição):",
    "es": "Capítulos (BORRADOR - los tiempos se llenarán tras la edición):",
    "de": "Kapitel (ENTWURF - Zeiten werden nach dem Schnitt ergänzt):",
    "fr": "Chapitres (BROUILLON - minutage à remplir après le montage) :",
    "ar": "الفصول (مسودة - ستُضاف الأوقات بعد المونتاج):",
    "id": "Bab (DRAF - waktu akan diisi setelah proses edit):",
    "ja": "チャプター（下書き - 編集後に時刻を記入）：",
    "ru": "Главы (ЧЕРНОВИК - таймкоды будут добавлены после монтажа):",
    "vi": "Các chương (BẢN NHÁP - thời gian sẽ được điền sau khi dựng xong):",
}

CHAPTER_NAMES = {
    "en": CHAPTERS_EN,
    "tr": ["Sonuç", "Neler gerekli", "Arduino IDE kurulumu", "Kartı bağlama", "İlk programın", "Kendine uyarla", "Kart cevap veriyor", "Yükleme başarısız olursa", "Sırada ne var"],
    "hi": ["नतीजा", "क्या-क्या चाहिए", "Arduino IDE इंस्टॉल करें", "बोर्ड जोड़ें", "पहला प्रोग्राम", "इसे अपना बनाएँ", "बोर्ड जवाब देता है", "अपलोड फेल होने पर", "आगे क्या है"],
    "pt": ["O resultado", "O que você precisa", "Instalar a Arduino IDE", "Conectar a placa", "Seu primeiro programa", "Deixe do seu jeito", "A placa responde", "Quando o envio falha", "O que vem a seguir"],
    "es": ["El resultado", "Lo que necesitas", "Instalar Arduino IDE", "Conectar la placa", "Tu primer programa", "Hazlo tuyo", "La placa responde", "Cuando falla la carga", "Qué sigue"],
    "de": ["Das Ergebnis", "Was du brauchst", "Arduino IDE installieren", "Board anschließen", "Dein erstes Programm", "Mach es zu deinem", "Das Board antwortet", "Wenn der Upload fehlschlägt", "Wie es weitergeht"],
    "fr": ["Le résultat", "Ce qu'il vous faut", "Installer Arduino IDE", "Brancher la carte", "Votre premier programme", "Personnalisez-le", "La carte répond", "Si le téléversement échoue", "La suite"],
    "ar": ["النتيجة", "ما تحتاجه", "تثبيت Arduino IDE", "توصيل اللوحة", "برنامجك الأول", "اجعله خاصًا بك", "اللوحة ترد عليك", "عند فشل الرفع", "ماذا بعد"],
    "id": ["Hasilnya", "Yang kamu butuhkan", "Pasang Arduino IDE", "Colokkan board", "Program pertamamu", "Buat jadi milikmu", "Board membalas", "Saat unggah gagal", "Selanjutnya"],
    "ja": ["完成イメージ", "必要なもの", "Arduino IDEのインストール", "ボードを接続する", "最初のプログラム", "自分好みに変える", "ボードと会話する", "書き込みが失敗するとき", "次回予告"],
    "ru": ["Результат", "Что понадобится", "Установка Arduino IDE", "Подключение платы", "Первая программа", "Сделай по-своему", "Плата отвечает", "Если загрузка не удаётся", "Что дальше"],
    "vi": ["Kết quả", "Những gì bạn cần", "Cài đặt Arduino IDE", "Cắm bo mạch", "Chương trình đầu tiên", "Biến thành của bạn", "Bo mạch trả lời", "Khi nạp mã thất bại", "Tiếp theo là gì"],
}

CREDIT = (
    "Narration: Chatterbox TTS (Resemble AI, MIT), with the creator's own voice. "
    "Accent references: LibriVox (public domain) and Google FLEURS (CC BY 4.0). "
    "https://creativecommons.org/licenses/by/4.0/"
)

HASHTAGS = "#Arduino #ArduinoUno #ArduinoIDE #Electronics #Microcontroller"

TAGS = (
    "Arduino Uno setup, Arduino IDE 2, Arduino tutorial for beginners, Arduino Made Simple, "
    "CH340 driver, Arduino port not showing, Arduino clone driver, Arduino Uno first code, "
    "Arduino Blink tutorial, Arduino Serial Monitor, Arduino avrdude not in sync, "
    "Arduino Uno R3, ATmega328P, Arduino Linux dialout, Arduino beginner project, "
    "Arduino programming, learn Arduino, Arduino starter kit"
)
assert 15 <= len(TAGS.split(", ")) <= 25 and len(TAGS) <= 500

LANGS = "en tr hi pt es de fr ar id ja ru vi".split()
assert set(TITLES) == set(HOOKS) == set(LINKS) == set(CHAPTER_HEADER) == set(CHAPTER_NAMES) == set(LANGS)

if __name__ == "__main__":
    loc = {}
    for lang in LANGS:
        title = TITLES[lang] + TAG
        names = CHAPTER_NAMES[lang]
        assert len(names) == len(CHAPTERS_EN), (lang, len(names))
        assert len(title) <= 100, (lang, len(title), title)
        times = chapter_times()
        if times:   # real times: drop the "(DRAFT - times to be filled ...)" part of the localized header
            header = CHAPTER_HEADER[lang].split("(")[0].split("（")[0].rstrip() + ":"
        else:
            times, header = ["0:00"] * len(names), CHAPTER_HEADER[lang]
        chapters_block = header + "\n" + "\n".join(f"{t} {n}" for t, n in zip(times, names))
        desc = f"{HOOKS[lang]}\n\n{LINKS[lang]}\n\n{chapters_block}\n\n{CREDIT}\n\n{HASHTAGS}"
        loc[lang] = {"draft": True, "title": title, "description": desc}

    (ROOT / "localize.json").write_text(json.dumps(loc, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    md = (
        "# Episode 1 (DRAFT) - Arduino Uno Setup in 10 Minutes: IDE 2, Drivers, First Code\n\n"
        "> **DRAFT**: English script is not approved by the creator yet. Chapter times (0:00) to be filled after the edit. No music credit yet.\n\n"
        "Original language: English. Category: Education.\n\n"
        f"## English\n\n{loc['en']['title']}\n\n{loc['en']['description']}\n\n"
        f"## Turkish\n\n{loc['tr']['title']}\n\n{loc['tr']['description']}\n\n"
        f"## Tags\n\n{TAGS}\n\n"
        "## Upload checklist\n\n"
        "- Creator approval of English script and final render.\n"
        "- Final EN video, 4 separate dub tracks (tr, hi, pt, es), 12 subtitle languages.\n"
        "- Fill chapter timestamps and music credit in make_localize.py after final edit, then re-run.\n"
    )
    (ROOT / "youtube.md").write_text(md, encoding="utf-8")
    print("ep01 metadata:", len(loc), "languages; DRAFT placeholder chapter times (0:00)")
