/**
 * Uno Ep1 s35 - the board can talk back: Serial.begin(9600) opens a
 * conversation with the computer, at a set speed.
 */
import {Line, makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef, delay} from '@motion-canvas/core';
import {
  addUnoBackdrop, codeCam, focusLines, Chip, exact, IdeWindow, popIn, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {HELLOSERIAL} from '../lib/unoSketches';

export const TXT = {board: 'BOARD', pc: 'PC', speed: '9600 = SPEED'};
const T = timingUno('serial_code');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 26, code: HELLOSERIAL, sketch: 'HelloSerial', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const bBegin = ide.box(5, 'Serial.begin');
  const bNum = ide.box(5, '9600', UT.pcbLight);
  const board = createRef<Rect>();
  const pc = createRef<Rect>();
  const link = createRef<Line>();
  const speed = createRef<Rect>();
  const X = 250;
  view.add(<Chip refNode={board} text={TXT.board} color={UT.pcbLight} solid size={34} x={X} y={-110} hidden />);
  view.add(<Chip refNode={pc} text={TXT.pc} color={UT.copperLight} solid size={34} x={X} y={50} hidden />);
  view.add(<Line ref={link} points={[[X, -66], [X, 6]]} stroke={UT.text} lineWidth={8} lineCap={'round'} startArrow endArrow arrowSize={20} end={0} />);
  view.add(<Chip refNode={speed} text={TXT.speed} color={UT.pcbLight} size={36} x={X - 40} y={160} hidden />);

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 3, 8, 1.6, 0.8, undefined, 40));
  // "the board can talk back"
  yield* until(2.6);
  yield* all(popIn(board(), 0.35), delay(0.2, popIn(pc(), 0.35)), delay(0.3, link().end(1, 0.4)));
  // "Serial dot begin"
  yield* until(4.0);
  yield* all(ide.hl(5), ide.showBox(bBegin()));
  // "nine thousand six hundred"
  yield* atWord(T, 'nine', 5.6, 0.1);
  yield* all(ide.showBox(bNum()), popIn(speed(), 0.4));
  // "opens a conversation with your computer"
  yield* atWord(T, 'opens', 7.4, 0.1);
  yield* link().lineWidth(14, 0.15).to(8, 0.3);
  yield* atWord(T, 'set', 10.4, 0.2);
  yield* speed().scale(1.12, 0.15).to(1, 0.3);
  yield* until(DUR);
}));
