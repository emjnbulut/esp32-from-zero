/**
 * Uno Ep1 s27 - click the check mark first (Verify: "Done compiling."), then
 * the arrow (Upload: "Uploading...", toast "Done uploading.").
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all, delay, useTime} from '@motion-canvas/core';
import {
  addUnoBackdrop, Callout, Cursor, exact, IdeWindow, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {BLINK} from '../lib/unoSketches';

export const TXT = {verify: 'VERIFY', upload: 'UPLOAD', compiled: 'Done compiling.', uploading: 'Uploading...'};
const T = timingUno('verify_upload');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 28, code: BLINK, sketch: 'Blink', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const p = ide.pos;
  const cV = new Callout({label: TXT.verify, at: [-520, -200], to: [p.verify[0] + 6, p.verify[1] + 30]});
  const cU = new Callout({label: TXT.upload, at: [-400, -200], to: [p.upload[0] + 4, p.upload[1] + 30]});
  view.add(cV.node());
  view.add(cU.node());
  const cursor = new Cursor({x: -300, y: -100});
  view.add(cursor.node());

  yield* windowIn(ide);
  yield* cursor.show();
  yield* all(cursor.to([p.verify[0] + 6, p.verify[1] + 8], 0.5), ide.codeNode().opacity(0.3, 0.4));
  // "Click the check mark first."
  yield* atWord(T, 'first', 0.8, 0.0);
  yield* all(cursor.click(), ide.pulse(ide.verify()), cV.in());
  // "That's Verify: it checks your code and translates it for the board."
  yield* ide.runProgress(1.3);
  yield* atWord(T, 'Verify', 2.2, 0.0);
  yield* ide.setConsole(TXT.compiled, UT.ok);
  // "Then click the arrow: Upload."
  yield* atWord(T, 'Then', 5.9, 0.0);
  yield* all(cV.out(), cursor.to([p.upload[0] + 4, p.upload[1] + 8], 0.9));
  yield* atWord(T, 'arrow', 7.3, 0.1);
  yield* all(cursor.click(), ide.pulse(ide.upload()), cU.in());
  yield* ide.setConsole(TXT.uploading, '#d6dce8');
  yield* ide.runProgress(Math.max(0.8, DUR - 0.8 - useTime()));
  yield* all(ide.showToast(), cU.out(), ide.codeNode().opacity(1, 0.4), cursor.root().opacity(0, 0.3));
  yield* until(DUR);
}));
