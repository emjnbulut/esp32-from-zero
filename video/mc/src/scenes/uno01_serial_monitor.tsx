/**
 * Uno Ep1 s37 - Serial Monitor button (top right); the bottom panel becomes the
 * monitor; set the speed to 9600 baud, the same number as in the code.
 */
import {makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, atWord, Callout, Chip, Cursor, exact, IdeWindow, popIn, SeriesTheme as UT, timingUno, unoDrift, until, windowIn,
} from '../lib/uno';
import {HELLOSERIAL} from '../lib/unoSketches';

export const TXT = {button: 'SERIAL MONITOR', baud: '9600 baud', same: 'SAME NUMBER'};
const T = timingUno('serial_monitor');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 26, code: HELLOSERIAL, sketch: 'HelloSerial', status: 'Arduino Uno on COM3', baud: TXT.baud});
  view.add(ide.node());
  const p = ide.pos;
  const call = new Callout({label: TXT.button, at: [540, -205], to: [p.serial[0] - 6, p.serial[1] + 32], size: 44});
  view.add(call.node());
  const bNum = ide.box(5, '9600', UT.copperLight);
  const same = createRef<Rect>();
  view.add(<Chip refNode={same} text={TXT.same} color={UT.copperLight} solid size={36} x={440} y={90} hidden />);
  const cursor = new Cursor({x: 300, y: -100});
  view.add(cursor.node());

  yield* windowIn(ide);
  // "Upload it, then click the Serial Monitor button at the top right."
  yield* atWord(T, 'Serial', 1.6, 0.5);
  yield* all(call.in(), cursor.show());
  yield* cursor.to([p.serial[0] - 4, p.serial[1] + 6], 0.7);
  yield* all(cursor.click(), ide.pulse(ide.serialBtn()));
  yield* all(call.out(), ide.openMonitor(0.35));
  // "At the bottom, set the speed to nine thousand six hundred" - it already shows 9600 baud (IDE 2 default)
  yield* atWord(T, 'bottom', 4.7, 0.2);
  yield* cursor.to([p.baud[0] + 20, p.baud[1] + 4], 0.8);
  yield* atWord(T, 'speed', 6.0, 0.1);
  yield* all(ide.pulse(ide.baudBox(), 1.12), ide.baudBox().stroke(UT.copperLight, 0.3), ide.baudBox().lineWidth(4, 0.3), cursor.root().opacity(0, 0.4));
  // "the same number as in the code"
  yield* atWord(T, 'same', 9.0, 0.1);
  yield* all(ide.hl(5, 5, 0.3, false), ide.showBox(bNum()), popIn(same(), 0.4));
  yield* until(DUR);
}));
