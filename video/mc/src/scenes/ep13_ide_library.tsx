/**
 * Ep13 s10 - "In the Arduino IDE, open the library manager, search DHT sensor
 * library, and install the one by Adafruit. When it asks about Unified
 * Sensor, say install all."
 * Arduino IDE 2 look (dark theme): Library Manager panel + dependency dialog.
 */
import {Circle, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, linear, useTime} from '@motion-canvas/core';
import {addBackdrop, drift} from '../lib/backdrop';
import {Headline} from '../lib/kinetic';
import {exact, popIn, until} from '../lib/ep10';
import {timing13} from '../lib/ep13';
import {C, FONT} from '../style';

const T = timing13('ide_library');
const IDE = '#1b1f23';
const PANEL = '#252a30';
const TEAL = '#00979d'; // Arduino teal

export default makeScene2D(exact(T.total, function* (view) {
  const grid = addBackdrop(view);
  yield drift(grid, T.total);

  const h1 = new Headline('Library *Manager*', {accent: C.teal, y: -450, size: 56});
  view.add(h1.node());

  const win = createRef<Rect>();
  const search = createRef<Txt>();
  const caret = createRef<Rect>();
  const card = createRef<Rect>();
  const installBtn = createRef<Rect>();
  const installTxt = createRef<Txt>();
  const dim = createRef<Rect>();
  const dialog = createRef<Rect>();
  const btnAll = createRef<Rect>();
  const rail = createRef<Rect>();

  view.add(
    <Rect ref={win} y={30} width={1640} height={760} radius={18} fill={IDE} stroke={'#3a4150'} lineWidth={4} clip opacity={0} scale={0.94}>
      {/* title bar */}
      <Rect y={-360} width={1640} height={40} fill={TEAL}>
        <Txt x={-800} offsetX={-1} text={'weather_station | Arduino IDE 2'} fontFamily={FONT.ui} fontWeight={600} fontSize={30} fill={'#ffffff'} />
      </Rect>
      {/* icon rail */}
      <Rect x={-795} y={20} width={50} height={720} fill={'#14171a'} />
      <Rect ref={rail} x={-795} y={-300} width={46} height={46} radius={8} fill={'#2d3640'}>
        <Txt text={'LIB'} fontFamily={FONT.ui} fontWeight={800} fontSize={18} fill={'#ffffff'} />
      </Rect>
      {/* left panel */}
      <Rect x={-390} y={20} width={740} height={720} fill={PANEL}>
        <Txt x={-350} y={-320} offsetX={-1} text={'LIBRARY MANAGER'} fontFamily={FONT.ui} fontWeight={700} fontSize={34} fill={'#aab4c0'} />
        <Rect y={-235} width={700} height={84} radius={8} fill={'#1b1f23'} stroke={TEAL} lineWidth={3}>
          <Rect x={-310} width={30} height={30} radius={15} stroke={'#aab4c0'} lineWidth={5} />
          <Txt ref={search} x={-270} offsetX={-1} text={''} fontFamily={FONT.ui} fontWeight={600} fontSize={42} fill={'#ffffff'} />
        </Rect>
        <Rect ref={card} y={-20} width={700} height={330} radius={10} fill={'#2d343c'} opacity={0}>
          <Txt x={-320} y={-115} offsetX={-1} text={'DHT sensor library'} fontFamily={FONT.ui} fontWeight={800} fontSize={46} fill={'#ffffff'} />
          <Txt x={-320} y={-55} offsetX={-1} text={'by Adafruit'} fontFamily={FONT.ui} fontWeight={600} fontSize={36} fill={'#b9c3cf'} />
          <Txt x={-320} y={0} offsetX={-1} text={'Arduino library for DHT11, DHT22'} fontFamily={FONT.ui} fontSize={30} fill={'#8d98a5'} />
          <Rect ref={installBtn} x={200} y={100} width={260} height={76} radius={8} fill={TEAL}>
            <Txt ref={installTxt} text={'INSTALL'} fontFamily={FONT.ui} fontWeight={800} fontSize={36} fill={'#ffffff'} />
          </Rect>
        </Rect>
      </Rect>
      {/* editor (dimmed code) */}
      <Rect x={415} y={20} width={810} height={720} fill={IDE}>
        {[-300, -250, -200, -150, -100, -50, 0].map((y, i) => (
          <Rect offsetX={-1} x={-380 + (i % 3) * 30} y={y} width={300 + ((i * 97) % 280)} height={16} radius={6} fill={'#2d3640'} />
        ))}
      </Rect>
      {/* dependency dialog */}
      <Rect ref={dim} width={1640} height={760} fill={'rgba(0,0,0,0.6)'} opacity={0} />
      <Rect ref={dialog} y={20} width={1360} height={540} radius={18} fill={'#2d343c'} stroke={'#4a5563'} lineWidth={3} opacity={0} scale={0.6}>
        <Txt y={-180} text={'Install library dependencies?'} fontFamily={FONT.ui} fontWeight={800} fontSize={70} fill={'#ffffff'} />
        <Txt y={-95} text={'needs: Adafruit Unified Sensor'} fontFamily={FONT.ui} fontWeight={600} fontSize={44} fill={'#b9c3cf'} />
        <Rect ref={btnAll} x={-450} y={130} width={420} height={130} radius={10} fill={TEAL} stroke={C.amber} lineWidth={0}>
          <Txt text={'INSTALL ALL'} fontFamily={FONT.ui} fontWeight={900} fontSize={50} fill={'#ffffff'} />
        </Rect>
        <Rect x={10} y={130} width={420} height={130} radius={10} fill={'#3b434d'} stroke={'#5a6573'} lineWidth={3}>
          <Txt text={'INSTALL WITHOUT'} y={-26} fontFamily={FONT.ui} fontWeight={800} fontSize={34} fill={'#cdd5de'} />
          <Txt text={'DEPENDENCIES'} y={26} fontFamily={FONT.ui} fontWeight={800} fontSize={34} fill={'#cdd5de'} />
        </Rect>
        <Rect x={460} y={130} width={360} height={130} radius={10} fill={'#3b434d'} stroke={'#5a6573'} lineWidth={3}>
          <Txt text={'CANCEL'} fontFamily={FONT.ui} fontWeight={800} fontSize={42} fill={'#cdd5de'} />
        </Rect>
      </Rect>
    </Rect>,
  );

  yield* delay(0.1, h1.in());
  yield* all(win().opacity(1, 0.35), win().scale(1, 0.45));
  yield* until(Math.max(useTime(), T.word('manager', 1.5) - 0.2));
  yield* rail().fill(TEAL, 0.25);
  yield* until(Math.max(useTime(), T.word('search', 2.6) - 0.1));
  yield* search().text('DHT sensor library', 1.4, linear);
  yield* until(Math.max(useTime(), T.word('install', 5.0) - 0.4));
  yield* all(card().opacity(1, 0.3), card().y(-20, 0.3));
  yield* until(Math.max(useTime(), T.word('adafruit', 6.3) - 0.2));
  yield* all(installBtn().scale(0.9, 0.12).to(1, 0.2), installBtn().fill(C.amber, 0.12));
  yield* installTxt().text('INSTALLED…', 0.2);
  yield* until(Math.max(useTime(), T.word('unified', 7.8) - 0.5));
  yield* all(dim().opacity(1, 0.25), popIn(dialog(), 0.4), h1.pulse());
  yield* until(Math.max(useTime(), T.word('all', 11.0, undefined, 0) - 0.1));
  yield* all(btnAll().stroke(C.amber, 0.15), btnAll().lineWidth(10, 0.15));
  yield* all(btnAll().scale(0.92, 0.12).to(1, 0.2), btnAll().fill(C.amber, 0.12));
  yield grid().opacity(0.6, 1.2, linear);
  yield* until(T.total);
}));
