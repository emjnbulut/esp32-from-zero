/**
 * Ep13 s15 - "Then the three lines that matter: read temperature, read
 * humidity, and print them."
 */
import {makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {CodePanel, exact, popIn, until} from '../lib/ep10';
import {pick, timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('code_read');
const L1 = 'float t = dht.readTemperature();';
const L2 = 'float h = dht.readHumidity();';
const L3 = 'Serial.print(t, 1);';
const L4 = 'Serial.print(h, 0);';
const CODE = [L1, L2, L3, L4].join('\n');

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const code = new CodePanel({x: -370, y: 30, size: 56, code: CODE});
  view.add(code.node());
  const h1 = new Headline('Three lines that *matter*', {accent: C.teal});
  view.add(h1.node());

  const tBox = createRef<Rect>();
  const hBox = createRef<Rect>();
  const mon = createRef<Rect>();
  const m1 = createRef<Txt>();
  const m2 = createRef<Txt>();
  const badge = (r: typeof tBox, y: number, big: string, small: string, col: string) => (
    <Rect ref={r} x={615} y={y} width={540} height={190} radius={30} fill={'rgba(13,22,40,0.95)'} stroke={col} lineWidth={4} opacity={0} scale={0.5}>
      <Txt y={-16} text={big} fontFamily={FONT.code} fontWeight={800} fontSize={96} fill={col} />
      <Txt y={62} text={small} fontFamily={FONT.ui} fontWeight={700} fontSize={38} fill={C.dim} />
    </Rect>
  );
  view.add(badge(tBox, -150, '23.0 °C', 'temperature', C.amber));
  view.add(badge(hBox, 70, '45 %', 'humidity', C.teal));
  view.add(
    <Rect ref={mon} x={615} y={265} width={540} height={130} radius={18} fill={'#05070c'} stroke={C.metal} lineWidth={3} opacity={0} scale={0.5} layout direction="column" alignItems="center" justifyContent="center">
      <Txt ref={m1} text={'23.0 C   45 %'} fontFamily={FONT.code} fontWeight={700} fontSize={52} fill={C.oledOn} />
      <Txt text={'Serial Monitor'} fontFamily={FONT.ui} fontWeight={700} fontSize={32} fill={C.dim} />
    </Rect>,
  );

  yield* delay(0.1, h1.in(0.05, 0.3));
  yield* code.panel().opacity(1, 0.25);
  yield* until(Math.max(useTime(), T.word('read', 0.9) - 0.1));
  yield* all(pick(code.code(), L1, 0.2), popIn(tBox(), 0.3));
  yield* until(Math.max(useTime(), T.word('humidity', 2.4) - 0.2));
  yield* all(pick(code.code(), L2, 0.2), popIn(hBox(), 0.3));
  yield* until(Math.max(useTime(), T.word('print', 4.2) - 0.2));
  yield* pick(code.code(), L3, 0.2);
  yield* all(popIn(mon(), 0.3), h1.pulse());
  yield* pick(code.code(), L4, 0.25);
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
