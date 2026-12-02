/**
 * Ep13 s16 - "One rule: the DHT eleven is a slow talker. It can only answer
 * about once every two seconds, so a millis timer asks it every two seconds,
 * not faster."
 */
import {Circle, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, createSignal, delay, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {CodePanel, exact, Pill, popIn, until} from '../lib/ep10';
import {pick, timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('code_timer');
const IF = 'if (now - lastRead >= READ_EVERY_MS) {';
const CODE = `unsigned long now = millis();\n${IF}\n  lastRead = now;\n  readSensor();\n}`;

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const code = new CodePanel({x: -340, y: 0, size: 52, code: CODE});
  view.add(code.node());
  const h1 = new Headline('A *slow* talker', {accent: C.amber});
  view.add(h1.node());

  const prog = createSignal(0); // 0..1 ring fill
  const secs = createSignal(0);
  const ring = createRef<Node>();
  const bubble = createRef<Rect>();
  const pill = createRef<Rect>();
  view.add(
    <Node ref={ring} x={640} y={10} opacity={0}>
      <Circle size={440} stroke={C.line} lineWidth={30} />
      <Circle size={440} stroke={C.amber} lineWidth={30} startAngle={-90} endAngle={() => -90 + 360 * prog()} lineCap={'round'} />
      <Txt y={-10} text={() => (prog() * 2).toFixed(1)} fontFamily={FONT.code} fontWeight={800} fontSize={120} fill={C.text} />
      <Txt y={90} text={'seconds'} fontFamily={FONT.ui} fontWeight={700} fontSize={42} fill={C.dim} />
      <Rect ref={bubble} y={-290} layout padding={[6, 22]} radius={26} fill={C.teal} opacity={0} scale={0.4}>
        <Txt text={'ask!'} fontFamily={FONT.ui} fontWeight={900} fontSize={60} fill={C.bg} />
      </Rect>
    </Node>,
  );
  view.add(<Pill refNode={pill} text={'slow talker: once every 2 s'} color={C.amber} x={-260} y={345} size={54} />);

  yield* delay(0.1, h1.in());
  yield* code.panel().opacity(1, 0.25);
  yield* until(Math.max(useTime(), T.word('slow', 1.2) - 0.1));
  yield* all(ring().opacity(1, 0.3), popIn(pill(), 0.35));
  // the ring fills in 2 s, then the bubble asks the sensor
  yield* until(Math.max(useTime(), T.word('answer', 2.8) - 0.2));
  yield pick(code.code(), IF, 0.25);
  function* cycle() {
    prog(0);
    yield* prog(1, 2, linear);
    yield* all(popIn(bubble(), 0.2), ring().scale(1.06, 0.1).to(1, 0.2));
    yield delay(0.5, bubble().opacity(0, 0.25));
  }
  const tMillis = T.word('millis', 7);
  yield delay(Math.max(0, tMillis - 0.1 - useTime()), pick(code.code(), 'now = millis()', 0.25));
  yield delay(Math.max(0, T.word('asks', 9) - 0.1 - useTime()), pick(code.code(), 'readSensor();', 0.25));
  while (useTime() + 2.6 <= T.total) yield* cycle();
  yield* pick(code.code(), IF, 0.25);
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
