/**
 * Uno Ep1 s24 - pinMode(LED_BUILTIN, OUTPUT): pin 13 becomes an output; the
 * little LED on the board (marked L) is connected to pin 13.
 */
import {makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, codeCam, focusLines, BoardIcon, Callout, Chip, exact, IdeWindow, popIn, SeriesTheme as UT, unoDrift, until, windowIn,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {BLINK} from '../lib/unoSketches';

export const TXT = {pin: '= PIN 13', out: 'POWER OUT', label: 'PIN 13 = OUTPUT'};
const T = timingUno('blink_setup');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 28, code: BLINK, sketch: 'Blink', status: 'Arduino Uno on COM3'});
  view.add(ide.node());
  const bPin = ide.box(3, 'LED_BUILTIN');
  const bOut = ide.box(3, 'OUTPUT');
  const pin = createRef<Rect>();
  const out = createRef<Rect>();
  const [px, py] = ide.spanBox(3, 'LED_BUILTIN');
  const [ox] = ide.spanBox(3, 'OUTPUT');
  view.add(<Chip refNode={pin} text={TXT.pin} color={UT.pcbLight} solid size={34} x={px} y={py + 52} hidden />);
  view.add(<Chip refNode={out} text={TXT.out} color={UT.copperLight} solid size={34} x={ox + 130} y={py + 52} hidden />);
  const board = new BoardIcon({x: 250, y: 90, scale: 0.62});
  view.add(board.node());
  board.root().opacity(0);
  const call = new Callout({label: TXT.label, at: [270, -150], to: [262, -60], size: 44});
  view.add(call.node());

  const cam = codeCam(view, [grid]);
  yield* all(windowIn(ide), focusLines(cam, ide, 2, 5, 1.6, 0.8));
  yield* atWord(T, 'pinMode', 1.1, 0.3);
  yield* ide.hl(3);
  yield* atWord(T, 'thirteen', 1.9, 0.1);
  yield* ide.showBox(bPin());
  yield* popIn(pin(), 0.35);
  yield* atWord(T, 'output', 3.1, 0.1);
  yield* ide.showBox(bOut());
  yield* atWord(T, 'power', 5.4, 0.1);
  yield* popIn(out(), 0.35);
  yield* atWord(T, 'connected', 7.9, 1.2);
  yield* all(board.root().opacity(1, 0.4), board.setLed(true, 0.3));
  yield* atWord(T, 'marked', 10.8, 0.3);
  yield* call.in();
  yield* until(DUR);
}));
