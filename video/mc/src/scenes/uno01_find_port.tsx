/**
 * Uno Ep1 s18 - which port is yours? Unplug the board: COM5 disappears.
 * Plug it back: COM5 returns - that's yours.
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, easeInOutCubic, easeOutBack} from '@motion-canvas/core';
import {
  addUnoBackdrop, atWord, BoardIcon, Chip, exact, PortCard, popIn, SeriesTheme as UT, timingUno, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {
  head: 'Which port is *yours?*',
  ports: 'Ports',
  unplug: 'UNPLUG',
  gone: 'GONE',
  plug: 'PLUG IN',
  yours: "THAT'S YOURS",
};
const T = timingUno('find_port');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const board = new BoardIcon({x: -380, y: 40, scale: 1.45});
  const cable = createRef<Node>();
  const card = new PortCard({x: 420, y: 30, title: TXT.ports, ports: ['COM1', 'COM5']});
  const tag = createRef<Rect>();
  const step = createRef<Rect>();
  const stepTxt = createRef<Txt>();

  view.add(board.node());
  view.add(
    <Node ref={cable} x={0} y={0}>
      {/* plug + cable running off to the left */}
      <Line points={[[-990, -35], [-760, -35]]} stroke={'#2b3a58'} lineWidth={20} lineCap={'round'} />
      <Rect x={-722} y={-35} width={84} height={72} radius={10} fill={'#222c40'} stroke={UT.metal} lineWidth={5} />
    </Node>,
  );
  view.add(card.node());
  view.add(<Chip refNode={tag} text={TXT.yours} color={UT.copperLight} solid size={38} x={420} y={330} hidden />);
  view.add(
    <Rect ref={step} x={-380} y={310} layout padding={[10, 26]} radius={14} fill={UT.copperLight} opacity={0}>
      <Txt ref={stepTxt} text={TXT.unplug} fontFamily={FONT.ui} fontWeight={900} fontSize={44} fill={UT.deep} />
    </Rect>,
  );
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  card.root().scale(1.25);
  board.root().opacity(0);
  card.root().opacity(0);
  yield* all(board.root().opacity(1, 0.4), delay(0.2, card.root().opacity(1, 0.4)), delay(0.1, h1.in()));
  // "Unplug the board"
  yield* atWord(T, 'Unplug', 2.5, 0.15);
  stepTxt().text(TXT.unplug);
  yield* step().opacity(1, 0.2);
  yield* cable().x(-240, 0.6, easeInOutCubic);
  // "...and watch which one disappears."
  yield* atWord(T, 'watch', 4.1, 0.1);
  yield* all(card.hide(1, 0.5), stepTxt().text(TXT.gone, 0), step().fill(UT.bad, 0.2));
  // "Plug it back in."
  yield* atWord(T, 'Plug', 6.1, 0.2);
  stepTxt().text(TXT.plug);
  yield* all(step().fill(UT.copperLight, 0.2), step().scale(1.1, 0.12).to(1, 0.25));
  yield* cable().x(0, 0.6, easeInOutCubic);
  // "That's the one."
  yield* atWord(T, "That's", 7.8, 0.6);
  yield* all(card.show(1, 0.45), step().opacity(0, 0.3));
  yield* all(card.mark(1), popIn(tag(), 0.4));
  yield* until(DUR);
}));
