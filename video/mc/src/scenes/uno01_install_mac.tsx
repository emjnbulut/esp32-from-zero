/**
 * Uno Ep1 s12 - Mac: drag the app into Applications. Linux: file Properties >
 * Permissions > "Allow executing file as program" (then run the AppImage).
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, easeInOutCubic, easeOutBack, useTime} from '@motion-canvas/core';
import {
  addUnoBackdrop, AppIcon, atWord, CheckIcon, Chip, Cursor, exact, FolderIcon, popIn, SeriesTheme as UT, timingUno, unoDrift, until,
} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {
  mac: 'macOS',
  linux: 'Linux',
  apps: 'Applications',
  app: 'Arduino IDE',
  props: 'Properties',
  basic: 'Basic',
  perm: 'Permissions',
  allow: 'Allow executing file as program',
  appimage: '.AppImage',
  run: 'RUN',
  extra: 'extra port step: see description',
};
const T = timingUno('install_mac');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const macHalf = createRef<Node>();
  const linHalf = createRef<Node>();
  const app = createRef<Node>();
  const folder = createRef<Node>();
  const macCheck = createRef<Circle>();
  const box = createRef<Rect>();
  const tick = createRef<Line>();
  const fileIcon = createRef<Rect>();
  const run = createRef<Rect>();
  const extra = createRef<Rect>();
  const cursor = new Cursor({x: -300, y: 300});

  // ---- mac half
  view.add(
    <Node ref={macHalf} x={-480} y={50} opacity={0}>
      <Chip text={TXT.mac} color={UT.pcbLight} size={44} y={-330} />
      <FolderIcon refNode={folder} x={190} y={30} w={300} />
      <Txt x={190} y={170} text={TXT.apps} fontFamily={FONT.ui} fontWeight={700} fontSize={38} fill={UT.text} />
      <Line points={[[-120, 20], [20, 20]]} stroke={UT.dim} lineWidth={6} lineDash={[18, 14]} lineCap={'round'} endArrow arrowSize={18} />
      <Node ref={app} x={-240} y={30}>
        <AppIcon size={170} />
        <Txt y={118} text={TXT.app} fontFamily={FONT.ui} fontWeight={700} fontSize={32} fill={UT.text} />
      </Node>
      <Circle ref={macCheck} x={300} y={-50} size={70} fill={UT.ok} opacity={0} scale={0.3}>
        <CheckIcon size={1.5} />
      </Circle>
    </Node>,
  );
  // ---- linux half
  view.add(
    <Node ref={linHalf} x={480} y={50} opacity={0}>
      <Chip text={TXT.linux} color={UT.copperLight} size={44} y={-330} />
      <Rect y={-40} width={780} height={430} radius={14} fill={'#2c3446'} stroke={'#4a566e'} lineWidth={3} shadowColor={'rgba(0,0,0,0.5)'} shadowBlur={30} shadowOffsetY={10} clip>
        <Rect y={-188} width={780} height={54} fill={'#232a38'} />
        <Txt y={-188} text={TXT.props} fontFamily={FONT.ui} fontWeight={700} fontSize={26} fill={UT.text} />
        <Txt x={-300} y={-120} text={TXT.basic} fontFamily={FONT.ui} fontSize={26} fill={UT.dim} />
        <Txt x={-130} y={-120} text={TXT.perm} fontFamily={FONT.ui} fontWeight={700} fontSize={26} fill={UT.text} />
        <Rect x={-130} y={-96} width={150} height={4} fill={UT.copperLight} />
        <Line points={[[-390, -92], [390, -92]]} stroke={'#46526a'} lineWidth={2} />
        <Rect ref={box} x={-340} y={10} width={44} height={44} radius={8} stroke={UT.dim} lineWidth={4} fill={'#1b2130'} />
        <Line ref={tick} points={[[-354, 12], [-343, 24], [-324, -2]]} stroke={UT.ok} lineWidth={8} lineCap={'round'} lineJoin={'round'} end={0} />
        <Txt x={-300} y={10} offsetX={-1} text={TXT.allow} fontFamily={FONT.ui} fontWeight={600} fontSize={30} fill={UT.text} />
        <Rect ref={fileIcon} x={-160} y={118} width={70} height={84} radius={8} fill={'#3a4660'} stroke={UT.dim} lineWidth={3}>
          <Txt y={4} text={'AI'} fontFamily={FONT.code} fontWeight={800} fontSize={30} fill={UT.copperLight} />
        </Rect>
        <Txt x={-110} y={118} offsetX={-1} text={TXT.appimage} fontFamily={FONT.code} fontWeight={700} fontSize={32} fill={UT.text} />
      </Rect>
      <Chip refNode={run} text={TXT.run} color={UT.ok} solid size={32} x={190} y={78} hidden />
      <Chip refNode={extra} text={TXT.extra} color={UT.copperLight} size={30} y={250} hidden />
    </Node>,
  );
  view.add(cursor.node());

  // ---- Mac: drag the app into Applications
  yield* all(macHalf().opacity(1, 0.4), delay(0.2, linHalf().opacity(0.25, 0.4)));
  yield* atWord(T, 'Mac', 0.8, 0.3);
  yield* cursor.show([-640, 220]);
  yield* cursor.to([-690, 140], 0.4);
  yield* cursor.click();
  // "drag the app into your Applications folder"
  yield* atWord(T, 'drag', 1.5, 0.0);
  yield* all(
    cursor.to([-260, 140], 1.7),
    app().position([190, 30], 1.7, easeInOutCubic),
  );
  yield* all(
    app().scale(0.3, 0.35),
    app().opacity(0, 0.35),
    folder().scale(1.12, 0.15).to(1, 0.3, easeOutBack),
    popIn(macCheck(), 0.4),
  );
  yield* cursor.root().opacity(0, 0.2);

  // ---- Linux: "make the AppImage file executable, and run it"
  yield* atWord(T, 'Linux', 5.0, 0.3);
  yield* all(macHalf().opacity(0.25, 0.4), linHalf().opacity(1, 0.4));
  yield* cursor.show([300, 310]);
  yield* cursor.to([150, 35], Math.max(0.6, T.word('executable', 6.8) - useTime() - 0.1));
  yield* all(cursor.click(), box().scale(0.9, 0.1).to(1, 0.2));
  yield* all(box().fill(UT.ok + '33', 0.2), box().stroke(UT.ok, 0.2), tick().end(1, 0.3));
  yield* cursor.root().opacity(0, 0.2);
  yield* atWord(T, 'run', 8.3, 0.2);
  yield* all(fileIcon().fill(UT.ok + '55', 0.3), fileIcon().stroke(UT.ok, 0.3), popIn(run(), 0.4));
  // "Linux has one extra step for the port; it's in the description"
  yield* atWord(T, 'extra', 10.4, 0.5);
  yield* popIn(extra(), 0.4);
  yield* until(DUR);
}));
