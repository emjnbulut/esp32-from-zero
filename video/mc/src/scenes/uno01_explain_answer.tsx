/**
 * Uno Ep1 s34 - because after HIGH comes delay(1000), and during that second
 * nothing else runs.
 */
import {makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, Chip, exact, lit, popIn, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {MiniCode} from '../lib/unoCards';

export const TXT = {head: 'Because of *delay*', high: 'HIGH = LED ON', wait: '1000 ms = 1 s', idle: 'NOTHING ELSE RUNS'};
const T = timingUno('explain_answer');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const code = new MiniCode({y: -40, size: 58});
  const high = createRef<Rect>();
  const wait = createRef<Rect>();
  const idle = createRef<Rect>();
  view.add(code.node());
  view.add(<Chip refNode={high} text={TXT.high} color={UT.ok} solid size={40} x={-330} y={150} hidden />);
  view.add(<Chip refNode={wait} text={TXT.wait} color={UT.copperLight} solid size={40} x={330} y={150} hidden />);
  view.add(<Chip refNode={idle} text={TXT.idle} color={UT.pcbLight} solid size={46} x={0} y={265} hidden />);
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* all(h1.in(), popIn(code.panel(), 0.45));
  yield* until(1.0);
  yield* all(code.code().selection(code.code().findFirstRange('HIGH'), 0.3), popIn(high(), 0.35));
  yield* until(2.2);
  yield* all(code.code().selection(code.code().findFirstRange(lit('delay(1000)')), 0.3), popIn(wait(), 0.35));
  yield* until(4.65);
  yield* popIn(idle(), 0.4);
  yield* until(DUR);
}));
