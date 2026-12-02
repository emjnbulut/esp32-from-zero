/**
 * Ep13 s19 - "The face follows a simple rule: above twenty seven is hot, below
 * eighteen is cold, then damp or dry. Change the numbers to your taste."
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, easeOutBack, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {CodePanel, exact, popIn, until} from '../lib/ep10';
import {pick, textBox, timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('code_comfort');
const L = [
  'if (temperature > 27) return "HOT";',
  'if (temperature < 18) return "COLD";',
  'if (humidity > 65) return "DAMP";',
  'if (humidity < 30) return "DRY";',
  'return "NICE";',
];

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const code = new CodePanel({x: -400, y: 30, size: 42, code: L.join('\n')});
  view.add(code.node());
  const h1 = new Headline('The comfort *ladder*', {accent: C.teal});
  view.add(h1.node());

  const chip = createRef<Rect>();
  const nice = createRef<Node>();
  yield* delay(0.1, h1.in());
  yield* code.panel().opacity(1, 0.25);

  const boxes = L.map(l => textBox(view, code.code(), l));
  const MX = Math.max(...boxes.map(b => b.right)) + 44; // verdict marks
  const CHX = MX + 230;
  view.add(
    <Rect ref={chip} x={CHX} y={boxes[0].cy} layout padding={[8, 20]} radius={20} fill={C.amber} opacity={0} scale={0.5}>
      <Txt text={'23 °C · 45 %'} fontFamily={FONT.code} fontWeight={800} fontSize={40} fill={C.bg} />
    </Rect>,
  );
  const markRefs = L.map(() => createRef<Txt>());
  L.forEach((_, i) =>
    view.add(
      <Txt ref={markRefs[i]} x={MX} y={boxes[i].cy} text={i < 4 ? '✗' : '✓'} fontFamily={FONT.ui} fontWeight={900} fontSize={44} fill={i < 4 ? C.red : C.teal} opacity={0} />,
    ),
  );
  view.add(
    <Node ref={nice} x={CHX + 40} y={boxes[4].cy + 130} opacity={0} scale={0.4}>
      <Circle x={-130} size={110} fill={'#ffd35c'} stroke={'#e6a800'} lineWidth={5}>
        <Circle x={-20} y={-14} size={14} fill={'#3a2a00'} />
        <Circle x={20} y={-14} size={14} fill={'#3a2a00'} />
        <Line points={[[-26, 14], [-10, 28], [10, 28], [26, 14]]} stroke={'#3a2a00'} lineWidth={7} lineCap={'round'} lineJoin={'round'} />
      </Circle>
      <Txt x={50} text={'NICE'} fontFamily={FONT.ui} fontWeight={900} fontSize={100} fill={C.teal} />
    </Node>,
  );

  function* step(i: number, t: number) {
    yield* until(Math.max(useTime(), t));
    yield* all(pick(code.code(), L[i], 0.2), chip().y(boxes[i].cy, 0.35), chip().opacity(1, 0.2), chip().scale(1, 0.3, easeOutBack));
    if (i < 4) yield markRefs[i]().opacity(1, 0.2);
  }
  yield* step(0, T.word('twenty', 1.8) - 0.4);
  yield* step(1, T.word('eighteen', 4.2) - 0.4);
  yield* step(2, T.word('damp', 5.8) - 0.4);
  yield* step(3, T.word('dry', 7.0) - 0.4);
  yield* step(4, T.word('change', 8.2) - 0.4);
  markRefs[4]().opacity(1, 0.2);
  yield* all(popIn(nice(), 0.4), h1.pulse());
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
