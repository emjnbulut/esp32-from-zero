"""DRAFT (English script not approved by the creator yet) — source of uno/video/ep01/dub/{hi,pt,es}.json.
The Turkish dub comes from uno/video/ep01/make_script.py via dub/tr.json.
Spoken texts for voice cloning:
- HI: Hindi in Devanagari with common English tech words kept as spoken in India (Arduino, USB, port, etc.)
- PT: Brazilian Portuguese
- ES: Latin-American Spanish
Technical names are preserved exactly; spoken numbers are written as words; no segment may exceed 1.08x EN length (aim <= 1.05x, shorter for HI).
Usage: python uno/video/ep01/make_dubs.py
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent
SCRIPT = json.loads((ROOT / "script.json").read_text(encoding="utf-8"))
IDS = [s["id"] for s in SCRIPT["segments"]]

REQUIRED_TECH = [
    "Arduino IDE", "Verify", "Upload", "Serial Monitor", "Select other board and port",
    "Unknown", "CH340", "WCH", "ATmega328P", "File > Examples > Basics > Blink",
    "setup", "loop", "pinMode", "digitalWrite", "HIGH", "LOW", "delay",
    "Serial.begin", "Serial.println", "9600",
]

# Spoken numbers must be words; digits are allowed only in these technical identifiers/version tokens.
ALLOWED_DIGITS = ("CH340", "ATmega328P", "9600", "Windows 10", "IDE 2", "COM3")

HI = [
    # s01
    "ये छोटा board दिल की तरह धड़क रहा है। और दस मिनट बाद, आपका भी।",
    # s02
    "ये computer से बात भी करेगा। कोई अनुभव नहीं चाहिए: बस board, cable, और computer।",
    # s03
    "आइए step by step setup करें।",
    # s04
    "बस इतना ही चाहिए। पहला, एक Arduino Uno। आपके पास original हो या starter kit वाला clone, दोनों चलेंगे।",
    # s05
    "दूसरा, USB cable। Uno में चौकोर USB-B plug लगता है, कई printers जैसा।",
    # s06
    "ध्यान रहे, cable data वाली हो, कुछ सिर्फ़ charge करती हैं। Board को power मिलेगी, पर computer बात नहीं करेगा।",
    # s07
    "Data cable के अंदर चार तार हैं: दो power के, दो data के। Charge-only cable में दो data तार नहीं होते।",
    # s08
    "तीसरा, computer: Windows 10 या नया, macOS Catalina या नया Mac, या Linux। सब चौंसठ bit।",
    # s09
    "अब software। इसे workshop समझें जहाँ board के instructions लिखते हैं। ये Arduino IDE है, और मुफ़्त है।",
    # s10
    "arduino dot cc slash software पर जाएँ, अपने system का नया Arduino IDE 2 download करें।",
    # s11
    "Windows में file चलाएँ, installer के steps पूरे करें। कुछ मिनट लगेंगे।",
    # s12
    "Mac पर app को Applications folder में डालें। Linux में AppImage को executable बना कर चलाएँ। Linux में port के लिए एक extra step है, वो description में है।",
    # s13
    "इसे खोलें। बाईं ओर एक tick और एक arrow है। बगल में board चुनने का box। बीच का बड़ा हिस्सा है जहाँ आप code लिखते हैं।",
    # s14
    "अब board लगाएँ। ON लिखी एक हरी light जलेगी। ये power light है, board को power मिल रही है।",
    # s15
    "Original Uno को IDE अपने आप पहचान लेता है। आपको bold में Arduino Uno और COM3 जैसा port दिखेगा।",
    # s16
    "Clones थोड़े अलग हैं। USB से बात करने के लिए हर Uno में एक छोटी translator chip होती है। Original में Arduino टीम की chip है। ज़्यादातर clones में सस्ती CH340 chip होती है।",
    # s17
    "इसलिए clone अक्सर Unknown दिखता है। कुछ ख़राब नहीं है। Select other board and port दबाएँ, Uno लिखें, Arduino Uno और port चुनें, फिर OK करें।",
    # s18
    "पता नहीं कौन सा port है? Board निकालें, देखें कौन सा ग़ायब हुआ। वापस लगाएँ, वही है।",
    # s19
    "अगर clone में कोई नया port न दिखे, तो driver नहीं है। Chip बनाने वाली company WCH से download करें। Link description में है। Install करें, board फिर लगाएँ, और port list देखें।",
    # s20
    "सवाल: हरी light जल रही है, पर port नहीं दिखता। कौन सी दो चीज़ें आज़माएँगे? Video रोकें, सोचें।",
    # s21
    "Charge वाली की जगह data cable। और clone हो तो CH340 driver।",
    # s22
    "पहले program की बारी। IDE में File > Examples > Basics > Blink खोलें। Arduino इसे sketch कहता है।",
    # s23
    "हर sketch के दो हिस्से हैं। एक सुबह की आदत जो एक बार हो, फिर दिन जो रोज़ दोहराए। setup शुरू में एक बार चलता है। loop बार-बार, हमेशा चलता है।",
    # s24
    "setup में pinMode पिन तेरह को output बनाता है, ताकि board उससे power भेज सके। पिन तेरह board पर L लिखे छोटे LED से जुड़ा है।",
    # s25
    "loop में चार कदम हैं। पहले digitalWrite और HIGH छोटा LED जलाते हैं। फिर delay एक हज़ार एक सेकंड रुकता है। LOW उसे बंद करता है, फिर एक सेकंड रुकता है। delay में board कुछ और नहीं करता।",
    # s26
    "Upload से पहले: LED क्या करेगा? रुकें, अंदाज़ा लगाएँ।",
    # s27
    "पहले tick दबाएँ। ये Verify है: ये code जाँच कर board के लिए बदलता है। फिर arrow दबाएँ: Upload।",
    # s28
    "अंदर ये होता है। आपका code cable से translator chip में, फिर main chip, ATmega328P में जाता है। Data जाते समय TX और RX lights चमकती हैं।",
    # s29
    "और ये रहा। एक सेकंड चालू, एक सेकंड बंद। कोने में छोटा message बताता है कि upload पूरा हुआ। आपने एक chip program कर दी।",
    # s30
    "अब सिर्फ़ संख्याएँ बदल कर इसे अपना बनाएँ। सौ millisecond चालू, डेढ़ सौ बंद, फिर सौ चालू, और साढ़े छह सौ आराम।",
    # s31
    "जोड़ कर देखें: ठीक एक सेकंड। कैसा दिखेगा? रुकें और सोचें।",
    # s32
    "दिल की धड़कन। वही board, वही code की lines। बस संख्याएँ बदलीं।",
    # s33
    "रुकें और अपने शब्दों में बताएँ: पहले sketch में LED पूरे एक सेकंड तक क्यों जलता है?",
    # s34
    "क्योंकि HIGH के बाद delay एक हज़ार आता है, और उस सेकंड कुछ और नहीं चलता।",
    # s35
    "एक बात और: board बात भी कर सकता है। Serial.begin 9600 आपके computer से तय speed पर बातचीत शुरू करता है।",
    # s36
    "Serial.println एक line text भेजता है। loop में हम सेकंड गिनते हैं और हर बार संख्या भेजते हैं।",
    # s37
    "इसे upload करें, फिर ऊपर दाएँ Serial Monitor दबाएँ। नीचे speed 9600 सेट करें, वही संख्या जो code में है।",
    # s38
    "और board कहता है: Hello! I am your Arduino. Seconds awake: एक, दो, तीन।",
    # s39
    "आख़िर में, वो चार समस्याएँ जो लगभग सबको आती हैं, और उनके हल।",
    # s40
    "एक: port नहीं। Data cable लें, दूसरा USB port देखें, hub की जगह सीधे लगाएँ, और clone में driver डालें।",
    # s41
    "दो: not in sync error। Tools menu में board और port जाँचें। Port इस्तेमाल करते apps बंद करें, reset दबाएँ, और pin शून्य व एक से सब हटाएँ। इन्हीं दो pins से upload होता है।",
    # s42
    "तीन: access denied, या port busy। कोई और window, अक्सर Serial Monitor, port पकड़े है। उसे बंद करें, या computer restart करें।",
    # s43
    "चार, Linux में: permission denied। User को dialout group में जोड़ें, log out कर फिर आएँ।",
    # s44
    "अब आप Arduino IDE install कर, original या clone Uno जोड़ कर, sketch upload कर के board का message पढ़ सकते हैं।",
    # s45
    "अगली बार ये board आवाज़ से दूरी नापेगा, और पास आने पर तेज़ beep करेगा। एक parking sensor।",
    # s46
    "Code और सभी links description में हैं। किस step में सबसे ज़्यादा समय लगा? Comments में बताएँ।",
]

PT = [
    # s01
    "Esta plaquinha bate como um coração. Em dez minutos, a sua também vai.",
    # s02
    "Ela até conversa com o computador. Sem experiência: só a placa, um cabo e um computador.",
    # s03
    "Vamos fazer passo a passo.",
    # s04
    "Eis tudo que você precisa. Primeiro, um Arduino Uno. Pode ser original, ou clone de um kit inicial. Os dois servem.",
    # s05
    "Segundo, um cabo USB. O Uno usa o plugue USB-B quadrado, o mesmo de muitas impressoras.",
    # s06
    "Um detalhe importa: o cabo precisa passar dados. Alguns só carregam. A placa recebe energia, mas o computador não fala com ela.",
    # s07
    "Num cabo de dados há quatro fios: dois de energia e dois de dados. Um cabo só de carga não tem os dois fios de dados.",
    # s08
    "Terceiro, um PC: Windows 10 ou acima, Mac com macOS Catalina ou acima, ou Linux. Sessenta e quatro bits.",
    # s09
    "Agora o software. Pense nele como a oficina onde você escreve instruções para a placa. Chama-se Arduino IDE, e é grátis.",
    # s10
    "Acesse arduino ponto cc barra software e baixe o último Arduino IDE 2 para seu sistema.",
    # s11
    "No Windows, rode o arquivo e siga o instalador. Pode levar alguns minutos.",
    # s12
    "No Mac, arraste o app para a pasta Applications. No Linux, torne o arquivo AppImage executável e rode. O Linux tem um passo extra para a porta, está na descrição.",
    # s13
    "Abra. À esquerda, um visto e uma seta. Ao lado, uma caixa para escolher a placa. A página grande no meio é onde vai o código.",
    # s14
    "Agora ligue a placa. Uma luz verde acende, marcada ON. É a luz de energia: a placa está alimentada.",
    # s15
    "Com um Uno original, a IDE reconhece sozinha. Você verá Arduino Uno e uma porta, tipo COM3, em negrito.",
    # s16
    "Clones são um pouco diferentes. Para falar via USB, todo Uno tem um chip tradutor. O original usa um da equipe Arduino. A maioria dos clones usa um chip mais barato, o CH340.",
    # s17
    "Por isso o clone aparece como Unknown. Nada está quebrado. Clique em Select other board and port, digite Uno, escolha Arduino Uno, a porta, e aperte OK.",
    # s18
    "Não sabe qual porta é a sua? Desconecte a placa e veja qual some. Conecte de novo. É essa aí.",
    # s19
    "Se o clone não mostrar nenhuma porta nova, falta o driver. Baixe do fabricante, a WCH. O link está na descrição. Instale, ligue a placa de novo e veja a lista.",
    # s20
    "Pergunta rápida: a luz verde acendeu, mas nenhuma porta aparece. Que duas coisas você tentaria? Pause o vídeo e pense.",
    # s21
    "Um cabo de dados, não só de carga. E no clone, o driver do CH340.",
    # s22
    "Hora do primeiro programa. Na IDE, abra File > Examples > Basics > Blink. O Arduino chama isso de sketch.",
    # s23
    "Todo sketch tem duas partes. Pense numa rotina matinal feita uma vez, e no dia que se repete. setup roda uma vez ao ligar. loop roda sem parar, para sempre.",
    # s24
    "Em setup, pinMode torna o pino treze uma saída, para a placa enviar energia. O pino treze vai a um pequeno LED na placa, marcado L.",
    # s25
    "O loop tem quatro passos. Primeiro, digitalWrite com HIGH acende o LED. Depois, delay mil espera um segundo. LOW apaga, e passa outro segundo. Durante um delay, a placa não faz mais nada.",
    # s26
    "Antes de enviar: o que você acha que o LED vai fazer? Pause e chute.",
    # s27
    "Clique primeiro no visto. É o Verify: ele checa seu código e traduz para a placa. Depois clique na seta: Upload.",
    # s28
    "Veja o que ocorre por dentro. Seu código vai pelo cabo, passa pelo chip tradutor e chega ao chip principal, o ATmega328P. As luzes TX e RX piscam enquanto os dados fluem.",
    # s29
    "E aí está. Aceso um segundo, apagado um segundo. Um aviso no canto diz que o envio acabou. Você acabou de programar um chip.",
    # s30
    "Agora deixe do seu jeito, mudando só números. Cem milissegundos aceso, cento e cinquenta apagado, cem aceso, e seiscentos e cinquenta de pausa.",
    # s31
    "Some tudo: exato um segundo. Como vai ficar? Pause e imagine.",
    # s32
    "Um batimento. Mesma placa, as mesmas linhas. Só os números mudaram.",
    # s33
    "Pause e explique com suas palavras: no primeiro sketch, por que o LED fica aceso por um segundo?",
    # s34
    "Porque após HIGH vem delay mil, e nesse segundo nada mais roda.",
    # s35
    "Mais uma coisa: a placa responde. Serial.begin 9600 abre uma conversa com seu PC, numa velocidade fixa.",
    # s36
    "Serial.println envia uma linha de texto. Em loop, contamos os segundos e enviamos o número sempre.",
    # s37
    "Envie e clique no botão Serial Monitor, no topo à direita. Embaixo, ponha a velocidade em 9600, o mesmo número do código.",
    # s38
    "E a placa diz: Hello! I am your Arduino. Seconds awake: um, dois, três.",
    # s39
    "Por fim, os quatro problemas que quase todo mundo vê, e como resolver.",
    # s40
    "Um: sem porta. Use cabo de dados, tente outra porta USB, ligue direto sem hub, e no clone, instale o driver.",
    # s41
    "Dois: erro not in sync. Confira placa e porta no menu Tools. Feche outros apps usando a porta, aperte reset e tire tudo dos pinos zero e um. Esses dois pinos levam o envio.",
    # s42
    "Três: acesso negado ou porta ocupada. Outra janela, em geral um Serial Monitor, está usando a porta. Feche-a ou reinicie o PC.",
    # s43
    "Quatro, no Linux: permission denied. Ponha seu usuário no grupo dialout, depois saia e entre.",
    # s44
    "Agora você instala a Arduino IDE, conecta um Uno original ou clone, envia um sketch e lê o que a placa diz.",
    # s45
    "Na próxima, a placa mede distância com som, e bipa mais rápido ao chegar perto. Um sensor de ré.",
    # s46
    "Código e links estão na descrição. Qual passo levou mais tempo? Conte nos comentários.",
]

ES = [
    # s01
    "Esta plaquita late como un corazón. En diez minutos, la tuya también.",
    # s02
    "Incluso hablará con tu computadora. Sin experiencia: solo la placa, un cable y tu computadora.",
    # s03
    "Configuremos todo paso a paso.",
    # s04
    "Esto es todo lo que necesitas. Primero, un Arduino Uno. Puede ser original, o un clon de un kit inicial. Ambos sirven.",
    # s05
    "Segundo, cable USB. El Uno usa el conector USB-B cuadrado, como muchas impresoras.",
    # s06
    "Un detalle clave: el cable debe llevar datos. Unos solo cargan. La placa recibe energía, pero tu computadora no le puede hablar.",
    # s07
    "Un cable de datos lleva cuatro hilos: dos de energía, dos de datos. El de solo carga no trae esos dos de datos.",
    # s08
    "Tercero, PC: Windows 10 o superior, Mac con macOS Catalina o superior, o Linux. Sesenta y cuatro bits.",
    # s09
    "Ahora el software. Piensa en él como el taller donde escribes instrucciones para la placa. Se llama Arduino IDE, y es gratis.",
    # s10
    "Ve a arduino punto cc diagonal software y descarga el último Arduino IDE 2 para tu sistema.",
    # s11
    "En Windows, abre el archivo y sigue al instalador. Puede tardar unos minutos.",
    # s12
    "En Mac, arrastra la app a tu carpeta Applications. En Linux, haz ejecutable el AppImage y ábrelo. Linux tiene un paso extra para el puerto, está en la descripción.",
    # s13
    "Ábrelo. A la izquierda, una palomita y una flecha. Al lado, la caja para elegir tu placa. La hoja grande del centro es para tu código.",
    # s14
    "Ahora conecta la placa. Se enciende una luz verde, marcada ON. Es de energía: la placa tiene corriente.",
    # s15
    "Con un Uno original, el IDE lo reconoce solo. Verás Arduino Uno y un puerto, como COM3, en negrita.",
    # s16
    "Los clones son algo distintos. Para hablar por USB, cada Uno lleva un chip traductor. El original usa uno del equipo Arduino. Casi todos los clones usan un chip más barato, el CH340.",
    # s17
    "Por eso el clon suele salir como Unknown. Nada está roto. Haz clic en Select other board and port, escribe Uno, elige Arduino Uno, el puerto, y pulsa OK.",
    # s18
    "¿No sabes cuál es tu puerto? Desconecta la placa y mira cuál desaparece. Reconéctala. Ese es.",
    # s19
    "Si el clon no muestra puerto nuevo, falta el driver. Bájalo del fabricante, WCH. El enlace está en la descripción. Instálalo, reconecta la placa y mira la lista.",
    # s20
    "Pregunta rápida: la luz verde enciende, pero no hay puerto. ¿Qué dos cosas probarías? Pausa el video y piensa.",
    # s21
    "Un cable de datos en vez de solo carga. Y en un clon, el driver CH340.",
    # s22
    "Hora de tu primer programa. En el IDE, abre File > Examples > Basics > Blink. Arduino lo llama sketch.",
    # s23
    "Cada sketch tiene dos partes. Como una rutina matutina de una vez, y un día que se repite. setup corre una vez al iniciar. loop corre sin parar, para siempre.",
    # s24
    "En setup, pinMode hace salida al pin trece, para que la placa envíe energía. El pin trece va a un pequeño LED en la placa, marcado L.",
    # s25
    "El loop tiene cuatro pasos. Primero, digitalWrite con HIGH enciende el LED. Luego delay mil espera un segundo. LOW lo apaga, y pasa otro segundo. Durante un delay, la placa no hace nada más.",
    # s26
    "Antes de subir: ¿qué crees que hará el LED? Pausa y adivina.",
    # s27
    "Haz clic en la palomita. Es Verify: revisa tu código y lo traduce para la placa. Luego clic en la flecha: Upload.",
    # s28
    "Esto pasa por dentro. Tu código baja por el cable, pasa el chip traductor y llega al chip principal, el ATmega328P. Las luces TX y RX parpadean mientras fluyen los datos.",
    # s29
    "Y ahí está. Un segundo prendido, un segundo apagado. Un aviso en la esquina dice que ya subió. Acabas de programar un chip.",
    # s30
    "Ahora hazlo tuyo cambiando solo números. Cien milisegundos encendido, ciento cincuenta apagado, cien encendido, y seiscientos cincuenta en pausa.",
    # s31
    "Súmalos: justo un segundo. ¿Cómo se verá? Pausa e imagínalo.",
    # s32
    "Un latido. Misma placa, mismas líneas. Solo cambiaron los números.",
    # s33
    "Pausa y dilo con tus palabras: en el primer sketch, ¿por qué el LED queda encendido un segundo?",
    # s34
    "Porque tras HIGH viene delay mil, y en ese segundo no corre nada más.",
    # s35
    "Algo más: la placa responde. Serial.begin 9600 abre una charla con tu computadora, a una velocidad fija.",
    # s36
    "Serial.println envía una línea de texto. En loop, contamos los segundos y enviamos el número cada vez.",
    # s37
    "Súbelo y haz clic en Serial Monitor, arriba a la derecha. Abajo, pon la velocidad en 9600, igual que en el código.",
    # s38
    "Y la placa dice: Hello! I am your Arduino. Seconds awake: uno, dos, tres.",
    # s39
    "Por fin, los cuatro fallos que casi todos ven, y cómo arreglarlos.",
    # s40
    "Uno: sin puerto. Usa cable de datos, prueba otro puerto USB, conecta directo sin hub, y en un clon, instala el driver.",
    # s41
    "Dos: error not in sync. Revisa placa y puerto en Tools. Cierra otros programas usando el puerto, pulsa reset y quita lo que esté en los pines cero y uno. Por ahí pasa la subida.",
    # s42
    "Tres: acceso denegado o puerto ocupado. Otra ventana, suele ser un Serial Monitor, ocupa el puerto. Ciérrala o reinicia la PC.",
    # s43
    "Cuatro, en Linux: permission denied. Suma tu usuario al grupo dialout, cierra sesión y vuelve.",
    # s44
    "Ahora puedes instalar Arduino IDE, conectar un Uno original o clon, subir un sketch y leer lo que dice la placa.",
    # s45
    "La próxima, esta placa mide distancia con sonido, y pita más rápido al acercarte. Un sensor de reversa.",
    # s46
    "El código y todos los enlaces están en la descripción. ¿Qué paso tardó más? Comenta abajo.",
]

# PT fit pass (30 Nov, Claude): first PT dub ran up to x1.73 over the English slot; dubs are never sped up,
# so these lines are shortened (meaning kept). Same idea for ES/HI once their reports are in.
FIT = {"pt": {
    "s01": "Esta placa pisca como um coração. A sua também vai.",
    "s04": "Você precisa de: um Arduino Uno, original ou clone de kit. Os dois servem.",
    "s05": "Segundo, um cabo USB-B quadrado, igual ao de impressoras.",
    "s06": "Importante: o cabo precisa passar dados. Cabo só de carga liga a placa, mas o PC não a vê.",
    "s09": "Agora o software: a oficina onde você escreve instruções para a placa. A Arduino IDE, grátis.",
    "s11": "No Windows, rode o instalador e siga os passos.",
    "s12": "No Mac, arraste o app para Applications. No Linux, torne o AppImage executável. A porta no Linux tem um passo extra, na descrição.",
    "s14": "Ligue a placa. A luz verde ON acende: tem energia.",
    "s15": "Com um Uno original, a IDE já mostra Arduino Uno e uma porta, tipo COM3.",
    "s16": "Clones são diferentes. Todo Uno tem um chip tradutor USB. O original usa o da Arduino; muitos clones, o CH340, mais barato.",
    "s18": "Qual porta é a sua? Tire a placa e veja qual some. Ponha de volta.",
    "s24": "Em setup, pinMode faz do pino treze uma saída. Ele vai ao pequeno LED L da placa.",
    "s29": "Pronto! Um segundo aceso, um apagado. O envio acabou: você programou um chip.",
    "s32": "Um batimento. Mesma placa, só os números mudaram.",
    "s35": "Mais uma: a placa responde. Serial.begin 9600 abre uma conversa com o PC.",
    "s36": "Serial.println envia uma linha. No loop, enviamos os segundos.",
    "s37": "Envie e abra o Serial Monitor, no topo à direita. Embaixo, escolha 9600.",
    "s39": "Por fim, quatro erros comuns e a solução.",
    "s43": "Quatro, Linux: permission denied. Seu usuário no grupo dialout, e entre de novo.",
    "s45": "Na próxima: medir distância com som. Um sensor de ré.",
    "s42": "Três: porta ocupada. Outra janela, como o Serial Monitor, a usa. Feche ou reinicie.",
    "s10": "Acesse arduino ponto cc barra software e baixe a Arduino IDE 2.",
    "s13": "Abra. À esquerda, um visto e uma seta. Ao lado, a caixa da placa. No meio, a página do código.",
    "s27": "Clique no visto: o Verify checa e traduz seu código. Depois a seta: Upload.",
},
 "es": {
    "s01": "Esta placa late como un corazón. La tuya también.",
  "s02": "Hasta hablará con tu PC. Sin experiencia: placa, cable y PC.",
  "s03": "Paso a paso.",
  "s05": "Segundo, un cable USB-B cuadrado, como el de impresoras.",
  "s06": "Clave: el cable debe llevar datos. Uno solo de carga enciende la placa, pero la PC no la ve.",
  "s07": "Un cable de datos tiene cuatro hilos: dos de energía y dos de datos. El de carga no trae los de datos.",
  "s11": "En Windows, abre el instalador y síguelo.",
  "s12": "En Mac, arrastra la app a Applications. En Linux, haz ejecutable el AppImage. El puerto en Linux tiene un paso extra, en la descripción.",
  "s14": "Ahora conecta la placa. Se enciende la luz verde ON: tiene energía.",
  "s15": "Con un Uno original, el IDE muestra solo Arduino Uno y un puerto, como COM3.",
    "s16": "Los clones cambian. Todo Uno tiene un chip traductor USB. El original usa el de Arduino; muchos clones, el CH340, más barato.",
  "s19": "¿El clon no muestra puerto? Falta el driver de WCH; el enlace está en la descripción. Instálalo y reconecta.",
  "s20": "Pregunta: la luz verde enciende, pero no hay puerto. ¿Qué dos cosas probarías? Pausa y piensa.",
  "s21": "Un cable de datos. Y en un clon, el driver CH340.",
  "s22": "Tu primer programa. En el IDE, abre File > Examples > Basics > Blink. Arduino lo llama sketch.",
  "s23": "Cada sketch tiene dos partes. setup corre una vez al iniciar. loop se repite para siempre.",
  "s24": "En setup, pinMode hace salida al pin trece. Va al pequeño LED L de la placa.",
  "s25": "El loop tiene cuatro pasos. digitalWrite HIGH enciende el LED, delay mil espera un segundo, LOW lo apaga, y otro segundo. En un delay, la placa no hace nada más.",
  "s27": "Clic en la palomita: Verify revisa y traduce tu código. Luego la flecha: Upload.",
  "s28": "Por dentro: tu código baja por el cable, pasa el chip traductor y llega al ATmega328P. TX y RX parpadean con los datos.",
  "s29": "¡Ahí está! Un segundo prendido, uno apagado. Ya subió: programaste un chip.",
  "s30": "Ahora cambia solo números. Cien encendido, ciento cincuenta apagado, cien encendido, seiscientos cincuenta de pausa.",
  "s35": "Algo más: la placa responde. Serial.begin 9600 abre una charla con tu PC.",
  "s36": "Serial.println envía una línea. En loop, enviamos los segundos.",
  "s37": "Súbelo y abre el Serial Monitor, arriba a la derecha. Abajo, elige 9600.",
    "s38": "Responde: Hello! I am your Arduino. Seconds awake: uno, dos.",
  "s39": "Por último, cuatro fallos comunes.",
  "s41": "Dos: not in sync. Revisa placa y puerto en Tools. Cierra programas que usen el puerto, pulsa reset y libera los pines cero y uno.",
  "s42": "Tres: puerto ocupado. Otra ventana, como un Serial Monitor, lo usa. Ciérrala o reinicia.",
  "s43": "Cuatro, en Linux: permission denied. Agrega tu usuario a dialout.",
  "s45": "La próxima, la placa mide distancia con sonido: un sensor de reversa.",
    "s04": "Necesitas: un Arduino Uno, original o clon de kit. Ambos sirven.",
    "s09": "Ahora el software: el taller donde escribes instrucciones para la placa. El Arduino IDE, gratis.",
    "s10": "Ve a arduino punto cc diagonal software y descarga el Arduino IDE 2.",
    "s13": "Ábrelo. A la izquierda, una palomita y una flecha. Al lado, la caja de la placa. Al centro, tu código.",
},
 "hi": {
  "s10": "arduino dot cc slash software पर जाएँ, और Arduino IDE 2 download करें।",
  "s39": "आख़िर में, चार आम समस्याएँ और उनके हल।"
}}

AIM_MAX = {"hi": 1.00, "pt": 1.05, "es": 1.05}
HARD_MAX = 1.08


def check(langs: dict, english: dict) -> list:
    """Print per-segment and per-language char ratio report vs EN narration; return failures."""
    failures = []
    print("\n--- Per-segment length ratio vs EN (chars) ---")
    header = f"{'seg':<4} {'EN':>4}  " + "  ".join(f"{lg:>12}" for lg in langs)
    print(header)
    for sid in IDS:
        en_len = len(english[sid])
        cells = []
        for lg, seg in langs.items():
            l = len(seg[sid])
            r = l / en_len
            mark = "!" if r > HARD_MAX + 1e-9 else ("*" if r > AIM_MAX[lg] + 1e-9 else " ")
            cells.append(f"{l:3d} ({r:4.2f}){mark}")
        print(f"{sid:<4} {en_len:4d}  " + "  ".join(cells))

    print("\n--- Summary ---")
    for lang, seg in langs.items():
        ratios = {k: len(seg[k]) / len(english[k]) for k in english}
        worst = max(ratios, key=ratios.get)
        mean = sum(ratios.values()) / len(ratios)
        print(f"{lang}: max {ratios[worst]:.2f} ({worst}), mean {mean:.2f}, aim <= {AIM_MAX[lang]:.2f}, hard <= {HARD_MAX:.2f}")
        for k, r in ratios.items():
            if r > HARD_MAX + 1e-9:
                print(f"  FAIL {lang} {k}: {r:.2f} ({len(seg[k])} vs {len(english[k])} chars) > {HARD_MAX:.2f}")
                failures.append((lang, k, r))
            elif r > AIM_MAX[lang] + 1e-9:
                print(f"  WARN {lang} {k}: {r:.2f} ({len(seg[k])} vs {len(english[k])} chars) > aim {AIM_MAX[lang]:.2f}")
        for k, v in seg.items():
            cleaned = v
            for tok in ALLOWED_DIGITS:
                cleaned = cleaned.replace(tok, "")
            if re.search(r"\d", cleaned):
                print(f"  DIGITS in {lang} {k}: {v}")
                failures.append((lang, k, "digits"))
        joined = "\n".join(seg.values())
        for term in REQUIRED_TECH:
            if term not in joined:
                print(f"  MISSING exact term '{term}' in {lang}")
                failures.append((lang, "missing_term", term))
    return failures


if __name__ == "__main__":
    english = {s["id"]: s["text"] for s in SCRIPT["segments"]}
    out = ROOT / "dub"
    out.mkdir(exist_ok=True)
    langs = {}
    for lang, voice, lines in (
        ("hi", "hi-IN-MadhurNeural", HI),
        ("pt", "pt-BR-AntonioNeural", PT),
        ("es", "es-MX-JorgeNeural", ES),
    ):
        assert len(lines) == len(IDS), (lang, len(lines), len(IDS))
        seg = dict(zip(IDS, lines))
        seg.update({k: v for k, v in FIT.get(lang, {}).items() if v})
        langs[lang] = seg
        payload = {"draft": True, "voice": voice, "rate": "+0%", "segments": seg}
        (out / f"{lang}.json").write_text(json.dumps(payload, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("dubs written:", ", ".join(langs))
    failures = check(langs, english)
    if failures:
        raise SystemExit(f"{len(failures)} check failure(s)")
