/**
 * Ep13 s21 - "One extra line in the page makes it reload itself every five
 * seconds, so you never tap refresh."
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, createSignal, delay, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {CodePanel, exact, popIn, until} from '../lib/ep10';
import {timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('code_refresh');
const LINE = `"<meta http-equiv='refresh' content='5'>"`;

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const code = new CodePanel({x: 0, y: -250, size: 42, code: LINE});
  view.add(code.node());
  const h1 = new Headline('The page *reloads* itself', {accent: C.teal});
  view.add(h1.node());

  const prog = createSignal(0); // 0..1 of the 5 s cycle
  const spin = createSignal(0);
  const temp = createSignal('22.9');
  const hum = createSignal('44');
  const flash = createRef<Rect>();
  const arrow = createRef<Node>();
  const every = createRef<Rect>();
  const phone = createRef<Node>();

  view.add(
    <Node ref={phone} x={-330} y={130} opacity={0} scale={0.88}>
      <Rect width={330} height={400} radius={[46, 46, 0, 0]} y={0} fill={'#0d1117'} stroke={'#3a4766'} lineWidth={6} />
      <Rect width={298} height={366} radius={[32, 32, 0, 0]} y={4} fill={'#0b1220'} clip>
        <Rect y={-150} width={250} height={34} radius={17} fill={'#1e2a40'}>
          <Txt text={'192.168.4.1'} fontFamily={FONT.ui} fontSize={20} fill={C.dim} />
        </Rect>
        <Txt y={-95} text={'My room'} fontFamily={FONT.ui} fontWeight={800} fontSize={30} fill={C.text} />
        <Txt y={-30} text={() => `${temp()} °C`} fontFamily={FONT.ui} fontWeight={900} fontSize={68} fill={C.amber} />
        <Txt y={55} text={() => `${hum()} %`} fontFamily={FONT.ui} fontWeight={900} fontSize={68} fill={C.teal} />
        <Rect ref={flash} width={298} height={366} fill={'#ffffff'} opacity={0} />
      </Rect>
    </Node>,
  );
  view.add(
    <Node ref={arrow} x={330} y={110} opacity={0}>
      <Circle size={230} stroke={C.line} lineWidth={20} />
      <Circle size={230} stroke={C.teal} lineWidth={20} startAngle={-90} endAngle={() => -90 + 360 * prog()} lineCap={'round'} />
      <Node rotation={() => -90 + 360 * prog()}>
        <Line points={[[115 - 22, -22], [115, 4], [115 + 22, -22]]} stroke={C.teal} lineWidth={14} lineCap={'round'} lineJoin={'round'} />
      </Node>
      <Txt text={() => `${Math.max(1, Math.ceil(5 - prog() * 5))}`} fontFamily={FONT.code} fontWeight={900} fontSize={96} fill={C.text} />
    </Node>,
  );
  view.add(
    <Rect ref={every} x={330} y={290} layout padding={[6, 24]} radius={40} fill={'rgba(45,212,191,0.16)'} stroke={C.teal} lineWidth={3} opacity={0} scale={0.5}>
      <Txt text={'every 5 s'} fontFamily={FONT.ui} fontWeight={800} fontSize={48} fill={C.teal} />
    </Rect>,
  );

  // a 5 s countdown from the start; at zero the page reloads and the numbers tick
  const vals = [['23.0', '45'], ['23.1', '46'], ['23.0', '46']];
  yield (function* () {
    let k = 0;
    while (true) {
      prog(0);
      yield* prog(1, 5, linear);
      yield* all(flash().opacity(0.5, 0.05).to(0, 0.3), spin(spin() + 1, 0.3));
      temp(vals[k % 3][0]);
      hum(vals[k % 3][1]);
      k++;
    }
  })();
  yield* delay(0.1, h1.in());
  yield* code.panel().opacity(1, 0.25);
  yield* code.code().selection(code.code().findFirstRange(/refresh/g), 0.3);
  yield* until(Math.max(useTime(), T.word('reload', 1.6) - 0.3));
  yield* all(phone().opacity(1, 0.3), arrow().opacity(1, 0.3));
  yield* until(Math.max(useTime(), T.word('every', 3.0) - 0.3));
  yield* all(popIn(every(), 0.3), code.code().selection(code.code().findFirstRange(/content='5'/g), 0.3));
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
