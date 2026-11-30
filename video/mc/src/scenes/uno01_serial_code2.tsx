/**
 * Uno Ep1 s36 - Serial.println sends one line of text; in loop we count the
 * seconds and send the number every time.
 */
import {makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, codeCam, focusLines, Chip, exact, IdeWindow, popIn, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {HELLOSERIAL} from '../lib/unoSketches';

export const TXT = {line: '1 LINE OF TEXT', count: 'COUNT + SEND', every: 'EVERY 1 s'};
const T = timingUno('serial_code2');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 26, code: HELLOSERIAL, sketch: 'HelloSerial', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const bPrint = ide.box(6, 'Serial.println');
  const bCount = ide.box(10, 'count = count + 1');
  const bDelay = ide.box(13, 'delay(1000)');
  const line = createRef<Rect>();
  const count = createRef<Rect>();
  const every = createRef<Rect>();
  view.add(<Chip refNode={line} text={TXT.line} color={UT.pcbLight} solid size={34} x={260} y={ide.lineY(6)} hidden />);
  view.add(<Chip refNode={count} text={TXT.count} color={UT.copperLight} solid size={34} x={260} y={ide.lineY(10)} hidden />);
  view.add(<Chip refNode={every} text={TXT.every} color={UT.ok} solid size={34} x={260} y={ide.lineY(13) + 18} hidden />);

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 6, 13, 1.5, 0.8));
  yield* until(0.55);
  yield* all(ide.hl(6), ide.showBox(bPrint()), popIn(line(), 0.35));
  yield* until(3.4);
  yield* all(ide.hl(10, 12), line().opacity(0, 0.25), bPrint().opacity(0, 0.25), ide.showBox(bCount()), popIn(count(), 0.35));
  yield* until(6.2);
  yield* all(ide.hl(10, 13), ide.showBox(bDelay()), popIn(every(), 0.35));
  yield* until(DUR);
}));
