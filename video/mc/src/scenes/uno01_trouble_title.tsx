/**
 * Uno Ep1 s39 - the four problems almost everyone meets, and how to fix them.
 */
import {Circle, makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, exact, LockIcon, PlugIcon, popIn, SeriesTheme as UT, SyncIcon, TerminalIcon, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {timingUno} from '../lib/uno';
import {Card} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: '4 problems, *4* *fixes*', names: ['No port', 'Not in sync', 'Access denied', 'Linux']};
const T = timingUno('trouble_title');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const tiles = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  const icons = [
    <PlugIcon size={1.1} cross color={UT.text} />,
    <SyncIcon size={1.2} />,
    <LockIcon size={1.2} />,
    <TerminalIcon size={1.2} />,
  ];
  icons.forEach((ic, i) => {
    view.add(
      <Card refNode={tiles[i]} x={-585 + i * 390} y={20} w={350} h={420}>
        <Node y={-40}>{ic}</Node>
        <Circle x={-125} y={-165} size={64} fill={UT.copper}>
          <Txt text={String(i + 1)} fontFamily={FONT.ui} fontWeight={900} fontSize={42} fill={UT.deep} />
        </Circle>
        <Txt y={120} text={TXT.names[i]} fontFamily={FONT.ui} fontWeight={800} fontSize={40} fill={UT.text} />
      </Card>,
    );
  });
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  const t = [1.0, 1.6, 2.2, 2.8];
  for (let i = 0; i < 4; i++) {
    yield* until(t[i]);
    yield* popIn(tiles[i](), 0.4);
  }
  yield* until(DUR);
}));
import {Node} from '@motion-canvas/2d';
