// Thumbnails for Arduino Made Simple #1 (A/B x 5 languages), drawn as HTML in headless Chromium so every script
// (Devanagari included) is shaped correctly. Hero frames: uno/video/ep01/b3d/build/thumbs/hero_{a,b}.png.
//   node uno/video/ep01/make_thumbs.mjs      (Playwright from video/node_modules)
// Output: uno/video/ep01/build/thumbs/thumb_{A,B}[_{tr,hi,pt,es}].jpg (1280x720)
import fs from 'node:fs';
import path from 'node:path';
import {createRequire} from 'node:module';
import {fileURLToPath} from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, '..', '..', '..');
const require = createRequire(path.join(ROOT, 'video', 'package.json'));
const {chromium} = require('playwright');
const SRC = path.join(HERE, 'b3d', 'build', 'thumbs');
const OUT = path.join(HERE, 'build', 'thumbs');
fs.mkdirSync(OUT, {recursive: true});

const TEXT = {
  A: {en: ['START', 'HERE'], tr: ['BURADAN', 'BAŞLA'], hi: ['यहाँ से', 'शुरू करें'], pt: ['COMECE', 'AQUI'], es: ['EMPIEZA', 'AQUÍ']},
  B: {en: ['PORT NOT', 'SHOWING?'], tr: ['PORT', 'GÖRÜNMÜYOR?'], hi: ['Port नहीं', 'दिख रहा?'], pt: ['PORTA NÃO', 'APARECE?'], es: ['¿NO SALE', 'EL PUERTO?']},
};
const CHIP = {en: 'ARDUINO MADE SIMPLE · EP 1', tr: 'ARDUINO BASİT · BÖLÜM 1', hi: 'ARDUINO MADE SIMPLE · EP 1',
  pt: 'ARDUINO MADE SIMPLE · EP 1', es: 'ARDUINO MADE SIMPLE · EP 1'};

const page = (hero, l1, l2, chip, lang, maxW = [600, 660]) => `<!doctype html><html><head><meta charset="utf-8"><style>
  html,body{margin:0;width:1280px;height:720px;overflow:hidden;background:#0b111c}
  .bg{position:absolute;inset:0;background:url("data:image/png;base64,${hero}") center/cover}
  .shade{position:absolute;inset:0;background:linear-gradient(90deg,rgba(11,17,28,.86) 0%,rgba(11,17,28,.62) 38%,rgba(11,17,28,0) 62%)}
  .wrap{position:absolute;left:56px;top:70px;font-family:${lang === 'hi' ? '"Nirmala UI",' : ''}"Segoe UI Black","Segoe UI",sans-serif}
  .chip{display:flex;align-items:center;gap:18px;font:700 26px "Segoe UI",sans-serif;color:#f4f6f8;letter-spacing:.04em}
  .bar{width:90px;height:8px;background:#e28a48;border-radius:2px}
  .l1,.l2{font-weight:900;line-height:1.0;text-shadow:0 6px 18px rgba(0,0,0,.55);white-space:nowrap}
  .l1{color:#f4f6f8;margin-top:52px}
  .l2{color:#e28a48}
  .ep{position:absolute;left:56px;bottom:56px;background:#e28a48;color:#0b111c;font:800 30px "Segoe UI",sans-serif;padding:2px 16px;border-radius:10px}
</style></head><body><div class="bg"></div><div class="shade"></div>
<div class="wrap"><div class="chip"><div class="bar"></div>${chip}</div><div class="l1" id="l1">${l1}</div><div class="l2" id="l2">${l2}</div></div>
<div class="ep">EP 1</div>
<script>
  for (const [id, max, start] of [["l1", ${maxW[0]}, 150], ["l2", ${maxW[1]}, 170]]) {
    const el = document.getElementById(id); let s = start; el.style.fontSize = s + "px";
    while (el.scrollWidth > max && s > 40) { s -= 4; el.style.fontSize = s + "px"; }
  }
</script></body></html>`;

const browser = await chromium.launch();
const pg = await browser.newPage({viewport: {width: 1280, height: 720}});
for (const v of Object.keys(TEXT)) {
  const hero = fs.readFileSync(path.join(SRC, v === 'A' ? 'hero_a.png' : 'hero_b.png')).toString('base64');
  for (const [lang, [l1, l2]] of Object.entries(TEXT[v])) {
    await pg.setContent(page(hero, l1, l2, CHIP[lang], lang, v === 'B' ? [540, 560] : [600, 660]));
    await pg.waitForTimeout(150);
    const name = `thumb_${v}${lang === 'en' ? '' : '_' + lang}.jpg`;
    await pg.screenshot({path: path.join(OUT, name), type: 'jpeg', quality: 90});
    console.log(name);
  }
}
await browser.close();
