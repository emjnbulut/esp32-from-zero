/**
 * Uno Ep1 s11 - Windows: run the installer (generic progress), then "Arduino IDE" is ready.
 */
import {Circle, makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, easeOutBack, linear, useTime} from '@motion-canvas/core';
import {
  addUnoBackdrop, AppIcon, atWord, CheckIcon, Chip, exact, popIn, SeriesTheme as UT, unoDrift, timingUno, unoHeadline, until,
} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {
  head: 'Run the *installer*',
  title: 'Setup',
  name: 'Arduino IDE',
  installing: 'Installing...',
  ready: 'READY',
  time: 'a few minutes',
};
const T = timingUno('install_win');
const DUR = T.total; // was 8;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const dlg = createRef<Rect>();
  const fill = createRef<Rect>();
  const pct = createRef<Txt>();
  const status = createRef<Txt>();
  const done = createRef<Circle>();
  const time = createRef<Rect>();
  const W = 1000;

  view.add(
    <Rect ref={dlg} y={40} width={W} height={520} radius={16} fill={'#f2f4f8'} stroke={UT.line} lineWidth={3} shadowColor={'rgba(0,0,0,0.55)'} shadowBlur={36} shadowOffsetY={14} clip opacity={0}>
      <Rect y={-232} width={W} height={56} fill={'#dfe4ec'} />
      <Txt x={-W / 2 + 28} y={-232} offsetX={-1} text={TXT.title} fontFamily={FONT.ui} fontWeight={600} fontSize={26} fill={UT.navy} />
      <AppIcon x={-330} y={-60} size={150} />
      <Txt x={-210} y={-96} offsetX={-1} text={TXT.name} fontFamily={FONT.ui} fontWeight={800} fontSize={62} fill={UT.navy} />
      <Txt ref={status} x={-210} y={-34} offsetX={-1} text={TXT.installing} fontFamily={FONT.ui} fontSize={32} fill={'#59667d'} />
      <Rect x={0} y={110} width={820} height={30} radius={15} fill={'#c9d0dc'} />
      <Rect ref={fill} x={-410} y={110} offsetX={-1} width={0} height={30} radius={15} fill={UT.pcb} />
      <Txt ref={pct} x={410} y={170} offsetX={1} text={'0%'} fontFamily={FONT.ui} fontWeight={800} fontSize={40} fill={UT.navy} />
      <Circle ref={done} x={-250} y={-20} size={64} fill={UT.ok} opacity={0} scale={0.3}>
        <CheckIcon size={1.5} />
      </Circle>
    </Rect>,
  );
  view.add(<Chip refNode={time} text={TXT.time} color={UT.copperLight} x={0} y={430} size={40} hidden />);
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  dlg().scale(1.2); // polish 2 Dec: the dialog fills ~70 % of the width (was ~50 %)
  yield* all(dlg().opacity(1, 0.3), dlg().scale(1.38, 0.45, easeOutBack), delay(0.1, h1.in()));
  // "run the file and follow the installer" - progress with a few stalls, like a real installer
  yield* atWord(T, 'run', 1.0, 0.5);
  const steps: [number, number][] = [[0.18, 0.5], [0.34, 0.45], [0.35, 0.3], [0.62, 0.6], [0.64, 0.3], [0.9, 0.7], [1, 0.3]];
  for (const [v, d] of steps) {
    yield* fill().width(820 * v, d, linear);
    pct().text(`${Math.round(v * 100)}%`);
  }
  // "It can take a few minutes"
  yield* atWord(T, 'few', 4.6, 0.8);
  yield* popIn(time(), 0.35);
  yield* until(Math.max(useTime(), DUR - 1.0));
  fill().fill(UT.ok);
  status().text(TXT.ready);
  status().fontSize(46);
  status().fill(UT.ok);
  yield* all(done().opacity(1, 0.2), done().scale(1, 0.4, easeOutBack));
  yield* until(DUR);
}));
