/**
 * Uno Ep1 s31 - add them up: 100 + 150 + 100 + 650 = 1000 ms, exactly one
 * second. What will it look like? (pad 3 s: countdown ring)
 */
import {makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeOutBack, linear} from '@motion-canvas/core';
import {
  addUnoBackdrop, Countdown, exact, popIn, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {head: 'Add them *up*', ms: 'ms', total: '= 1000 ms', one: '= 1 second', names: ['ON', 'OFF', 'ON', 'REST']};
const T = timingUno('predict2');
const DUR = T.total;
const VALUES = [100, 150, 100, 650];
const COLORS = [UT.ok, UT.dim, UT.ok, UT.copperLight];
const BAR = 1500;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const segs = VALUES.map(() => createRef<Rect>());
  const nums = VALUES.map(() => createRef<Txt>());
  const names = VALUES.map(() => createRef<Txt>());
  const eq = createRef<Txt>();
  const total = createRef<Txt>();
  const ring = new Countdown({x: 0, y: 310, r: 66});
  let x0 = -BAR / 2;
  const cx: number[] = [];
  const widths = VALUES.map(v => (v / 1000) * BAR);
  widths.forEach(w => {
    cx.push(x0 + w / 2);
    x0 += w;
  });
  view.add(<Rect x={0} y={-110} width={BAR + 12} height={130} radius={16} fill={'#12171f'} stroke={UT.line} lineWidth={4} />);
  VALUES.forEach((v, i) => {
    view.add(<Rect ref={segs[i]} x={cx[i] - widths[i] / 2} y={-110} offsetX={-1} width={0} height={112} radius={10} fill={COLORS[i]} />);
    view.add(<Txt ref={nums[i]} x={cx[i]} y={-200} text={String(v)} fontFamily={FONT.code} fontWeight={800} fontSize={48} fill={COLORS[i]} opacity={0} />);
    view.add(<Txt ref={names[i]} x={cx[i]} y={-20} text={TXT.names[i]} fontFamily={FONT.ui} fontWeight={800} fontSize={34} fill={COLORS[i]} opacity={0} />);
  });
  view.add(<Txt ref={eq} y={85} text={'100 + 150 + 100 + 650'} fontFamily={FONT.code} fontWeight={800} fontSize={64} fill={UT.text} opacity={0} />);
  view.add(<Txt ref={total} y={170} text={`${TXT.total}  ${TXT.one}`} fontFamily={FONT.ui} fontWeight={900} fontSize={64} fill={UT.copperLight} opacity={0} />);
  view.add(ring.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  const t = [0.6, 1.1, 1.6, 2.1]; // "exactly one second" is spoken at 0.9-2.1
  for (let i = 0; i < 4; i++) {
    yield* until(t[i]);
    yield* all(segs[i]().width(widths[i], 0.35, linear), nums[i]().opacity(1, 0.3), names[i]().opacity(1, 0.3));
  }
  yield* until(2.3);
  yield* eq().opacity(1, 0.3);
  yield* until(2.6);
  total().scale(0.8);
  yield* all(total().opacity(1, 0.3), total().scale(1, 0.4, easeOutBack));
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
