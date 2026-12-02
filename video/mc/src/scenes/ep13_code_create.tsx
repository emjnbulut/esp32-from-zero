/**
 * Ep13 s14 - "In code, one line creates the sensor: which pin, and which model.
 * In setup, DHT dot begin wakes it up."
 */
import {Circle, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {CodePanel, exact, popIn, until} from '../lib/ep10';
import {addCodeLabel, showLabel} from '../lib/ep12';
import {pick, showTag, sideTag, timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('code_create');
const CODE1 = '#include <DHT.h>\nDHT dht(DHT_PIN, DHT11);';
const CODE2 = 'void setup() {\n  dht.begin();\n}';

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const code = new CodePanel({x: -370, y: -190, size: 72, code: CODE1});
  const code2 = new CodePanel({x: -568, y: 255, size: 72, code: CODE2});
  view.add(code.node());
  view.add(code2.node());
  const h1 = new Headline('One line *creates* the sensor', {accent: C.teal});
  view.add(h1.node());
  const sensor = createRef<Node>();
  const eye = createRef<Circle>();
  const zzz = createRef<Txt>();
  view.add(
    <Node ref={sensor} x={640} y={-130} opacity={0} scale={1.8}>
      <Rect width={150} height={190} radius={14} fill={'#2a6fdb'} stroke={'#9cc2ff'} lineWidth={5} />
      {[-50, -17, 17, 50].map(y => (
        <Rect y={y} width={110} height={10} radius={4} fill={'#1a4a96'} />
      ))}
      <Circle ref={eye} y={-100} x={0} size={0} fill={C.amber} shadowColor={C.amber} shadowBlur={40} />
      <Txt ref={zzz} x={100} y={-110} text={'z z z'} fontFamily={FONT.ui} fontWeight={800} fontSize={44} fill={C.dim} />
      <Txt y={140} text={'DHT11'} fontFamily={FONT.ui} fontWeight={800} fontSize={38} fill={C.text} />
    </Node>,
  );

  yield* delay(0.1, h1.in());
  yield* code.panel().opacity(1, 0.3);
  const tPin = addCodeLabel(view, code.code(), 'DHT_PIN', 'which pin', C.amber, 0, 50);
  const tModel = addCodeLabel(view, code.code(), 'DHT11)', 'which model', C.teal, 80, 50);
  yield* pick(code.code(), '#include <DHT.h>', 0.25);
  yield* until(Math.max(useTime(), T.word('creates', 1.3) - 0.2));
  yield* all(pick(code.code(), 'DHT dht(DHT_PIN, DHT11);', 0.25), popIn(sensor(), 0.35, 1.8));
  yield* until(Math.max(useTime(), T.word('pin', 2.2) - 0.15));
  yield* all(pick(code.code(), 'DHT_PIN', 0.25), showLabel(tPin));
  yield* until(Math.max(useTime(), T.word('model', 3.2) - 0.15));
  yield* all(pick(code.code(), 'DHT11', 0.25), showLabel(tModel), h1.pulse());
  yield* until(Math.max(useTime(), T.word('setup', 4.8) - 0.1));
  yield* all(tPin().opacity(0, 0.2), tModel().opacity(0, 0.2), code2.panel().opacity(1, 0.3), code.panel().opacity(0.5, 0.3));
  const tBegin = sideTag(view, code2.code(), 'dht.begin();', 'wakes it up', C.amber, 650, 50);
  yield* until(Math.max(useTime(), T.word('begin', 5.6) - 0.1));
  yield* all(pick(code2.code(), 'dht.begin();', 0.25), showTag(tBegin));
  yield* until(Math.max(useTime(), T.word('wakes', 6.4) - 0.1));
  yield* all(zzz().opacity(0, 0.2), eye().size(46, 0.3), sensor().scale(2.0, 0.15).to(1.8, 0.25), h1.pulse());
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
