/**
 * Uno Ep1 s17 - a clone shows up as "Unknown": Select other board and port ->
 * type "uno" -> Arduino Uno -> port COM5 -> OK.
 */
import {Circle, Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, easeInOutCubic, easeOutBack} from '@motion-canvas/core';
import {
  addUnoBackdrop, codeCam, focusAt, atWord, Cursor, DropList, exact, IdeWindow, SeriesTheme as UT, timingUno, unoDrift, until, windowIn,
} from '../lib/uno';
import {FONT} from '../style';

export const TXT = {
  unknown: 'Unknown',
  rowUnknown: 'Unknown · COM5',
  other: 'Select other board and port...',
  title: 'Select Other Board and Port',
  boards: 'BOARDS',
  ports: 'PORTS',
  search: 'Search board',
  typed: 'uno',
  ok: 'OK',
  cancel: 'CANCEL',
};
const T = timingUno('board_unknown');
const DUR = T.total;
const BOARDS = ['Arduino Duemilanove or Diecimila', 'Arduino Leonardo', 'Arduino Mega or Mega 2560', 'Arduino Nano', 'Arduino Uno', 'Arduino Yún'];
const UNO_ROW = 4;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const ide = new IdeWindow({board: {name: TXT.unknown, port: 'COM5'}});
  view.add(ide.node());
  const p = ide.pos;
  const list = new DropList({
    x: p.boardBottomLeft[0],
    y: p.boardBottomLeft[1],
    w: 560,
    rows: [{label: TXT.rowUnknown}, {label: '', sep: true}, {label: TXT.other}],
  });
  view.add(list.node());

  // ---- dialog (view coordinates: centre (0, -30))
  const DY = -30;
  const dim = createRef<Rect>();
  const dlg = createRef<Node>();
  const search = createRef<Txt>();
  const caret = createRef<Rect>();
  const rows = BOARDS.map(() => createRef<Rect>());
  const rowTxt = BOARDS.map(() => createRef<Txt>());
  const portRows = [createRef<Rect>(), createRef<Rect>()];
  const radio = createRef<Circle>();
  const okBtn = createRef<Rect>();
  const ROW_Y = (i: number) => -70 + i * 50;
  view.add(<Rect ref={dim} width={1920} height={1080} fill={'rgba(4,7,12,0.6)'} opacity={0} />);
  view.add(
    <Node ref={dlg} y={DY} opacity={0}>
      <Rect width={1060} height={560} radius={18} fill={'#232a37'} stroke={'#4a566e'} lineWidth={3} shadowColor={'rgba(0,0,0,0.6)'} shadowBlur={40} shadowOffsetY={14} />
      <Txt y={-236} text={TXT.title} fontFamily={FONT.ui} fontWeight={800} fontSize={34} fill={UT.text} />
      <Line points={[[-520, -200], [520, -200]]} stroke={'#46526a'} lineWidth={2} />
      <Txt x={-480} y={-170} offsetX={-1} text={TXT.boards} fontFamily={FONT.ui} fontWeight={700} fontSize={22} fill={UT.dim} />
      <Rect x={-260} y={-120} width={440 + 40} height={52} radius={8} fill={'#0f1318'} stroke={UT.pcbLight} lineWidth={3} />
      <Txt ref={search} x={-480} y={-120} offsetX={-1} text={''} fontFamily={FONT.ui} fontWeight={600} fontSize={28} fill={'#ffffff'} />
      <Rect ref={caret} x={-476} y={-120} width={3} height={32} fill={UT.copperLight} />
      <Txt x={-482} y={-120} offsetX={-1} text={TXT.search} fontFamily={FONT.ui} fontSize={24} fill={'#5d6a82'} opacity={() => (search().text() === '' ? 1 : 0)} />
      {BOARDS.map((b, i) => (
        <Node>
          <Rect ref={rows[i]} x={-260} y={ROW_Y(i) + 20} width={480} height={44} radius={7} fill={UT.pcb} opacity={0} />
          <Txt ref={rowTxt[i]} x={-490} y={ROW_Y(i) + 20} offsetX={-1} text={b} fontFamily={FONT.ui} fontSize={26} fill={'#e4e9f2'} />
        </Node>
      ))}
      <Line points={[[60, -170], [60, 190]]} stroke={'#46526a'} lineWidth={2} />
      <Txt x={110} y={-170} offsetX={-1} text={TXT.ports} fontFamily={FONT.ui} fontWeight={700} fontSize={22} fill={UT.dim} />
      {['COM1', 'COM5'].map((c, i) => (
        <Node>
          <Rect ref={portRows[i]} x={300} y={-110 + i * 64} width={420} height={52} radius={8} fill={UT.pcb} opacity={0} />
          <Circle x={140} y={-110 + i * 64} size={26} stroke={UT.dim} lineWidth={3} />
          <Txt x={180} y={-110 + i * 64} offsetX={-1} text={c} fontFamily={FONT.code} fontWeight={700} fontSize={30} fill={'#ffffff'} />
        </Node>
      ))}
      <Circle ref={radio} x={140} y={-110 + 64} size={14} fill={UT.copperLight} opacity={0} />
      <Rect x={190} y={230} width={170} height={58} radius={10} fill={'#323b4d'}>
        <Txt text={TXT.cancel} fontFamily={FONT.ui} fontWeight={700} fontSize={24} fill={UT.dim} />
      </Rect>
      <Rect ref={okBtn} x={400} y={230} width={170} height={58} radius={10} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={3}>
        <Txt text={TXT.ok} fontFamily={FONT.ui} fontWeight={800} fontSize={28} fill={'#ffffff'} />
      </Rect>
    </Node>,
  );
  const cursor = new Cursor({x: 300, y: 250});
  view.add(cursor.node());

  const cam = codeCam(view, [grid]);
  yield* windowIn(ide);
  // "...a clone often shows up as Unknown."
  yield* atWord(T, 'Unknown', 2.3, 0.9);
  yield* focusAt(cam, -330, -260, 1.8, 0.8);
  yield* ide.boardBox().stroke(UT.copperLight, 0.2);
  yield* ide.pulse(ide.boardBox(), 1.06);
  // "Click Select other board and port"
  yield* atWord(T, 'Click', 5.4, 1.5);
  yield* cursor.show();
  yield* cursor.to([p.board[0] + 60, p.board[1] + 4], 0.8);
  yield* all(cursor.click(), ide.pulse(ide.boardBox(), 1.04));
  yield* list.open();
  const r2 = list.rowCenter(2);
  yield* all(cursor.to([r2[0] - 80, r2[1] + 6], 0.6), list.hover(2));
  yield* atWord(T, 'port', 7.4, 0.2);
  yield* cursor.click();
  yield* all(list.close(0.2), dim().opacity(1, 0.3), dlg().opacity(1, 0.3), dlg().scale(0.94).scale(1, 0.4, easeOutBack), focusAt(cam, -20, DY, 1.25, 0.6));
  // "type Uno"
  yield* atWord(T, 'type', 8.1, 0.9);
  yield* cursor.to([-250, DY - 120 + 6], 0.6);
  yield* cursor.click();
  yield* atWord(T, 'type', 8.1, 0.0);
  yield* search().text(TXT.typed, 0.5);
  caret().x(-476 + 3 * 15.5 + 10);
  // the list filters down to Arduino Uno
  yield* all(
    ...rows.map((r, i) => (i === UNO_ROW ? all(rowTxt[i]().y(ROW_Y(0) + 20, 0.4, easeInOutCubic), r().y(ROW_Y(0) + 20, 0.4, easeInOutCubic)) : rowTxt[i]().opacity(0, 0.3))),
  );
  // "choose Arduino Uno"
  yield* atWord(T, 'choose', 9.2, 0.0);
  yield* cursor.to([-250, DY + ROW_Y(0) + 26], 0.6);
  yield* all(cursor.click(), rows[UNO_ROW]().opacity(1, 0.15));
  rowTxt[UNO_ROW]().fontWeight(800);
  // "pick the port"
  yield* atWord(T, 'pick', 11.7, 0.6);
  yield* cursor.to([300, DY - 46 + 6], 0.6);
  yield* all(cursor.click(), portRows[1]().opacity(1, 0.15), radio().opacity(1, 0.15));
  // "and press OK"
  yield* atWord(T, 'press', 13.3, 0.9);
  yield* cursor.to([400, DY + 236], 0.6);
  yield* all(cursor.click(), okBtn().scale(0.92, 0.1).to(1, 0.2));
  yield* until(Math.min(DUR - 1.0, T.word('OK', 13.6) + 0.5));
  ide.setBoard('Arduino Uno', 'COM5', true);
  ide.statusTxt().text('Arduino Uno on COM5');
  yield* all(dlg().opacity(0, 0.3), dim().opacity(0, 0.3), cursor.root().opacity(0, 0.3), focusAt(cam, -330, -260, 1.8, 0.6));
  yield* ide.pulse(ide.boardBox(), 1.08);
  yield* until(DUR);
}));
