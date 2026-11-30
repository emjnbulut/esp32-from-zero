/**
 * Uno Ep1 s20 - quick question: green light on, but no port appears. What two
 * things would you try?  (pad 3 s: countdown ring)
 */
import {Circle, makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, easeOutBack} from '@motion-canvas/core';
import {
  addUnoBackdrop, Countdown, exact, PlugIcon, popIn, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {head: 'Light ON. *No* *port.*', on: 'ON', ask: '2 fixes?'};
const T = timingUno('quiz1');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const light = createRef<Rect>();
  const plug = createRef<Rect>();
  const ask = createRef<Txt>();
  const ring = new Countdown({x: 0, y: 270, r: 80});
  view.add(
    <Rect ref={light} x={-300} y={-150} width={340} height={260} radius={30} fill={UT.navy} stroke={UT.line} lineWidth={4} opacity={0} scale={0.6}>
      <Circle size={90} fill={UT.ok} shadowColor={UT.ok} shadowBlur={40} />
      <Txt y={100} text={TXT.on} fontFamily={FONT.code} fontWeight={800} fontSize={44} fill={UT.ok} />
    </Rect>,
  );
  view.add(
    <Rect ref={plug} x={300} y={-150} width={340} height={260} radius={30} fill={UT.navy} stroke={UT.bad} lineWidth={4} opacity={0} scale={0.6}>
      <PlugIcon size={1.5} cross color={UT.text} />
    </Rect>,
  );
  view.add(<Txt ref={ask} y={60} text={TXT.ask} fontFamily={FONT.ui} fontWeight={900} fontSize={120} fill={UT.copperLight} opacity={0} />);
  view.add(ring.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  yield* atWord(T, 'green', 1.2, 0.3);
  yield* popIn(light(), 0.45);
  yield* atWord(T, 'no', 2.4, 0.3);
  yield* popIn(plug(), 0.45);
  yield* atWord(T, 'two', 4.9, 0.3);
  ask().scale(0.7);
  yield* all(ask().opacity(1, 0.3), ask().scale(1, 0.45, easeOutBack));
  yield* until(DUR - 3.2);
  yield* ring.run(3);
  yield* until(DUR);
}));
