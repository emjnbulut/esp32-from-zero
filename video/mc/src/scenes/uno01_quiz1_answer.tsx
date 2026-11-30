/**
 * Uno Ep1 s21 - answers: a data cable instead of a charge-only one; on a clone,
 * the CH340 driver.
 */
import {Line, makeScene2D, Rect, Txt} from '@motion-canvas/2d';
import {createRef} from '@motion-canvas/core';
import {
  addUnoBackdrop, Chip, exact, PlugIcon, popIn, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {atWord, timingUno} from '../lib/uno';
import {Card} from '../lib/unoCards';
import {FONT} from '../style';

export const TXT = {head: 'Two *fixes*', one: 'Data cable', onehint: 'not charge-only', two: 'CH340 driver', twohint: 'on a clone', file: 'CH340'};
const T = timingUno('quiz1_answer');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const a = createRef<Rect>();
  const b = createRef<Rect>();
  view.add(
    <Card refNode={a} x={-380} y={0} w={640} h={460} color={UT.ok}>
      <PlugIcon size={1.5} color={UT.text} />
      <Line points={[[-100, -120], [100, -120]]} stroke={UT.ok} lineWidth={1} opacity={0} />
      <Txt y={110} text={TXT.one} fontFamily={FONT.ui} fontWeight={800} fontSize={60} fill={UT.text} />
      <Txt y={170} text={TXT.onehint} fontFamily={FONT.ui} fontSize={36} fill={UT.dim} />
    </Card>,
  );
  view.add(
    <Card refNode={b} x={380} y={0} w={640} h={460} color={UT.ok}>
      <Rect y={-70} width={120} height={150} radius={14} fill={'#12171f'} stroke={UT.copperLight} lineWidth={5}>
        <Txt y={10} text={TXT.file} fontFamily={FONT.code} fontWeight={800} fontSize={32} fill={UT.copperLight} />
      </Rect>
      <Txt y={110} text={TXT.two} fontFamily={FONT.ui} fontWeight={800} fontSize={60} fill={UT.text} />
      <Txt y={170} text={TXT.twohint} fontFamily={FONT.ui} fontSize={36} fill={UT.dim} />
    </Card>,
  );
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  yield* h1.in();
  yield* atWord(T, 'data', 0.2, 0.0);
  yield* popIn(a(), 0.45);
  yield* atWord(T, 'And', 3.5, 0.3);
  yield* popIn(b(), 0.45);
  yield* until(DUR);
}));
