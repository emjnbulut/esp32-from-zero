/**
 * Uno Ep1 s15 - an original Uno is recognised: "Arduino Uno" + port (COM3) in bold.
 */
import {makeScene2D} from '@motion-canvas/2d';
import {all} from '@motion-canvas/core';
import {
  addUnoBackdrop, codeCam, focusAt, atWord, Callout, Cursor, DropList, exact, IdeWindow, timingUno, unoDrift, until, windowIn,
} from '../lib/uno';

export const TXT = {
  select: 'Select Board',
  uno: 'Arduino Uno · COM3',
  other: 'Select other board and port...',
  bold: 'BOLD = CONNECTED',
  status: 'Arduino Uno on COM3',
};
const T = timingUno('board_known');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: TXT.select}});
  view.add(ide.node());
  const p = ide.pos;
  const list = new DropList({
    x: p.boardBottomLeft[0],
    y: p.boardBottomLeft[1],
    w: 560,
    rows: [{label: TXT.uno, bold: true}, {label: '', sep: true}, {label: TXT.other}],
  });
  view.add(list.node());
  const cBold = new Callout({label: TXT.bold, at: [20, -230], to: [-262, -352]});
  view.add(cBold.node());
  const cursor = new Cursor({x: 200, y: 200});
  view.add(cursor.node());

  const cam = codeCam(view, [grid]);
  yield* windowIn(ide);
  // "With an original Uno, the IDE recognizes it by itself."
  yield* atWord(T, 'original', 0.3, 0.0);
  yield* all(cursor.show(), focusAt(cam, -330, -250, 1.75, 0.9));
  yield* cursor.to([p.board[0] + 60, p.board[1] + 4], 0.9);
  yield* all(cursor.click(), ide.pulse(ide.boardBox(), 1.04));
  yield* atWord(T, 'recognizes', 2.3, 0.5);
  yield* list.open();
  const r0 = list.rowCenter(0);
  yield* all(cursor.to([r0[0] - 100, r0[1] + 6], 0.7), list.hover(0));
  yield* atWord(T, 'itself', 3.8, 0.3);
  yield* cursor.click();
  // "You'll see Arduino Uno ..." the name lands in the toolbar
  yield* all(list.close(0.25), cursor.root().opacity(0, 0.3));
  yield* atWord(T, 'Arduino', 5.3, 0.1);
  ide.setBoard('Arduino Uno');
  ide.statusTxt().text(TXT.status);
  yield* ide.pulse(ide.boardBox(), 1.06);
  // "...and a port, like COM3..."
  yield* atWord(T, 'COM3', 7.8, 0.1);
  ide.setBoard('Arduino Uno', 'COM3');
  yield* ide.pulse(ide.boardBox(), 1.06);
  // "...in bold."
  yield* atWord(T, 'bold', 9.0, 0.1);
  ide.setBoard('Arduino Uno', 'COM3', true);
  yield* all(ide.pulse(ide.boardBox(), 1.1), cBold.in());
  yield* until(Math.max(0, DUR - 0.5));
  yield* cBold.out();
  yield* until(DUR);
}));
