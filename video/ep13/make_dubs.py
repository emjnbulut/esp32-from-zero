"""DRAFT (English script not approved by the creator yet).
Source of video/ep13/dub/{hi,pt,es}.json (the Turkish dub, spelled phonetically, comes from make_script.py via dub/tr.json).
Numbers are spelled out in words so the length check below measures what the voice really says (the IP address is said digit by digit, like the English).
The same text is the subtitle for hi/pt/es (see make_subs.py: dub and subtitle must be the same sentences).
Hindi: English tech terms are written in Devanagari (no Latin letters inside Hindi lines).
Natural spoken sentences (aim mean 0.70-0.76, max <= 0.85): full stops where sentences end, avoid more than 3 commas per sentence.
Analogies kept (video/ANALOGIES.md): phrase book (library), house number (IP address).
Usage: python video/ep13/make_dubs.py"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
IDS = [s["id"] for s in json.loads((ROOT / "script.json").read_text(encoding="utf-8"))["segments"]]

HI = [
    # s01
    "मैं इस नीले डिब्बे पर फूँक मारता हूँ और नमी चालीस से नब्बे तक जाती है।",
    # s02
    "मेरा फ़ोन भी यही नंबर दिखाता है और ये खुद बदलते हैं। न ऐप, न राउटर।",
    # s03
    "एक सस्ता सेंसर, एक डेटा तार, और तीन लाइन कोड जो असली काम करते हैं।",
    # s04
    "आज हम कमरे का मौसम स्टेशन बनाते हैं। रंगीन एलईडी छह से है और फ़ोन पेज बारह से।",
    # s05
    "यह डी एच टी ग्यारह है। इस नीले पिंजरे के अंदर दो सेंसर हैं, तापमान और नमी के।",
    # s06
    "नमी वाला हिस्सा एक छोटी प्लेट है जो हवा से पानी सोखती है। इससे इसका बिजली मान बदलता है।",
    # s07
    "तापमान वाला एक छोटा थर्मिस्टर है, ऐसा रेज़िस्टर जो गर्मी से बदलता है।",
    # s08
    "अंदर की छोटी चिप दोनों नापती है और एक तार से छोटे-लंबे पल्स की कतार भेजती है।",
    # s09
    "हाथ से पल्स समझना मुश्किल है। इसलिए हम लाइब्रेरी लेते हैं, किसी की लिखी बोलचाल की किताब। सेंसर पल्स में बोलता है और किताब नंबर बनाती है। फ़र्क यह कि इसका कोड स्केच में कॉपी होता है।",
    # s10
    "आर्डुइनो आई डी ई में लाइब्रेरी मैनेजर खोलें और ऐडाफ्रूट वाली डी एच टी लाइब्रेरी डालें। यूनिफ़ाइड पर इंस्टॉल ऑल चुनें।",
    # s11
    "ऊपर से वायरिंग देखें। रंगीन एलईडी आगे वाले ब्रेडबोर्ड पर, पिन पच्चीस, छब्बीस, सत्ताईस।",
    # s12
    "डी एच टी ग्यारह पीछे वाले ब्रेडबोर्ड पर। प्लस तीन तीन पर, माइनस ग्राउंड और आउट चार पर।",
    # s12b
    "सीधे पिन हों तो दबा दें। वरना किट के तीन फीमेल-टू-मेल तार लें।",
    # s13
    "डेटा लाइन का छोटा रेज़िस्टर मॉड्यूल पर पहले से लगा है, इसलिए तीन तार काफी हैं।",
    # s13b
    "साथ बना रहे हैं? रुकें, ये सारे कनेक्शन हैं।",
    # s14
    "एक लाइन पिन और मॉडल से सेंसर बनाती है। सेटअप में डी एच टी डॉट बिगिन इसे जगाता है।",
    # s15
    "फिर तीन ज़रूरी लाइनें हैं। तापमान पढ़ें, नमी पढ़ें और प्रिंट करें।",
    # s16
    "एक नियम है। डी एच टी ग्यारह धीरे बोलता है और दो सेकंड में जवाब देता है। मिलिस टाइमर दो सेकंड में पूछता है।",
    # s17
    "कभी जवाब नहीं आता। तब मान संख्या नहीं होता और इज़नैन यही जाँचता है। हम गलत तापमान की जगह कोई जवाब नहीं दिखाते।",
    # s18
    "रंगीन एलईडी बताती है कि कमरा कैसा है। हरा अच्छा, लाल गरम, नीला ठंडा, बैंगनी नम, पीला सूखा।",
    # s19
    "नियम सरल है। सत्ताईस से ऊपर गरम, अठारह से नीचे ठंडा, फिर नम या सूखा। अंक बदल सकते हैं।",
    # s20
    "फ़ोन पेज बारह जैसा है। बोर्ड अपना वाई-फ़ाई खोलता है। घर का नंबर एक नौ दो, एक छह आठ, चार, एक है और वहाँ यही मान दिखते हैं।",
    # s21
    "पेज की एक अतिरिक्त लाइन इसे हर पांच सेकंड में खुद रीलोड करती है।",
    # s22
    "अब फूँक मारें, फ़ोन पर नमी बढ़ते देखें। चालीस, साठ, नब्बे प्रतिशत, और बत्ती बैंगनी हो जाती है।",
    # s23
    "आम समस्या। पेज पर कोई जवाब नहीं और बत्ती बंद, तो डेटा तार पिन चार पर नहीं है या प्लस माइनस उल्टे हैं।",
    # s24
    "दूसरी बात, तापमान ज़्यादा दिखता है। बोर्ड हवा गरम करता है, इसलिए सेंसर दूर रखें। डी एच टी ग्यारह दो डिग्री ऊपर-नीचे देता है।",
    # s25
    "आपकी बारी है। चालू होने के बाद का सबसे ऊँचा और कम तापमान फ़ोन पेज पर दिखाएँ।",
    # s26
    "पूरा कोड और हल नीचे लेसन फ़ोल्डर में हैं। आपके कमरे में नमी कितनी है? कमेंट में बताएँ।",
    # s27
    "अगली बार केलों से पियानो बनाएँगे। मिलते हैं।",
]

PT = [
    # s01
    "Eu assopro esta caixa azul e a umidade salta de quarenta a noventa.",
    # s02
    "Meu celular mostra o mesmo e atualiza só. Sem app, sem roteador.",
    # s03
    "Um sensor barato, um fio e três linhas de código que fazem tudo.",
    # s04
    "Hoje montamos uma estação pro quarto. O LED colorido é do seis e a página é do doze.",
    # s05
    "Este é o DHT onze. Na gaiola azul há dois sensores: um de temperatura e um de umidade.",
    # s06
    "A umidade usa uma placa que absorve água do ar. Mais água muda o seu valor elétrico.",
    # s07
    "A temperatura usa um termistor, um resistor que muda com o calor.",
    # s08
    "Um chip mede os dois e manda num fio uma fila rápida de pulsos curtos e longos.",
    # s09
    "Ler esses pulsos na mão é difícil. Por isso usamos uma biblioteca, um guia de conversação que alguém escreveu. O sensor fala em pulsos e ela os vira números. O código dela é copiado no envio.",
    # s10
    "Na Arduino IDE, abra o gerenciador e instale a DHT sensor library da Adafruit. Aceite instalar tudo.",
    # s11
    "Fiação vista de cima. O LED colorido fica na protoboard da frente, nos pinos vinte e cinco, vinte e seis e vinte e sete.",
    # s12
    "O DHT onze vai na protoboard de trás: mais no três ponto três, menos no terra e out no quatro.",
    # s12b
    "Pinos retos? Encaixe direto. Senão, use três fios fêmea-macho do kit.",
    # s13
    "O resistor da linha de dados já está no módulo, então só três fios bastam.",
    # s13b
    "Montando junto? Pause: são todas as conexões.",
    # s14
    "Uma linha cria o sensor com pino e modelo. No setup, o DHT ponto begin acorda ele.",
    # s15
    "Depois as três linhas principais: ler temperatura, umidade e exibir.",
    # s16
    "Uma regra: o DHT onze fala devagar. Ele só responde a cada dois segundos, então o millis pergunta nesse ritmo.",
    # s17
    "Às vezes ele não responde. O valor não é número e o isnan checa isso. Mostramos sem resposta em vez de temperatura errada.",
    # s18
    "O LED colorido mostra o clima: verde bom, vermelho quente, azul frio, roxo úmido e amarelo seco.",
    # s19
    "Regra simples: acima de vinte e sete é quente, abaixo de dezoito é frio, depois úmido ou seco.",
    # s20
    "A página usa a ideia do doze: a placa abre seu Wi-Fi. O número da casa é um nove dois, um seis oito, quatro, um. Lá você vê os valores.",
    # s21
    "Uma linha extra faz a página recarregar a cada cinco segundos.",
    # s22
    "Agora assopre e veja a umidade subir no celular: quarenta, sessenta, noventa, e a luz fica roxa.",
    # s23
    "Problema comum: a página diz sem resposta e a luz apaga. Falta o fio no pino quatro ou mais e menos estão trocados.",
    # s24
    "Outro problema: temperatura um pouco alta. A placa aquece o ar, então afaste o sensor. E o DHT onze varia dois graus.",
    # s25
    "Sua vez: guarde a maior e a menor temperatura desde que ligou e mostre na página.",
    # s26
    "Código e solução estão na pasta abaixo. Qual a umidade no seu quarto agora? Comente.",
    # s27
    "Na próxima, faremos um piano de bananas. Até.",
]

ES = [
    # s01
    "Soplo en esta cajita azul y la humedad sube de cuarenta a noventa.",
    # s02
    "Mi celular muestra igual y se actualiza solo. Sin app ni router.",
    # s03
    "Un sensor barato, un cable y tres líneas que hacen todo el trabajo.",
    # s04
    "Hoy armamos una estación para tu cuarto. El LED de color es del seis y la página del doce.",
    # s05
    "Este es el DHT once. Dentro de la caja azul hay dos sensores: temperatura y humedad.",
    # s06
    "La humedad usa una placa que absorbe agua del aire. Más agua cambia su valor eléctrico.",
    # s07
    "La temperatura usa un termistor, resistencia que cambia con el calor.",
    # s08
    "Un chip mide ambos valores y los manda por un cable en pulsos cortos y largos.",
    # s09
    "Leer esos pulsos a mano cuesta. Por eso usamos una librería, una guía de conversación que alguien escribió. El sensor habla en pulsos y la guía da números. Su código se copia al subir.",
    # s10
    "En Arduino IDE abre el gestor, busca DHT sensor library de Adafruit y acepta instalar todo.",
    # s11
    "Conexión vista desde arriba. El LED de color sigue en la protoboard de adelante, pines veinticinco, veintiséis y veintisiete.",
    # s12
    "El DHT once va en la protoboard de atrás: más a tres punto tres, menos a tierra y out al cuatro.",
    # s12b
    "¿Pines rectos? Insértalo directo. Si no, usa tres cables hembra-macho del kit.",
    # s13
    "La resistencia de datos ya viene en el módulo, así que tres cables bastan.",
    # s13b
    "¿Armando? Pausa: estas son las conexiones.",
    # s14
    "Una línea crea el sensor con pin y modelo. En setup, DHT punto begin lo despierta.",
    # s15
    "Luego las tres líneas clave: leer temperatura, humedad e imprimirlas.",
    # s16
    "Una regla: el DHT once habla lento. Solo responde cada dos segundos, y millis le pregunta a ese ritmo.",
    # s17
    "A veces no responde. Ese valor no es número y isnan lo revisa. Mostramos sin respuesta en vez de temperatura falsa.",
    # s18
    "El LED de color indica el clima: verde bien, rojo calor, azul frío, morado húmedo y amarillo seco.",
    # s19
    "Regla simple: sobre veintisiete calor, bajo dieciocho frío, luego húmedo o seco.",
    # s20
    "La página usa la idea del doce: la placa abre su Wi-Fi. Su número de casa es uno nueve dos, uno seis ocho, cuatro, uno. Allí ves lo mismo.",
    # s21
    "Una línea extra hace que la página se recargue sola cada cinco segundos.",
    # s22
    "Ahora sóplale y mira la humedad subir en el celular: cuarenta, sesenta, noventa, y la luz se pone morada.",
    # s23
    "Problema común: la página dice sin respuesta y la luz se apaga. Falta el cable en el cuatro o están invertidos.",
    # s24
    "Otro fallo: temperatura algo alta. La placa calienta el aire, así que aléjalo. Y el DHT once varía dos grados.",
    # s25
    "Tu turno: guarda la temperatura máxima y mínima desde el inicio en la página.",
    # s26
    "Código y solución en la carpeta abajo. ¿Qué humedad hay en tu cuarto ahora? Cuéntame.",
    # s27
    "La próxima, un piano de plátanos. ¡Nos vemos!",
]

# Lines shortened after the narrated fit report (dub.py --report): empty until ep13 is narrated.
# fitted after the narrated report (4 Dec 2026)
PT_FIT = {
    "s05": "Este é o DHT onze. Na gaiola azul, dois sensores: temperatura e umidade.",
    "s11": "Fiação vista de cima. O LED fica na protoboard da frente, pinos vinte e cinco, vinte e seis e vinte e sete.",
}
ES_FIT = {
    "s03": "Un sensor barato, un cable y tres líneas.",
    "s07": "La temperatura usa un termistor, que cambia con el calor.",
    "s11": "Vista de arriba. El LED sigue adelante: pines veinticinco, veintiséis y veintisiete.",
    "s13": "La resistencia ya viene en el módulo: bastan tres cables.",
}
HI_FIT = {}
FIT = {"hi": HI_FIT, "pt": PT_FIT, "es": ES_FIT}

TARGET = {"hi": 0.85, "pt": 0.85, "es": 0.85}
MEAN_TARGET = 0.76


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
