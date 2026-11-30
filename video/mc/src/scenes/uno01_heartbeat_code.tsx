/**
 * Uno Ep1 s30 - make it yours by changing only numbers: the delay(1000) numbers
 * turn into MyPattern's 100 / 150 / 100 / 650.
 */
import {makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, codeCam, focusLines, Chip, exact, IdeWindow, popIn, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {BLINK, MYPATTERN} from '../lib/unoSketches';

export const TXT = {on1: 'ON 100 ms', off1: 'OFF 150 ms', on2: 'ON 100 ms', rest: 'REST 650 ms', title: 'MyPattern'};
const T = timingUno('heartbeat_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 24, code: BLINK, sketch: 'Blink', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const b1 = ide.box(8, '1000');
  const b2 = ide.box(10, '1000');
  const chips = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  const rows = [8, 10, 12, 14];
  const cols = [UT.ok, UT.dim, UT.ok, UT.copperLight];
  [TXT.on1, TXT.off1, TXT.on2, TXT.rest].forEach((t, i) => {
    view.add(<Chip refNode={chips[i]} text={t} color={cols[i]} solid size={30} x={140} y={ide.lineY(8) + i * 62} hidden />);
  });

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 6, 11, 1.8, 0.8));
  yield* atWord(T, 'yours', 1.2, 0.0);
  yield* all(ide.showBox(b1()), ide.showBox(b2()));
  yield* atWord(T, 'changing', 2.3, 0.0);
  yield* all(b1().opacity(0, 0.2), b2().opacity(0, 0.2));
  ide.setTitle(TXT.title);
  yield* all(ide.morphCode(MYPATTERN, 1.5), focusLines(cam, ide, 7, 15, 1.8, 1.2));
  // the four numbers, one by one
  const nums = ['100', '150', '100', '650'];
  const t = [4.25, 6.65, 8.65, 10.75]; // on 100 / off 150 / on 100 / rest 650 (spoken times)
  for (let i = 0; i < 4; i++) {
    yield* until(t[i]);
    const bx = ide.box(rows[i], `delay(${nums[i]})`);
    yield* all(ide.hl(rows[i], rows[i], 0.2, false), ide.showBox(bx()), popIn(chips[i](), 0.35));
  }
  yield* until(DUR);
}));
