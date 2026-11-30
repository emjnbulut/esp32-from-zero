/**
 * Uno Ep1 s25 - the four steps of loop: ON, WAIT 1 s, OFF, WAIT 1 s.
 * "During a delay, the board does nothing else."
 */
import {makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef, linear} from '@motion-canvas/core';
import {
  addUnoBackdrop, BoardIcon, Chip, codeCam, exact, focusLines, IdeWindow, popIn, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {BLINK} from '../lib/unoSketches';

export const TXT = {on: 'ON', wait: 'WAIT 1 s', off: 'OFF', idle: 'NOTHING ELSE RUNS'};
const T = timingUno('blink_loop');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 28, code: BLINK, sketch: 'Blink', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const X = 190;
  const chips = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  const cols = [UT.ok, UT.copperLight, UT.dim, UT.copperLight];
  [TXT.on, TXT.wait, TXT.off, TXT.wait].forEach((t, i) => {
    view.add(<Chip refNode={chips[i]} text={t} color={cols[i]} solid size={32} x={X} y={ide.lineY(6) + i * 70} hidden />);
  });
  // wait bar that fills during each delay
  const bar = createRef<Rect>();
  const barBg = createRef<Rect>();
  view.add(<Rect ref={barBg} x={X} y={ide.lineY(6) + 3 * 70 + 50} width={300} height={14} radius={7} fill={'#2b3a58'} opacity={0} />);
  view.add(<Rect ref={bar} x={X - 150} y={ide.lineY(6) + 3 * 70 + 50} offsetX={-1} width={0} height={14} radius={7} fill={UT.copperLight} opacity={0} />);
  const idle = createRef<Rect>();
  view.add(<Chip refNode={idle} text={TXT.idle} color={UT.pcbLight} size={34} x={-120} y={ide.lineY(11) + 60} hidden />);
  const board = new BoardIcon({x: 230, y: -235, scale: 0.42});
  view.add(board.node());
  board.root().opacity(0);

  function* waitBar(i: number): any {
    bar().y(ide.lineY(6) + i * 70 + 46);
    barBg().y(ide.lineY(6) + i * 70 + 46);
    bar().width(0);
    yield* all(bar().opacity(1, 0.1), barBg().opacity(1, 0.1));
    yield* bar().width(300, 1.4, linear);
  }

  const cam = codeCam(view, [grid]);
  yield* windowIn(ide);
  yield* all(board.root().opacity(1, 0.4), ide.hl(6, 11, 0.3, false), focusLines(cam, ide, 6, 11, 1.6, 0.9));
  yield* atWord(T, 'digitalWrite', 3.4, 0.2);
  yield* all(ide.hl(7), popIn(chips[0](), 0.3), board.setLed(true, 0.15));
  yield* atWord(T, 'delay', 7.9, 0.2);
  yield* all(ide.hl(8), popIn(chips[1](), 0.3), waitBar(1));
  yield* atWord(T, 'LOW', 11.3, 0.2);
  yield* all(ide.hl(9), popIn(chips[2](), 0.3), board.setLed(false, 0.15), bar().opacity(0, 0.2), barBg().opacity(0, 0.2));
  yield* atWord(T, 'another', 13.6, 0.2);
  yield* all(ide.hl(10), popIn(chips[3](), 0.3), waitBar(3));
  yield* atWord(T, 'During', 15.5, 0.2);
  yield* all(ide.hl(7, 10, 0.3, false), popIn(idle(), 0.4), bar().opacity(0, 0.2), barBg().opacity(0, 0.2));
  yield* until(DUR);
}));
