/**
 * Uno Ep1 s22 - File > Examples > 01.Basics > Blink, then the Blink code
 * appears in the editor. "Arduino calls a program a sketch."
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all, createRef, delay} from '@motion-canvas/core';
import {
  addUnoBackdrop, Chip, Cursor, DropList, exact, IdeWindow, popIn, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {BLINK} from '../lib/unoSketches';

export const TXT = {
  file: ['New Sketch', 'Open...', 'Open Recent', 'Sketchbook', 'Examples', 'Close', 'Save', 'Save As...'],
  examples: ['01.Basics', '02.Digital', '03.Analog', '04.Communication', '05.Control', '06.Sensors', '07.Display', '08.Strings', '09.USB', '10.StarterKit_BasicKit'],
  basics: ['AnalogReadSerial', 'BareMinimum', 'Blink', 'DigitalReadSerial', 'Fade', 'ReadAnalogVoltage'],
  sketch: 'SKETCH = PROGRAM',
};
const T = timingUno('open_blink');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 28, status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const p = ide.pos;
  const file = new DropList({x: -850, y: p.menuBottom, w: 300, rows: TXT.file.map((l, i) => ({label: l, more: i === 2 || i === 3 || i === 4}))});
  const ex = new DropList({x: -550, y: p.menuBottom + file.ys[4], w: 390, rows: TXT.examples.map(l => ({label: l, more: true}))});
  const ba = new DropList({x: -160, y: p.menuBottom + file.ys[4] + ex.ys[0], w: 360, rows: TXT.basics.map(l => ({label: l}))});
  view.add(file.node());
  view.add(ex.node());
  view.add(ba.node());
  const tag = createRef<any>();
  view.add(<Chip refNode={tag} text={TXT.sketch} color={UT.copperLight} solid size={40} x={470} y={-130} hidden />);
  const cursor = new Cursor({x: 200, y: 200});
  view.add(cursor.node());

  yield* windowIn(ide);
  yield* atWord(T, 'In', 2.3, 0.0);
  yield* cursor.show();
  const m = p.menu('File');
  yield* cursor.to([m[0] + 10, m[1] + 6], 0.9);
  yield* atWord(T, 'File', 3.9, 0.3);
  yield* all(cursor.click(), ide.hoverMenu('File'));
  yield* file.open(0.2);
  yield* atWord(T, 'Examples', 4.6, 0.45);
  const fe = file.rowLeft(4);
  yield* all(cursor.to([fe[0] + 60, fe[1] + 4], 0.55), file.hover(4));
  yield* ex.open(0.2);
  yield* atWord(T, 'Basics', 5.4, 0.45);
  const ee = ex.rowLeft(0);
  yield* all(cursor.to([ee[0] + 60, ee[1] + 4], 0.55), ex.hover(0));
  yield* ba.open(0.2);
  yield* atWord(T, 'Blink', 6.2, 0.45);
  const be = ba.rowLeft(2);
  yield* all(cursor.to([be[0] + 60, be[1] + 4], 0.55), ba.hover(2));
  yield* atWord(T, 'Blink', 6.2, -0.1);
  yield* cursor.click();
  yield* all(file.close(0.2), ex.close(0.2), ba.close(0.2), ide.hoverMenu('File', false), cursor.root().opacity(0, 0.3));
  ide.setTitle('Blink');
  yield* ide.morphCode(BLINK, 1.0);
  yield* atWord(T, 'program', 8.3, 0.1, 1);
  yield* popIn(tag(), 0.4);
  yield* until(DUR);
}));
