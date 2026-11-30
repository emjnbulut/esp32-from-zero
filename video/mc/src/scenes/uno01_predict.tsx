/**
 * Uno Ep1 s26 - before we upload: what do you think the LED will do?
 * (pad 3 s: countdown ring)
 */
import {makeScene2D, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutSine, loop} from '@motion-canvas/core';
import {
  addUnoBackdrop, BoardIcon, Countdown, exact, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {head: 'What will the *LED* do?'};
const T = timingUno('predict');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const board = new BoardIcon({x: -190, y: 60, scale: 2.0});
  const q = createRef<Txt>();
  const ring = new Countdown({x: 680, y: 60, r: 90});
  view.add(board.node());
  view.add(<Txt ref={q} x={50} y={-190} text={'?'} fontFamily={FONT.ui} fontWeight={900} fontSize={190} fill={UT.copperLight} opacity={0} />);
  view.add(ring.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  board.root().opacity(0);
  yield* all(board.root().opacity(1, 0.4), h1.in());
  yield* atWord(T, 'what', 1.8, 0.3);
  yield* q().opacity(1, 0.3);
  // the "?" bobs above the little LED
  yield loop(Infinity, () => q().y(-205, 0.5, easeInOutSine).to(-175, 0.5, easeInOutSine));
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
