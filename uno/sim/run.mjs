// Uno simulator harness: compile a sketch for arduino:avr:uno and run it in avr8js (ATmega328P, 16 MHz).
//
//   node uno/sim/run.mjs <sketchDir> [--ms 3000] [--scenario scenario.json] [--json out.json] [--no-compile]
//
// scenario.json (all optional):
//   { "ms": 3000,
//     "inputs": [ {"t": 500, "pin": "D2", "value": 0}, {"t": 800, "analog": "A0", "volts": 2.5} ],
//     "checks": [ {"at": 1500, "pin": "D13", "is": 1},
//                 {"from": 1000, "to": 2000, "pin": "D9", "duty": 0.5, "tol": 0.08},
//                 {"from": 0, "to": 3000, "pin": "D13", "toggles": 3, "tol": 1},
//                 {"serialIncludes": "Hello"} ] }
//
// Unconnected input pins read LOW unless the sketch enables INPUT_PULLUP (then HIGH) or a scenario drives them.
// Prints a human summary and exits 1 if any check fails. Nothing here is real hardware: label results "simulated".
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import {
  CPU, avrInstruction, AVRTimer, timer0Config, timer1Config, timer2Config, AVRIOPort, portBConfig, portCConfig,
  portDConfig, AVRUSART, usart0Config, AVRADC, adcConfig, AVREEPROM, EEPROMMemoryBackend, eepromConfig, PinState,
} from 'avr8js';

const HZ = 16e6;
const args = process.argv.slice(2);
const opt = (k, d) => (args.includes(k) ? args[args.indexOf(k) + 1] : d);
const sketchDir = path.resolve(args.find((a, i) => !a.startsWith('--') && !(i > 0 && args[i - 1].startsWith('--'))));
const scenario = opt('--scenario') ? JSON.parse(fs.readFileSync(opt('--scenario'), 'utf8')) : {};
const totalMs = Number(opt('--ms', scenario.ms ?? 3000));

// ---- compile -------------------------------------------------------------------------------
const buildDir = path.join(sketchDir, 'build-uno');
if (!args.includes('--no-compile')) {
  execFileSync('arduino-cli', ['compile', '--fqbn', 'arduino:avr:uno', '--output-dir', buildDir, sketchDir],
    { stdio: ['ignore', 'pipe', 'inherit'] });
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
let serial = '';
usart.onByteTransmit = (b) => { serial += String.fromCharCode(b); };

const PIN = {};
for (let i = 0; i < 8; i++) PIN['D' + i] = ['D', i];
for (let i = 8; i < 14; i++) PIN['D' + i] = ['B', i - 8];
for (let i = 0; i < 6; i++) PIN['A' + i] = ['C', i];
const names = Object.keys(PIN);
const ms = () => (cpu.cycles / HZ) * 1000;

// edge log: per pin, [timeMs, level]
const edges = Object.fromEntries(names.map((n) => [n, []]));
const level = (n) => { const [p, b] = PIN[n]; const s = ports[p].pinState(b); return s === PinState.High || s === PinState.InputPullUp ? 1 : 0; };
const last = Object.fromEntries(names.map((n) => [n, 0]));
for (const p of ['B', 'C', 'D']) ports[p].addListener(() => {
  for (const n of names) if (PIN[n][0] === p) { const v = level(n); if (v !== last[n]) { last[n] = v; edges[n].push([ms(), v]); } }
});

// ---- inputs --------------------------------------------------------------------------------
const inputs = [...(scenario.inputs ?? [])].sort((a, b) => a.t - b.t);
let nextIn = 0;
function applyInput(e) {
  if (e.pin) { const [p, b] = PIN[e.pin]; ports[p].setPin(b, !!e.value); }
  if (e.analog) adc.channelValues[Number(e.analog.slice(1))] = e.volts;
}

// ---- run -----------------------------------------------------------------------------------
const endCycles = (totalMs / 1000) * HZ;
const t0 = Date.now();
while (cpu.cycles < endCycles) {
  while (nextIn < inputs.length && ms() >= inputs[nextIn].t) applyInput(inputs[nextIn++]);
  for (let i = 0; i < 1000; i++) { avrInstruction(cpu); cpu.tick(); }
}
const wall = (Date.now() - t0) / 1000;

// ---- analysis helpers ----------------------------------------------------------------------
function levelAt(n, t) { let v = 0; for (const [tt, vv] of edges[n]) { if (tt > t) break; v = vv; } return v; }
function duty(n, a, b) {
  let hi = 0, v = levelAt(n, a), t = a;
  for (const [tt, vv] of edges[n]) { if (tt <= a) continue; if (tt >= b) break; if (v) hi += tt - t; t = tt; v = vv; }
  if (v) hi += b - t; return hi / (b - a);
}
function toggles(n, a, b) { return edges[n].filter(([t]) => t > a && t <= b).length; }

// ---- report --------------------------------------------------------------------------------
const results = [];
for (const c of scenario.checks ?? []) {
  let ok, got;
  if (c.serialIncludes !== undefined) { ok = serial.includes(c.serialIncludes); got = ok ? 'found' : 'missing'; }
  else if (c.is !== undefined) { got = levelAt(c.pin, c.at); ok = got === c.is; }
  else if (c.duty !== undefined) { got = +duty(c.pin, c.from, c.to).toFixed(3); ok = Math.abs(got - c.duty) <= (c.tol ?? 0.05); }
  else if (c.toggles !== undefined) { got = toggles(c.pin, c.from, c.to); ok = Math.abs(got - c.toggles) <= (c.tol ?? 0); }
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
for (const r of results) console.log(`    ${r.ok ? 'PASS' : 'FAIL'}  ${JSON.stringify(r)}`);
if (opt('--json')) fs.writeFileSync(opt('--json'), JSON.stringify({ totalMs, serial, edges, results }, null, 1));
process.exit(results.every((r) => r.ok) ? 0 : 1);
