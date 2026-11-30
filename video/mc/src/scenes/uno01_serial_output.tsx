/**
 * Uno Ep1 s38 - the board says: "Hello! I am your Arduino." then
 * "Seconds awake: 1", "2", "3".
 */
import {makeScene2D, Rect} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, Callout, exact, IdeWindow, SeriesTheme as UT, unoDrift, until, windowIn, WY,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {HELLOSERIAL} from '../lib/unoSketches';

export const TXT = {
  hello: 'Hello! I am your Arduino.',
  secs: ['Seconds awake: 1', 'Seconds awake: 2', 'Seconds awake: 3'],
  says: 'THE BOARD TALKS',
};
const T = timingUno('serial_output');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: 'Arduino Uno', port: 'COM3', bold: true}, fs: 26, code: HELLOSERIAL, sketch: 'HelloSerial', status: 'Arduino Uno on COM3', baud: '9600 baud'});
  view.add(ide.node());
  ide.setMonitorOpen();
  const flash = createRef<Rect>();
  view.add(<Rect ref={flash} x={-500} y={0} width={700} height={27} radius={4} fill={UT.copperLight + '55'} opacity={0} />);
  const call = new Callout({label: TXT.says, at: [380, 20], to: [-330, 300], size: 44});
  view.add(call.node());

  const lines: string[] = [];
  function* say(text: string): any {
    lines.push(text);
    ide.monitorLines(...lines);
    flash().y(302 + WY + 13.5 + (lines.length - 1) * 27);
    flash().opacity(1);
    yield* flash().opacity(0, 0.6);
  }

  yield* windowIn(ide);
  yield* until(1.45);
  yield* say(TXT.hello);
  yield* all(call.in());
  yield* until(5.4);
  yield* say(TXT.secs[0]);
  yield* until(6.0);
  yield* say(TXT.secs[1]);
  yield* until(6.6);
  yield* say(TXT.secs[2]);
  yield* until(DUR);
}));
