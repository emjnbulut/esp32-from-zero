/**
 * Uno Ep1 s33 - say it in your own words: in the first sketch, why does the
 * LED stay on for a whole second? (pad 3 s: countdown ring)
 */
import {makeScene2D, Txt} from '@motion-canvas/2d';
import {all, createRef, easeOutBack} from '@motion-canvas/core';
import {
  addUnoBackdrop, Countdown, exact, popIn, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {MiniCode} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: 'Say it in *your* *words*', q: 'Why is the LED ON for a whole second?'};
const T = timingUno('explain');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const code = new MiniCode({y: 30, size: 58});
  const q = createRef<Txt>();
  const ring = new Countdown({x: 0, y: 290, r: 66});
  view.add(<Txt ref={q} y={-230} text={TXT.q} fontFamily={FONT.ui} fontWeight={800} fontSize={64} fill={UT.copperLight} opacity={0} />);
  view.add(code.node());
  view.add(ring.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  yield* until(2.6);
  yield* popIn(code.panel(), 0.45);
  yield* until(3.7);
  q().scale(0.8);
  yield* all(q().opacity(1, 0.3), q().scale(1, 0.4, easeOutBack));
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
