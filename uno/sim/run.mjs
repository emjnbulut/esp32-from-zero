// Uno simulator harness: compile a sketch for arduino:avr:uno and run it in avr8js (ATmega328P, 16 MHz).
//
//   node uno/sim/run.mjs <sketchDir> [--ms 3000] [--scenario scenario.json] [--json out.json] [--no-compile]
//
// scenario.json (all optional):
//   { "ms": 3000,
//     "inputs": [ {"t": 500, "pin": "D2", "value": 0}, {"t": 800, "analog": "A0", "volts": 2.5} ],
//     "devices": [ {"type": "hcsr04", "trig": "D9", "echo": "D10",
//                   "distance": [{"t": 0, "cm": 50}, {"t": 2000, "cm": 10}]},
//                  {"type": "lcd_i2c", "addr": "0x27"},
//                  {"type": "keypad4x4", "rows": ["D9","D8","D7","D6"], "cols": ["D5","D4","D3","D2"],
//                   "keys": [{"t": 500, "key": "1", "ms": 120}]} ],
//     "checks": [ {"at": 1500, "pin": "D13", "is": 1},
//                 {"from": 1000, "to": 2000, "pin": "D9", "duty": 0.5, "tol": 0.08},
//                 {"from": 0, "to": 3000, "pin": "D13", "toggles": 3, "tol": 1},
//                 {"from": 50, "to": 450, "pin": "D9", "servoUs": 1500, "tol": 30},
//                 {"from": 50, "to": 450, "pin": "D9", "servoAngle": 90, "tol": 4},
//                 {"from": 100, "to": 600, "pin": "D8", "pulseCount": 500, "tol": 2},
//                 {"from": 100, "to": 600, "pin": "D8", "freqHz": 1000, "tol": 5},
//                 {"lcdAt": 1000, "line": 0, "text": "SAFE LOCKED"},
//                 {"lcdIncludes": "OPEN"},
//                 {"serialIncludes": "Hello"} ] }
//
// Unconnected input pins read LOW unless the sketch enables INPUT_PULLUP (then HIGH) or a scenario drives them.
// Prints a human summary and exits 1 if any check fails. Nothing here is real hardware: label results "simulated".
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {
  CPU, avrInstruction, AVRTimer, timer0Config, timer1Config, timer2Config, AVRIOPort, portBConfig, portCConfig,
  portDConfig, AVRUSART, usart0Config, AVRADC, adcConfig, AVREEPROM, EEPROMMemoryBackend, eepromConfig, AVRTWI,
  twiConfig, PinState,
} from 'avr8js';

const HZ = 16e6;
const US_CYCLES = HZ / 1e6;
const SERVO_MIN_US = 544;
const SERVO_MAX_US = 2400;
const args = process.argv.slice(2);
const opt = (k, d) => (args.includes(k) ? args[args.indexOf(k) + 1] : d);
const sketchDir = path.resolve(args.find((a, i) => !a.startsWith('--') && !(i > 0 && args[i - 1].startsWith('--'))));
const scenario = opt('--scenario') ? JSON.parse(fs.readFileSync(opt('--scenario'), 'utf8')) : {};
const totalMs = Number(opt('--ms', scenario.ms ?? 3000));

// ---- compile -------------------------------------------------------------------------------
const buildDir = path.join(sketchDir, 'build-uno');
if (!args.includes('--no-compile')) {
  const env = { ...process.env };
  if (!env.ARDUINO_DIRECTORIES_BUILTIN_LIBRARIES) {
    try {
      const dataDir = execFileSync('arduino-cli', ['config', 'get', 'directories.data'], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
      const builtinLibs = path.join(dataDir, 'libraries');
      if (fs.existsSync(builtinLibs)) env.ARDUINO_DIRECTORIES_BUILTIN_LIBRARIES = builtinLibs;
    } catch {}
  }
  execFileSync('arduino-cli', ['compile', '--fqbn', 'arduino:avr:uno', '--output-dir', buildDir, sketchDir],
    { stdio: ['ignore', 'pipe', 'inherit'], env });
}
const hexFile = fs.readdirSync(buildDir).find((f) => f.endsWith('.ino.hex') && !f.includes('bootloader'));
const flash = new Uint8Array(0x8000);
for (const line of fs.readFileSync(path.join(buildDir, hexFile), 'utf8').split(/\r?\n/)) {
  if (!line.startsWith(':')) continue;
  const n = parseInt(line.substr(1, 2), 16), addr = parseInt(line.substr(3, 4), 16), type = parseInt(line.substr(7, 2), 16);
  if (type === 0) for (let i = 0; i < n; i++) flash[addr + i] = parseInt(line.substr(9 + i * 2, 2), 16);
}

// ---- machine -------------------------------------------------------------------------------
const cpu = new CPU(new Uint16Array(flash.buffer));
[timer0Config, timer1Config, timer2Config].forEach((c) => new AVRTimer(cpu, c));
const ports = { B: new AVRIOPort(cpu, portBConfig), C: new AVRIOPort(cpu, portCConfig), D: new AVRIOPort(cpu, portDConfig) };
const usart = new AVRUSART(cpu, usart0Config, HZ);
const adc = new AVRADC(cpu, adcConfig);
new AVREEPROM(cpu, new EEPROMMemoryBackend(1024), eepromConfig);
const twi = new AVRTWI(cpu, twiConfig, HZ);
const twiSlaves = new Map();
let activeTwiSlave = null;
twi.eventHandler = {
  start: () => twi.completeStart(),
  stop: () => { activeTwiSlave = null; twi.completeStop(); },
  connectToSlave: (addr) => { activeTwiSlave = twiSlaves.get(addr) ?? null; twi.completeConnect(!!activeTwiSlave); },
  writeByte: (val) => {
    if (activeTwiSlave) { activeTwiSlave.write(val); twi.completeWrite(true); }
    else twi.completeWrite(false);
  },
  readByte: () => twi.completeRead(activeTwiSlave?.read ? activeTwiSlave.read() : 0xff),
};
let serial = '';
usart.onByteTransmit = (b) => { serial += String.fromCharCode(b); };

const PIN = {};
for (let i = 0; i < 8; i++) PIN['D' + i] = ['D', i];
for (let i = 8; i < 14; i++) PIN['D' + i] = ['B', i - 8];
for (let i = 0; i < 6; i++) PIN['A' + i] = ['C', i];
const names = Object.keys(PIN);
const pinRef = (n) => { if (!PIN[n]) throw new Error(`Unknown pin: ${n}`); return PIN[n]; };
const ms = () => (cpu.cycles / HZ) * 1000;

// edge log: per pin, [timeMs, level]
const edges = Object.fromEntries(names.map((n) => [n, []]));
const extPins = new Set();
const level = (n) => { const [p, b] = pinRef(n); const s = ports[p].pinState(b); return s === PinState.High || s === PinState.InputPullUp ? 1 : 0; };
const last = Object.fromEntries(names.map((n) => [n, 0]));
const recordEdge = (n, v) => { if (v !== last[n]) { last[n] = v; edges[n].push([ms(), v]); } };
for (const p of ['B', 'C', 'D']) ports[p].addListener(() => {
  for (const n of names) if (PIN[n][0] === p && !extPins.has(n)) recordEdge(n, level(n));
});

// ---- inputs & virtual devices --------------------------------------------------------------
const inputs = [...(scenario.inputs ?? [])].sort((a, b) => a.t - b.t);
let nextIn = 0;
function applyInput(e) {
  if (e.pin) { const [p, b] = pinRef(e.pin); ports[p].setPin(b, !!e.value); }
  if (e.analog) adc.channelValues[Number(e.analog.slice(1))] = e.volts;
}

function interpKeyframes(spec, tMs) {
  if (typeof spec === 'number') return spec;
  if (!Array.isArray(spec) || !spec.length) return 500;
  if (tMs <= spec[0].t) return spec[0].cm;
  for (let i = 1; i < spec.length; i++) {
    const a = spec[i - 1], b = spec[i];
    if (tMs <= b.t) {
      const dt = b.t - a.t;
      return dt <= 0 ? b.cm : a.cm + ((tMs - a.t) / dt) * (b.cm - a.cm);
    }
  }
  return spec[spec.length - 1].cm;
}

function attachHcsr04(dev) {
  const [tp] = pinRef(dev.trig);
  const [ep, eb] = pinRef(dev.echo);
  const keyframes = Array.isArray(dev.distance) ? [...dev.distance].sort((a, b) => a.t - b.t) : dev.distance;
  const minTrigCycles = 10 * US_CYCLES;
  const delayCycles = Math.round(500 * US_CYCLES);
  let lastTrig = level(dev.trig);
  let trigRiseCycle = null;
  let busy = false;
  extPins.add(dev.echo);
  ports[ep].setPin(eb, false);

  ports[tp].addListener(() => {
    const v = level(dev.trig);
    if (v === lastTrig) return;
    lastTrig = v;
    if (v === 1) {
      if (!busy) trigRiseCycle = cpu.cycles;
    } else if (!busy && trigRiseCycle !== null && cpu.cycles - trigRiseCycle >= minTrigCycles) {
      trigRiseCycle = null;
      busy = true;
      cpu.addClockEvent(() => {
        const cm = interpKeyframes(keyframes, ms());
        const pulseUs = cm > 400 ? 38000 : Math.max(0, cm) * 58.0;
        const pulseCycles = Math.max(1, Math.round(pulseUs * US_CYCLES));
        ports[ep].setPin(eb, true);
        recordEdge(dev.echo, 1);
        cpu.addClockEvent(() => {
          ports[ep].setPin(eb, false);
          recordEdge(dev.echo, 0);
          busy = false;
        }, pulseCycles);
      }, delayCycles);
    } else {
      trigRiseCycle = null;
    }
  });
}

let lcdLog = null;

function attachLcdI2c(dev) {
  const addr = dev.addr === undefined ? 0x27 : typeof dev.addr === 'string' ? parseInt(dev.addr, 0) : Number(dev.addr);
  if (twiSlaves.has(addr)) throw new Error(`Duplicate I2C slave at 0x${addr.toString(16)}`);

  const ddram = new Array(128).fill(' ');
  let ac = 0, entryInc = 1, entryShift = false, displayShift = 0, inCgram = false;
  let fourBit = false, highNibble = null, prevEn = 0, lastByte = 0xff;

  const snapLines = () => [0x00, 0x40].map((base) => {
    let s = '';
    for (let i = 0; i < 16; i++) s += ddram[base + ((i + displayShift) % 40)];
    return s;
  });
  lcdLog = [{ t: 0, lines: snapLines() }];
  const recordLcd = () => {
    const lines = snapLines();
    const prev = lcdLog[lcdLog.length - 1].lines;
    if (lines[0] !== prev[0] || lines[1] !== prev[1]) lcdLog.push({ t: ms(), lines });
  };
  const stepAc = (dir) => {
    if (dir > 0) ac = ac === 0x27 ? 0x40 : ac === 0x67 ? 0x00 : (ac + 1) & 0x7f;
    else ac = ac === 0x00 ? 0x67 : ac === 0x40 ? 0x27 : (ac - 1) & 0x7f;
  };
  const execByte = (byte, rs) => {
    if (rs) {
      if (!inCgram) {
        ddram[ac] = byte >= 0x20 && byte <= 0x7e ? String.fromCharCode(byte) : ' ';
        if (entryShift) displayShift = (displayShift + entryInc + 40) % 40;
        stepAc(entryInc);
        recordLcd();
      }
      return;
    }
    if (byte === 0x01) { ddram.fill(' '); ac = 0; displayShift = 0; inCgram = false; recordLcd(); }
    else if ((byte & 0xfe) === 0x02) { ac = 0; displayShift = 0; inCgram = false; recordLcd(); }
    else if ((byte & 0xfc) === 0x04) { entryInc = byte & 0x02 ? 1 : -1; entryShift = !!(byte & 0x01); }
    else if ((byte & 0xf0) === 0x10) {
      if (byte & 0x08) displayShift = (displayShift + (byte & 0x04 ? -1 : 1) + 40) % 40;
      else stepAc(byte & 0x04 ? 1 : -1);
      recordLcd();
    } else if ((byte & 0xe0) === 0x20) { inCgram = false; fourBit = !(byte & 0x10); highNibble = null; }
    else if ((byte & 0xc0) === 0x40) { inCgram = true; }
    else if (byte & 0x80) { inCgram = false; ac = byte & 0x7f; }
  };

  twiSlaves.set(addr, {
    read: () => lastByte,
    write: (val) => {
      lastByte = val;
      const en = (val >> 2) & 1, rw = (val >> 1) & 1, rs = val & 1, nib = (val >> 4) & 0x0f;
      if (prevEn === 1 && en === 0 && rw === 0) {
        if (!fourBit) execByte(nib << 4, rs);
        else if (highNibble === null) highNibble = nib;
        else { const b = (highNibble << 4) | nib; highNibble = null; execByte(b, rs); }
      }
      prevEn = en;
    },
  });
}

const KEYPAD_KEYS = '123A456B789C*0#D';

function attachKeypad4x4(dev) {
  const rows = dev.rows ?? ['D9', 'D8', 'D7', 'D6'];
  const cols = dev.cols ?? ['D5', 'D4', 'D3', 'D2'];
  if (rows.length !== 4 || cols.length !== 4) throw new Error('keypad4x4 requires 4 rows and 4 cols');
  const rowPins = rows.map(pinRef), colPins = cols.map(pinRef);
  // A real keypad is a passive switch matrix: either side may be driven LOW while the other side
  // is read with pull-ups (the minimal scan drives rows; the Keypad library drives columns).
  [...rows, ...cols].forEach((n) => extPins.add(n));
  const held = Array.from({ length: 4 }, () => [0, 0, 0, 0]);
  const isLow = ([p, b]) => ports[p].pinState(b) === PinState.Low;
  const isInput = ([p, b]) => { const s = ports[p].pinState(b); return s === PinState.Input || s === PinState.InputPullUp; };

  const update = () => {
    const sides = [
      { names: rows, pins: rowPins, other: colPins, key: (i, j) => held[i][j] },
      { names: cols, pins: colPins, other: rowPins, key: (i, j) => held[j][i] },
    ];
    for (const { names, pins, other, key } of sides) {
      for (let i = 0; i < 4; i++) {
        const pin = pins[i];
        let val;
        if (isInput(pin)) {
          let pulledLow = false;
          for (let j = 0; j < 4; j++) if (key(i, j) > 0 && isLow(other[j])) { pulledLow = true; break; }
          val = pulledLow ? 0 : ports[pin[0]].pinState(pin[1]) === PinState.InputPullUp ? 1 : 0;
          ports[pin[0]].setPin(pin[1], !!val);
        } else {
          val = level(names[i]);
        }
        recordEdge(names[i], val);
      }
    }
  };

  for (const p of new Set([...rowPins, ...colPins].map(([pn]) => pn))) ports[p].addListener(update);
  update();

  for (const ev of dev.keys ?? []) {
    const idx = KEYPAD_KEYS.indexOf(ev.key);
    if (idx < 0) throw new Error(`Unknown keypad key: ${ev.key}`);
    const r = Math.floor(idx / 4), c = idx % 4;
    const durCycles = Math.max(1, Math.round((ev.ms ?? 100) * 1000 * US_CYCLES));
    const press = () => { held[r][c]++; update(); cpu.addClockEvent(() => { held[r][c]--; update(); }, durCycles); };
    if ((ev.t ?? 0) <= 0) press();
    else cpu.addClockEvent(press, Math.round(ev.t * 1000 * US_CYCLES));
  }
}

for (const dev of scenario.devices ?? []) {
  if (dev.type === 'hcsr04') attachHcsr04(dev);
  else if (dev.type === 'lcd_i2c') attachLcdI2c(dev);
  else if (dev.type === 'keypad4x4') attachKeypad4x4(dev);
  else throw new Error(`Unknown device type: ${dev.type}`);
}

// ---- run -----------------------------------------------------------------------------------
const endCycles = (totalMs / 1000) * HZ;
const t0 = Date.now();
while (cpu.cycles < endCycles) {
  while (nextIn < inputs.length && ms() >= inputs[nextIn].t) applyInput(inputs[nextIn++]);
  const stop = Math.min(endCycles, nextIn < inputs.length ? (inputs[nextIn].t / 1000) * HZ : endCycles);
  for (let i = 0; i < 1000 && cpu.cycles < stop; i++) { avrInstruction(cpu); cpu.tick(); }
}
const wall = (Date.now() - t0) / 1000;

// ---- analysis helpers ----------------------------------------------------------------------
function levelAt(n, t) { pinRef(n); let v = 0; for (const [tt, vv] of edges[n]) { if (tt > t) break; v = vv; } return v; }
function duty(n, a, b) {
  pinRef(n);
  let hi = 0, v = levelAt(n, a), t = a;
  for (const [tt, vv] of edges[n]) { if (tt <= a) continue; if (tt >= b) break; if (v) hi += tt - t; t = tt; v = vv; }
  if (v) hi += b - t; return hi / (b - a);
}
function toggles(n, a, b) { pinRef(n); return edges[n].filter(([t]) => t > a && t <= b).length; }
function highPulses(n, a, b) {
  pinRef(n);
  const out = [];
  let start = null;
  for (const [t, v] of edges[n]) {
    if (v === 1) start = t >= a && t <= b ? t : null;
    else if (start !== null) { if (t <= b) out.push((t - start) * 1000); start = null; }
  }
  return out;
}
function median(arr) {
  if (!arr.length) return null;
  const s = [...arr].sort((a, b) => a - b);
  const m = s.length >> 1;
  return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2;
}
function freqHz(n, a, b) {
  pinRef(n);
  const rises = edges[n].filter(([t, v]) => v === 1 && t >= a && t <= b).map(([t]) => t);
  if (rises.length < 2) return 0;
  const dt = rises[rises.length - 1] - rises[0];
  return dt > 0 ? ((rises.length - 1) * 1000) / dt : 0;
}
function lcdLinesAt(tMs) {
  let snap = lcdLog[0].lines;
  for (const s of lcdLog) { if (s.t > tMs) break; snap = s.lines; }
  return snap;
}

// ---- report --------------------------------------------------------------------------------
const results = [];
for (const c of scenario.checks ?? []) {
  let ok = false, got;
  if (c.serialIncludes !== undefined) { ok = serial.includes(c.serialIncludes); got = ok ? 'found' : 'missing'; }
  else if (c.lcdAt !== undefined) {
    const line = c.line ?? 0;
    got = lcdLog ? lcdLinesAt(c.lcdAt)[line]?.trim() ?? null : null;
    ok = got === c.text;
  } else if (c.lcdIncludes !== undefined) {
    ok = !!lcdLog && lcdLog.some((s) => s.lines[0].includes(c.lcdIncludes) || s.lines[1].includes(c.lcdIncludes));
    got = ok ? 'found' : 'missing';
  } else if (c.is !== undefined) { got = levelAt(c.pin, c.at); ok = got === c.is; }
  else if (c.duty !== undefined) { got = +duty(c.pin, c.from, c.to).toFixed(3); ok = Math.abs(got - c.duty) <= (c.tol ?? 0.05); }
  else if (c.toggles !== undefined) { got = toggles(c.pin, c.from, c.to); ok = Math.abs(got - c.toggles) <= (c.tol ?? 0); }
  else if (c.servoUs !== undefined) {
    const med = median(highPulses(c.pin, c.from, c.to));
    got = med === null ? null : +med.toFixed(1);
    ok = got !== null && Math.abs(got - c.servoUs) <= (c.tol ?? 30);
  } else if (c.servoAngle !== undefined) {
    const med = median(highPulses(c.pin, c.from, c.to));
    got = med === null ? null : +(((med - SERVO_MIN_US) * 180) / (SERVO_MAX_US - SERVO_MIN_US)).toFixed(1);
    ok = got !== null && Math.abs(got - c.servoAngle) <= (c.tol ?? 4);
  } else if (c.pulseCount !== undefined) {
    got = highPulses(c.pin, c.from, c.to).length;
    ok = Math.abs(got - c.pulseCount) <= (c.tol ?? 0);
  } else if (c.freqHz !== undefined) {
    got = +freqHz(c.pin, c.from, c.to).toFixed(2);
    ok = Math.abs(got - c.freqHz) <= (c.tol ?? 5);
  } else {
    throw new Error(`Unknown check: ${JSON.stringify(c)}`);
  }
  results.push({ ...c, got, ok });
}
const active = names.filter((n) => edges[n].length);
console.log(`\n  SIMULATED (avr8js, ATmega328P @16 MHz) ${path.basename(sketchDir)}: ${totalMs} ms in ${wall.toFixed(1)} s wall`);
for (const n of active) {
  const e = edges[n];
  const d = duty(n, 0, totalMs);
  console.log(`    ${n.padEnd(4)} ${String(e.length).padStart(6)} edges   duty ${(d * 100).toFixed(1)}%   first ${e.slice(0, 4).map(([t, v]) => `${v}@${t.toFixed(0)}`).join(' ')}`);
}
if (serial) console.log('    serial: ' + JSON.stringify(serial.length > 400 ? serial.slice(0, 400) + '...' : serial));
if (lcdLog) {
  const finalLines = lcdLog[lcdLog.length - 1].lines;
  console.log(`    lcd[0]: ${JSON.stringify(finalLines[0].trimEnd())}`);
  console.log(`    lcd[1]: ${JSON.stringify(finalLines[1].trimEnd())}`);
}
for (const r of results) console.log(`    ${r.ok ? 'PASS' : 'FAIL'}  ${JSON.stringify(r)}`);
if (opt('--json')) fs.writeFileSync(opt('--json'), JSON.stringify({ totalMs, serial, edges, ...(lcdLog ? { lcdLog } : {}), results }, null, 1));
process.exit(results.every((r) => r.ok) ? 0 : 1);
