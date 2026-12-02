/**
 * Ep13 s17 - "Sometimes it doesn't answer at all. Then the value is not a
 * number, and isnan checks exactly that. We show no answer, instead of a wrong
 * temperature."
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {CodePanel, exact, popIn, until} from '../lib/ep10';
import {OledBox, pick, timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('code_isnan');
const IF = 'if (isnan(t) || isnan(h)) {';
const CODE = `${IF}\n  Serial.println("DHT11 did not answer");\n  temperature = NAN;\n}`;

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const code = new CodePanel({x: -420, y: 20, size: 40, code: CODE});
  view.add(code.node());
  const h1 = new Headline('No answer = *NAN*', {accent: C.red});
  view.add(h1.node());

  const nan = createRef<Rect>();
  const wrong = createRef<Node>();
  const strike = createRef<Line>();
  const oled = createRef<Node>();
  const o1 = createRef<Txt>();
  view.add(
    <Rect ref={nan} x={560} y={-150} width={280} height={120} radius={24} fill={'rgba(255,93,108,0.16)'} stroke={C.red} lineWidth={5} opacity={0} scale={0.4}>
      <Txt text={'NAN'} fontFamily={FONT.code} fontWeight={900} fontSize={80} fill={C.red} />
    </Rect>,
  );
  view.add(
    <Node ref={wrong} x={560} y={-10} opacity={0}>
      <Txt text={'-999 °C'} fontFamily={FONT.code} fontWeight={800} fontSize={64} fill={C.dim} />
      <Line ref={strike} points={[[-140, 0], [140, 0]]} stroke={C.red} lineWidth={10} end={0} />
    </Node>,
  );
  view.add(<OledBox refNode={oled} x={560} y={150} w={380} h={140} lines={[o1]} texts={['no answer']} size={54} />);
  oled().opacity(0);
  oled().scale(0.5);

  yield* delay(0.1, h1.in());
  yield* code.panel().opacity(1, 0.25);
  yield* until(Math.max(useTime(), T.word('number', 3.5) - 0.3));
  yield* all(popIn(nan(), 0.3), h1.pulse());
  yield* until(Math.max(useTime(), T.word('isnan', 6.2, undefined, 0) - 0.1));
  yield* pick(code.code(), IF, 0.25);
  yield* until(Math.max(useTime(), T.word('show', 8.5) - 0.1));
  yield* all(popIn(oled(), 0.35), pick(code.code(), '"DHT11 did not answer"', 0.25));
  yield* until(Math.max(useTime(), T.word('wrong', 10.5) - 0.2));
  yield* wrong().opacity(1, 0.2);
  yield* strike().end(1, 0.35);
  yield* all(o1().fill(C.teal, 0.3), pick(code.code(), 'temperature = NAN;', 0.25));
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
