/**
 * Uno Ep1 s44 - now you can install the IDE, connect an original or a clone
 * Uno, upload a sketch, and read what the board tells you.
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, AppIcon, ArrowRightIcon, CheckIcon, exact, MagnifierIcon, PlugIcon, popIn, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {timingUno} from '../lib/uno';
import {Card} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: 'You can now...', a: 'Install the IDE', b: 'Connect your Uno', c: 'Upload + read'};
const T = timingUno('recap');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const cards = [createRef<Rect>(), createRef<Rect>(), createRef<Rect>()];
  const body: [string, any][] = [
    [TXT.a, <AppIcon size={150} />],
    [TXT.b, <PlugIcon size={1.5} color={UT.text} />],
    [
      TXT.c,
      <Node>
        <Circle x={-60} size={96} fill={UT.pcb}>
          <ArrowRightIcon size={1.5} />
        </Circle>
        <Circle x={60} size={96} fill={'#323b4d'} stroke={'#4a566e'} lineWidth={3}>
          <MagnifierIcon size={1.5} />
        </Circle>
      </Node>,
    ],
  ];
  body.forEach(([t, icon], i) => {
    view.add(
      <Card refNode={cards[i]} x={-560 + i * 560} y={20} w={500} h={430} color={UT.ok}>
        <Node y={-70}>{icon}</Node>
        <Txt y={110} text={t} fontFamily={FONT.ui} fontWeight={800} fontSize={46} fill={UT.text} />
        <Circle x={190} y={-170} size={64} fill={UT.ok}>
          <CheckIcon size={1.3} color={UT.deep} />
        </Circle>
      </Card>,
    );
  });
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  const t = [0.4, 2.8, 6.7];
  for (let i = 0; i < 3; i++) {
    yield* until(t[i]);
    yield* popIn(cards[i](), 0.45);
  }
  yield* until(DUR);
}));
