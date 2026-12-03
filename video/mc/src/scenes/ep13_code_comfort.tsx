/**
 * Ep13 s19 (v3: the color LED instead of the face) - "The colors follow a simple rule: above twenty seven is hot, below
 * eighteen is cold, then damp or dry. Change the numbers to your taste."
 */
import {Circle, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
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

const MOOD = ['#ff4b4b', '#3b82f6', '#a855f7', '#ffc83a', '#2fbf71'];

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const code = new CodePanel({x: -350, y: 20, size: 50, code: L.join('\n')});
  view.add(code.node());
  const h1 = new Headline('The comfort *ladder*', {accent: C.teal});
  view.add(h1.node());

  const chip = createRef<Rect>();
  const nice = createRef<Node>();
  yield* delay(0.1, h1.in());
  yield* code.panel().opacity(1, 0.25);

  const boxes = L.map(l => textBox(view, code.code(), l));
  const MX = Math.max(...boxes.map(b => b.right)) + 50; // verdict marks
  const CHX = MX + 290;
  view.add(
    <Rect ref={chip} x={CHX} y={boxes[0].cy} layout padding={[8, 20]} radius={20} fill={C.amber} opacity={0} scale={0.5}>
      <Txt text={'23 °C · 45 %'} fontFamily={FONT.code} fontWeight={800} fontSize={50} fill={C.bg} />
    </Rect>,
  );
  // the LED color each line sets in showComfort(): red HOT, blue COLD, purple DAMP, yellow DRY, green NICE
  const markRefs = L.map(() => createRef<Node>());
  L.forEach((_, i) =>
    view.add(
      <Node ref={markRefs[i]} x={MX} y={boxes[i].cy} opacity={0}>
        <Txt text={i < 4 ? '✗' : '✓'} fontFamily={FONT.ui} fontWeight={900} fontSize={56} fill={i < 4 ? C.red : C.teal} />
        <Circle x={70} size={44} fill={MOOD[i]} shadowColor={MOOD[i]} shadowBlur={24} />
      </Node>,
    ),
  );
  view.add(
    <Node ref={nice} x={CHX + 60} y={boxes[4].cy + 150} opacity={0} scale={0.4}>
      {/* v3 (no OLED): the color LED glows green for NICE */}
      <Circle x={-220} size={150} fill={'#2fbf71'} shadowColor={'#2fbf71'} shadowBlur={60} stroke={'#c9f7dc'} lineWidth={5} />
      <Txt x={60} text={'NICE'} fontFamily={FONT.ui} fontWeight={900} fontSize={130} fill={C.teal} />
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
  yield* step(4, Math.min(T.word('change', 8.2) - 0.4, T.total - 3.2));
  markRefs[4]().opacity(1, 0.2);
  yield* all(popIn(nice(), 0.4), h1.pulse());
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
