"""DRAFT (English script not approved by the creator yet).
Source of video/ep13/dub/{hi,pt,es}.json (the Turkish dub, spelled phonetically, comes from make_script.py via dub/tr.json).
Numbers are spelled out in words so the length check below measures what the voice really says (the IP address is said digit by digit, like the English).
The same text is the subtitle for hi/pt/es (see make_subs.py: dub and subtitle must be the same sentences).
Hindi: English tech terms are written in Devanagari (no Latin letters inside Hindi lines).
Written tight like ep12 (mean <= 0.68, max <= 0.85): the voices pause at every punctuation mark, so prefer commas over full stops, few colons.
Analogies kept (video/ANALOGIES.md): phrase book (library), house number (IP address).
Usage: python video/ep13/make_dubs.py"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
IDS = [s["id"] for s in json.loads((ROOT / "script.json").read_text(encoding="utf-8"))["segments"]]

HI = [
    # s01
    "नीले डिब्बे पर फूँक मारूँ, नमी चालीस से नब्बे प्रतिशत हो जाए।",
    # s02
    "फ़ोन में भी यही अंक अपने आप बदलें, न ऐप, न राउटर।",
    # s03
    "एक सस्ता सेंसर, एक तार, और तीन लाइन कोड काम करें।",
    # s04
    "आज कमरे का मौसम स्टेशन बनाएँ, स्क्रीन दस से, फ़ोन पेज बारह से।",
    # s05
    "यह डी एच टी ग्यारह है, अंदर दो सेंसर, तापमान और नमी के।",
    # s06
    "नमी वाली प्लेट हवा से पानी सोखे, ज़्यादा पानी से उसका मान बदलता है।",
    # s07
    "तापमान का छोटा थर्मिस्टर है, गर्मी से बदलता रेज़िस्टर।",
    # s08
    "अंदर की चिप दोनों नापकर एक तार से छोटे लंबे पल्स भेजती है।",
    # s09
    "पल्स हाथ से पढ़ना कठिन, इसलिए लाइब्रेरी लेते हैं, बोलचाल की किताब, सेंसर पल्स बोले, वो नंबर दे, फ़र्क यह, अपलोड पर कोड स्केच में कॉपी हो।",
    # s10
    "आर्डुइनो आई डी ई में लाइब्रेरी मैनेजर खोलें, डी एच टी सेंसर लाइब्रेरी ऐडाफ्रूट डालें, यूनिफ़ाइड पर इंस्टॉल ऑल चुनें।",
    # s11
    "वायरिंग, स्क्रीन पिन इक्कीस, बाईस पर, दस जैसे।",
    # s12
    "तीन पिन, प्लस तीन दशमलव तीन वोल्ट, माइनस ग्राउंड, आउट चार।",
    # s13
    "डेटा का छोटा रेज़िस्टर मॉड्यूल पर है, बस तीन तार लगें।",
    # s14
    "एक लाइन सेंसर बनाए, पिन व मॉडल, सेटअप में डी एच टी डॉट बिगिन जगाए।",
    # s15
    "फिर तीन ज़रूरी लाइनें, तापमान, नमी पढ़ें और प्रिंट करें।",
    # s16
    "नियम, डी एच टी ग्यारह धीमे बोले, दो सेकंड में एक जवाब, मिलिस टाइमर दो सेकंड पर पूछे।",
    # s17
    "कभी जवाब न आए, मान संख्या नहीं, इज़ नैन यही जाँचे, गलत मान की जगह नो आंसर दिखे।",
    # s18
    "स्क्रीन पर बड़े अंकों में तापमान, नीचे नमी, और खुश चेहरा जब कमरा अच्छा हो।",
    # s19
    "सरल नियम, सत्ताईस से ऊपर गरम, अठारह नीचे ठंडा, फिर नम या सूखा, अंक खुद बदलें।",
    # s20
    "फ़ोन पेज बारह जैसा, बोर्ड वाई-फ़ाई खोले, घर के नंबर, एक नौ दो डॉट एक छह आठ डॉट चार डॉट एक पर वही मान।",
    # s21
    "एक लाइन पेज को हर पांच सेकंड रीलोड करे, दबाना नहीं पड़ता।",
    # s22
    "अब फूँक मारें, नमी बढ़े, चालीस, साठ, नब्बे प्रतिशत, एक मिनट में फिर सूख जाए।",
    # s23
    "आम समस्या, स्क्रीन पर नो आंसर, अक्सर डेटा तार चार पर नहीं, या प्लस माइनस उल्टे।",
    # s24
    "दूसरी बात, तापमान ज़्यादा दिखे, बोर्ड हवा गरम करे, सेंसर दूर रखें, डी एच टी ग्यारह दो डिग्री ऊपर नीचे।",
    # s25
    "आपकी बारी, शुरू से अब तक का सबसे ऊँचा और कम तापमान फ़ोन पेज पर दिखाएँ।",
    # s26
    "कोड और हल लेसन फ़ोल्डर में, लिंक नीचे, कमरे में नमी कितनी है? कमेंट में लिखें।",
    # s27
    "अगली बार केलों से पियानो, वहीं मिलेंगे।",
]

PT = [
    # s01
    "Assopro na caixinha azul, umidade salta de quarenta a noventa por cento.",
    # s02
    "No celular muda igual, sozinho. Sem app, sem roteador.",
    # s03
    "Um sensor barato, um fio de dados e três linhas de código.",
    # s04
    "Hoje uma estação pro quarto, tela do dez e página do doze.",
    # s05
    "Esse é o DHT onze, na gaiola azul tem temperatura e umidade.",
    # s06
    "A umidade tem uma placa que absorve água do ar, mudando seu valor elétrico.",
    # s07
    "A temperatura é um termistor, resistor que muda no calor.",
    # s08
    "Um chip mede os dois e manda num fio pulsos curtos e longos.",
    # s09
    "Ler pulsos na mão é duro, usamos biblioteca, um livro de frases alheio, o sensor fala pulsos, ela dá números, o código dela vai pro sketch ao enviar.",
    # s10
    "Na IDE, abra o gerenciador, busque DHT sensor library da Adafruit e instale tudo.",
    # s11
    "Ligação, a tela fica nos vinte e um e vinte e dois, como no dez.",
    # s12
    "Três pinos, mais no três ponto três volts, menos no terra, out no quatro.",
    # s13
    "O resistor de dados já vem no módulo, três fios bastam.",
    # s14
    "Uma linha cria o sensor, pino e modelo, DHT ponto begin acorda.",
    # s15
    "As três linhas chave, ler temperatura, umidade e exibir.",
    # s16
    "Regra, o DHT onze fala devagar, responde a cada dois segundos, então o millis pergunta nesse tempo.",
    # s17
    "Às vezes falha, não vem número, e is N A N checa isso, mostramos sem resposta em vez de erro.",
    # s18
    "Na tela, temperatura grande, umidade abaixo e carinha sorrindo no clima bom.",
    # s19
    "Regra simples, acima de vinte e sete quente, abaixo de dezoito frio, ou úmido e seco.",
    # s20
    "Página do doze, a placa abre Wi-Fi, número da casa, um nove dois ponto um seis oito ponto quatro ponto um.",
    # s21
    "Uma linha extra recarrega a página a cada cinco segundos.",
    # s22
    "Assopre e veja subir, quarenta, sessenta, noventa, num minuto seca de novo.",
    # s23
    "Falha comum, diz sem resposta, fio fora do pino quatro ou mais e menos trocados.",
    # s24
    "Outro erro, leitura alta, a placa esquenta o ar, afaste o sensor, o DHT onze varia dois graus.",
    # s25
    "Sua vez, guarde a maior e a menor temperatura desde que ligou e mostre na página.",
    # s26
    "Código e solução na pasta, link abaixo, qual a umidade no seu quarto agora? Comente.",
    # s27
    "Na próxima, piano de bananas. Até lá.",
]

ES = [
    # s01
    "Soplo en esta caja azul, la humedad sube de cuarenta a noventa por ciento.",
    # s02
    "El celular muestra igual y actualiza solo. Sin app ni router.",
    # s03
    "Un sensor barato, un cable de datos y tres líneas de código.",
    # s04
    "Hoy una estación del clima, pantalla del diez, página del doce.",
    # s05
    "Este es el DHT once, dentro trae sensores de temperatura y humedad.",
    # s06
    "La humedad usa una placa que absorbe agua del aire y cambia su valor eléctrico.",
    # s07
    "La temperatura usa un termistor, cambia con el calor.",
    # s08
    "Un chip mide ambos y manda por un cable pulsos cortos y largos.",
    # s09
    "Leer pulsos a mano cuesta, usamos librería, un libro de frases ajeno, el sensor habla pulsos, ella da números, su código se copia al sketch al subir.",
    # s10
    "En la IDE abre el gestor, busca DHT sensor library de Adafruit e instala todo.",
    # s11
    "Conexión, pantalla en pines veintiuno y veintidós, como el diez.",
    # s12
    "Tres pines, más a tres punto tres voltios, menos a tierra, out al cuatro.",
    # s13
    "La resistencia de datos ya viene en el módulo, tres cables bastan.",
    # s14
    "Una línea crea el sensor, pin y modelo, DHT punto begin lo despierta.",
    # s15
    "Tres líneas clave, leer temperatura, humedad e imprimir.",
    # s16
    "Regla, el DHT once habla lento, responde cada dos segundos, millis pregunta a ese ritmo.",
    # s17
    "A veces no responde, no es número, is N A N lo revisa, mostramos sin respuesta en vez de error.",
    # s18
    "En pantalla, temperatura grande, humedad abajo y carita feliz si está agradable.",
    # s19
    "Regla simple, sobre veintisiete calor, bajo dieciocho frío, luego húmedo o seco.",
    # s20
    "Página del doce, abre su Wi-Fi, número de casa, uno nueve dos punto uno seis ocho punto cuatro punto uno.",
    # s21
    "Una línea extra recarga la página cada cinco segundos, sin tocar.",
    # s22
    "Sóplale y mira subir, cuarenta, sesenta, noventa, en un minuto se seca.",
    # s23
    "Falla común, dice sin respuesta, falta cable en pin cuatro o están invertidos.",
    # s24
    "Otra, temperatura alta, la placa calienta el aire, aléjalo un poco, el DHT once varía dos grados.",
    # s25
    "Tu turno, guarda la temperatura máxima y mínima desde el inicio en la página.",
    # s26
    "Código y solución en la carpeta, enlace abajo, ¿qué humedad hay en tu cuarto ahora? Comenta.",
    # s27
    "La próxima, piano con plátanos. ¡Nos vemos!",
]

# Lines shortened after the narrated fit report (dub.py --report): empty until ep13 is narrated.
PT_FIT = {}
ES_FIT = {}
HI_FIT = {}
FIT = {"hi": HI_FIT, "pt": PT_FIT, "es": ES_FIT}

TARGET = {"hi": 0.85, "pt": 0.85, "es": 0.85}
MEAN_TARGET = 0.68


def check(langs, english):
    """Print per-language max/mean char ratio vs the English narration; return the failures."""
    over = []
    for lang, seg in langs.items():
        ratios = {k: len(seg[k]) / len(english[k]) for k in english}
        worst = max(ratios, key=ratios.get)
        mean = sum(ratios.values()) / len(ratios)
        print(f"{lang}: max {ratios[worst]:.2f} ({worst}), mean {mean:.2f}, target max <= {TARGET[lang]:.2f}, mean <= {MEAN_TARGET:.2f}")
        if mean > MEAN_TARGET:
            print(f"  OVER {lang} mean {mean:.2f}")
            over.append((lang, "mean", mean))
        for k, r in ratios.items():
            if r > TARGET[lang] + 1e-9:
                print(f"  OVER {lang} {k}: {r:.2f} ({len(seg[k])} vs {len(english[k])} chars)")
                over.append((lang, k, r))
        if lang == "hi":
            for k, v in seg.items():
                if re.search(r"[A-Za-z]", v):
                    print(f"  LATIN letters in hi {k}")
                    over.append((lang, k, 0))
        for k, v in seg.items():
            if re.search(r"\d", v.replace("ESP32", "")):
                print(f"  DIGITS in {lang} {k}")
                over.append((lang, k, 0))
    return over


if __name__ == "__main__":
    script = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
    english = {s["id"]: s["text"] for s in script["segments"]}
    out = ROOT / "dub"
    out.mkdir(exist_ok=True)
    langs = {}
    for lang, voice, lines in (("hi", "hi-IN-MadhurNeural", HI), ("pt", "pt-BR-AntonioNeural", PT), ("es", "es-MX-JorgeNeural", ES)):
        assert len(lines) == len(IDS), (lang, len(lines), len(IDS))
        seg = dict(zip(IDS, lines))
        seg.update(FIT.get(lang, {}))  # lines shortened after the narrated fit report
        langs[lang] = seg
        (out / f"{lang}.json").write_text(json.dumps({"draft": True, "voice": voice, "rate": "+0%", "segments": seg}, ensure_ascii=False, indent=1), encoding="utf-8")
    print("dubs written:", ", ".join(langs))
    over = check(langs, english)
    if over:
        raise SystemExit(f"{len(over)} length check failure(s)")
