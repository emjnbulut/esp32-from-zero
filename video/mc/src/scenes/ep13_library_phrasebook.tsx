/**
 * Ep13 s09 - "Decoding those pulses by hand is hard. So we use a library: a
 * phrase book someone else wrote. The sensor speaks in pulses, the library
 * turns them into numbers. The difference: the phrase book's code is copied
 * into your sketch when you upload."
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, createSignal, delay, easeInOutCubic, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {exact, Pill, popIn, until} from '../lib/ep10';
import {PULSE_LONG, PULSE_PATTERN, PULSE_SHORT, timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('library_phrasebook');

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const h1 = new Headline('The library = a *phrase* *book*', {accent: C.amber});
  view.add(h1.node());

  // sensor on the left
  view.add(
    <Node x={-790} y={-20} scale={1.7}>
      <Rect width={140} height={170} radius={14} fill={'#2a6fdb'} stroke={'#9cc2ff'} lineWidth={5} />
      {[-45, -15, 15, 45].map(y => (
        <Rect y={y} width={100} height={9} radius={4} fill={'#1a4a96'} />
      ))}
      <Txt y={125} text={'DHT11'} fontFamily={FONT.ui} fontWeight={800} fontSize={38} fill={C.text} />
    </Node>,
  );
  // pulse dashes flowing sensor -> book
  const X0 = -650;
  const LEN = 420;
  const GAP = 105;
  const scroll = createSignal(0);
  const dashes = createRef<Node>();
  const N = Math.floor(LEN / GAP);
  view.add(
    <Node ref={dashes} opacity={0}>
      <Line points={[[X0, -20], [X0 + LEN, -20]]} stroke={C.line} lineWidth={4} lineDash={[10, 12]} />
      {Array.from({length: N}, (_, i) => {
        const long = PULSE_PATTERN[i % PULSE_PATTERN.length] === 1;
        return (
          <Rect
            x={() => X0 + ((i * GAP + scroll()) % LEN)}
            y={-20}
            width={long ? PULSE_LONG * 1.6 : PULSE_SHORT * 1.6}
            height={36}
            radius={6}
            fill={C.amber}
            opacity={() => Math.min(1, ((i * GAP + scroll()) % LEN) / 40, (LEN - ((i * GAP + scroll()) % LEN)) / 40)}
          />
        );
      })}
    </Node>,
  );
  yield scroll(scroll() + 260 * T.total, T.total, linear);

  // the open phrase book
  const book = createRef<Node>();
  const page = createRef<Rect>();
  view.add(
    <Node ref={book} x={-30} y={-20} opacity={0} scale={0.9}>
      <Rect x={-95} width={190} height={250} radius={[18, 4, 4, 18]} fill={'#f3ead3'} stroke={'#8a6440'} lineWidth={6} rotation={-2} />
      <Rect x={95} width={190} height={250} radius={[4, 18, 18, 4]} fill={'#f3ead3'} stroke={'#8a6440'} lineWidth={6} rotation={2} />
      <Rect width={14} height={260} fill={'#8a6440'} />
      {[-60, -20, 20, 60].map(y => (
        <Rect x={-95} y={y} width={120} height={8} radius={4} fill={'#c9b88a'} />
      ))}
      {[-60, -20, 20, 60].map((y, i) => (
        <Rect x={95} y={y} width={i % 2 ? 70 : 120} height={8} radius={4} fill={'#c9b88a'} />
      ))}
      <Txt y={-165} text={'DHT library'} fontFamily={FONT.ui} fontWeight={900} fontSize={46} fill={C.text} />
      <Rect ref={page} x={95} width={186} height={246} radius={[4, 18, 18, 4]} fill={'#fff7dc'} stroke={C.amber} lineWidth={5} opacity={0} />
    </Node>,
  );
  // output numbers
  const out = createRef<Node>();
  view.add(
    <Node ref={out} x={650} y={-110} opacity={0} scale={0.5}>
      <Txt y={-50} text={'23.0 °C'} fontFamily={FONT.code} fontWeight={900} fontSize={112} fill={C.amber} />
      <Txt y={80} text={'45 %'} fontFamily={FONT.code} fontWeight={900} fontSize={112} fill={C.teal} />
    </Node>,
  );
  const arrow = createRef<Line>();
  view.add(<Line ref={arrow} points={[[310, -20], [400, -20]]} stroke={C.metal} lineWidth={10} endArrow arrowSize={22} opacity={0} />);
  // sketch file icon
  const file = createRef<Node>();
  const fileTag = createRef<Rect>();
  view.add(
    <Node ref={file} x={430} y={250} opacity={0} scale={0.7}>
      <Rect width={150} height={190} radius={12} fill={'#0d1424'} stroke={C.text} lineWidth={5} />
      <Rect y={-70} width={110} height={10} radius={4} fill={C.dim} />
      <Rect y={-45} width={80} height={10} radius={4} fill={C.dim} />
      <Rect y={-20} width={100} height={10} radius={4} fill={C.dim} />
      <Txt y={35} text={'.ino'} fontFamily={FONT.code} fontWeight={800} fontSize={40} fill={C.teal} />
    </Node>,
  );
  const fileLabel = createRef<Rect>();
  view.add(<Pill refNode={fileLabel} text={'your sketch'} color={C.teal} x={760} y={250} size={46} />);
  const note = createRef<Rect>();
  view.add(<Pill refNode={note} text={'copied on upload'} color={C.amber} x={-30} y={310} size={50} />);

  yield* delay(0.1, h1.in());
  yield* dashes().opacity(1, 0.4);
  yield* until(Math.max(useTime(), T.word('library', 5.5) - 0.3));
  yield* all(book().opacity(1, 0.3), book().scale(1.5, 0.45, easeInOutCubic));
  yield* until(Math.max(useTime(), T.word('numbers', 12.0) - 0.4));
  yield* all(arrow().opacity(1, 0.2), popIn(out(), 0.4), h1.pulse());
  yield* until(Math.max(useTime(), T.word('copied', 15.0) - 0.4));
  yield* all(popIn(file(), 0.35, 1.5), popIn(fileLabel(), 0.3), popIn(note(), 0.3));
  // the book page slides into the sketch file
  page().opacity(1);
  yield* all(
    page().absolutePosition(file().absolutePosition(), 0.9, easeInOutCubic),
    page().scale(0.4, 0.9, easeInOutCubic),
    delay(0.7, page().opacity(0, 0.2)),
  );
  yield* file().scale(1.7, 0.15).to(1.5, 0.25);
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
