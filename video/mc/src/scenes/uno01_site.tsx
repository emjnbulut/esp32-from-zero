/**
 * Uno Ep1 s09 (+ s10) - the software: arduino.cc/en/software, "Arduino IDE 2" download card.
 */
import {Circle, Line, makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, easeOutBack, sequence, useTime} from '@motion-canvas/core';
import {
  addUnoBackdrop, atWord, BrowserFrame, Chip, Cursor, exact, popIn, SeriesTheme as UT, unoDrift, timingUno, unoHeadline, until,
} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {
  head: 'Your free *workshop*',
  url: 'arduino.cc/en/software',
  card: 'Arduino IDE 2',
  ver: '2.3.11',
  dl: 'DOWNLOAD',
  win: 'Windows 10+ 64-bit',
  mac: 'macOS 10.15+',
  linux: 'Linux 64-bit',
  free: 'FREE',
};
const T = timingUno('site');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const frame = createRef<Rect>();
  const urlTxt = createRef<Txt>();
  const urlBox = createRef<Rect>();
  const card = createRef<Rect>();
  const ver = createRef<Txt>();
  const btn = createRef<Rect>();
  const oss = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  const free = createRef<Rect>();
  const cursor = new Cursor({x: 760, y: 330});

  view.add(
    <BrowserFrame refNode={frame} y={-20} w={1500} h={660} url={''} urlRef={urlTxt} urlBoxRef={urlBox}>
      <Txt x={-700} y={-262} offsetX={-1} text={'Downloads'} fontFamily={FONT.ui} fontWeight={800} fontSize={44} fill={UT.navy} />
      <Line points={[[-700, -226], [700, -226]]} stroke={'#d5dbe6'} lineWidth={3} />
      <Rect ref={card} x={-330} y={25} width={640} height={420} radius={22} fill={'#ffffff'} stroke={'#c9d0dc'} lineWidth={3} shadowColor={'rgba(30,42,64,0.2)'} shadowBlur={30} shadowOffsetY={10} opacity={0}>
        <Txt y={-140} text={TXT.card} fontFamily={FONT.ui} fontWeight={800} fontSize={56} fill={UT.navy} />
        <Txt ref={ver} y={-30} text={TXT.ver} fontFamily={FONT.ui} fontWeight={900} fontSize={120} fill={UT.copper} />
        <Rect ref={btn} y={120} width={380} height={82} radius={14} fill={UT.copper}>
          <Txt text={TXT.dl} fontFamily={FONT.ui} fontWeight={800} fontSize={38} fill={'#ffffff'} />
        </Rect>
      </Rect>
      {[TXT.win, TXT.mac, TXT.linux].map((t, i) => (
        <Rect ref={oss[i]} x={380} y={-95 + i * 120} width={600} height={92} radius={16} fill={'#ffffff'} stroke={'#c9d0dc'} lineWidth={3} opacity={0}>
          <Circle x={-250} size={36} fill={[UT.pcb, UT.metal, UT.copper][i]} />
          <Txt x={-210} offsetX={-1} text={t} fontFamily={FONT.ui} fontWeight={700} fontSize={36} fill={UT.navy} />
        </Rect>
      ))}
    </BrowserFrame>,
  );
  view.add(<Chip refNode={free} text={TXT.free} color={UT.ok} solid x={-60} y={-172} size={34} hidden />);
  view.add(cursor.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  frame().opacity(0);
  frame().scale(0.92);
  urlTxt().text(TXT.url);
  yield* all(frame().opacity(1, 0.35), frame().scale(1, 0.5, easeOutBack), delay(0.2, h1.in()));
  // "...the workshop where you write instructions for the board"
  yield* atWord(T, 'workshop', 3.0, 0.2);
  yield* h1.pulse();
  // "It's called the Arduino IDE"
  yield* atWord(T, 'called', 6.5, 0.1);
  card().scale(0.8);
  yield* all(card().opacity(1, 0.3), card().scale(1, 0.45, easeOutBack));
  yield* ver().scale(1.18, 0.15).to(1, 0.3, easeOutBack);
  // "...and it's free"
  yield* atWord(T, 'free', 9.3, 0.2);
  yield* popIn(free(), 0.35);
  // "Go to arduino dot cc slash software": the address lights up
  yield* atWord(T, 'arduino', 10.8, 0.2);
  yield* all(urlBox().stroke(UT.copper, 0.2), urlBox().lineWidth(5, 0.2), urlTxt().scale(1.12, 0.2).to(1, 0.4));
  yield* atWord(T, 'and', 13.6, 0.1, 1);
  oss.forEach(o => o().x(480));
  yield* sequence(0.25, ...oss.map(o => all(o().opacity(1, 0.3), o().x(380, 0.4, easeOutBack))));
  // "...and download the latest Arduino IDE 2"
  yield* cursor.show();
  yield* cursor.to([-250, 190], Math.max(0.5, T.word('download', 13.9) - useTime() - 0.1));
  yield* all(cursor.click(), btn().scale(0.95, 0.1).to(1, 0.2));
  yield* all(btn().fill(UT.ok, 0.25), urlBox().stroke('#c3cad6', 0.3));
  yield* atWord(T, '2', 15.6, 0.2);
  yield* ver().scale(1.18, 0.15).to(1, 0.3, easeOutBack);
  // "...for your system"
  yield* atWord(T, 'system', 16.4, 0.5);
  yield* sequence(0.2, ...oss.map(o => o().scale(1.06, 0.15).to(1, 0.3)));
  yield* until(DUR);
}));
