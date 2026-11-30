/**
 * Uno Ep1 s23 - every sketch has two parts: setup runs ONCE, loop runs FOREVER.
 */
import {Circle, Line, makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef, linear, loop} from '@motion-canvas/core';
import {
  addUnoBackdrop, codeCam, focusLines, Chip, exact, IdeWindow, popIn, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {BLINK} from '../lib/unoSketches';

export const TXT = {setup: 'setup = runs ONCE', loop: 'loop = runs FOREVER'};
const T = timingUno('blink_parts');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 28, code: BLINK, sketch: 'Blink', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const X = -40;
  const yTop = (i: number) => ide.lineY(i) - ide.lh / 2 + 4;
  const yBot = (i: number) => ide.lineY(i) + ide.lh / 2 - 4;
  const brSetup = createRef<Line>();
  const brLoop = createRef<Line>();
  const setup = createRef<Rect>();
  const lp = createRef<Rect>();
  const spin = createRef<Circle>();
  view.add(<Line ref={brSetup} points={[[X, yTop(2)], [X + 26, yTop(2)], [X + 26, yBot(4)], [X, yBot(4)]]} stroke={UT.pcbLight} lineWidth={9} lineCap={'round'} radius={10} end={0} opacity={0} />);
  view.add(<Line ref={brLoop} points={[[X, yTop(6)], [X + 26, yTop(6)], [X + 26, yBot(11)], [X, yBot(11)]]} stroke={UT.copperLight} lineWidth={9} lineCap={'round'} radius={10} end={0} opacity={0} />);
  view.add(<Chip refNode={setup} text={TXT.setup} color={UT.pcbLight} solid size={40} x={X + 70 + 150} y={(yTop(2) + yBot(4)) / 2} hidden />);
  view.add(<Chip refNode={lp} text={TXT.loop} color={UT.copperLight} solid size={40} x={X + 70 + 150} y={(yTop(6) + yBot(11)) / 2} hidden />);
  view.add(<Circle ref={spin} x={X + 70 + 150} y={(yTop(6) + yBot(11)) / 2 + 62} size={46} stroke={UT.copperLight} lineWidth={8} startAngle={40} endAngle={330} lineCap={'round'} opacity={0} />);

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 2, 11, 1.55, 0.9));
  yield* until(2.8);
  // "Every sketch has two parts."
  yield* atWord(T, 'two', 0.9, 0.2);
  brSetup().opacity(1);
  brLoop().opacity(1);
  yield* all(brSetup().end(1, 0.5), brLoop().end(1, 0.5));
  // morning routine (once) ... a day that repeats
  yield* atWord(T, 'morning', 3.0, 0.1);
  yield* brSetup().scale(1.0, 0).to(1.0, 0);
  yield* all(ide.hl(2, 4, 0.3, false), brLoop().opacity(0.35, 0.3));
  yield* atWord(T, 'day', 5.6, 0.1);
  yield* all(ide.hl(6, 11, 0.3, false), brLoop().opacity(1, 0.3), brSetup().opacity(0.35, 0.3));
  yield* atWord(T, 'setup', 7.2, 0.15);
  yield* all(ide.hl(2, 4), brLoop().opacity(0.3, 0.3), popIn(setup(), 0.4));
  yield* atWord(T, 'loop', 11.0, 0.15);
  yield* all(ide.hl(6, 11), brLoop().opacity(1, 0.3), brSetup().opacity(0.3, 0.3), setup().opacity(0.4, 0.3), popIn(lp(), 0.4), spin().opacity(1, 0.3));
  yield loop(Infinity, () => spin().rotation(360, 1.6, linear).to(0, 0));
  yield* until(DUR);
}));
