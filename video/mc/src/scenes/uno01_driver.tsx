/**
 * Uno Ep1 s19 - a clone shows no new port: the driver is missing. Download it
 * from the chip maker (WCH), install it, plug the board in again: COM5 appears.
 */
import {Line, makeScene2D, Node, Rect, Txt} from '@motion-canvas/2d';
import {all, createRef, delay, easeInOutCubic, easeOutBack} from '@motion-canvas/core';
import {
  addUnoBackdrop, atWord, BrowserFrame, CheckIcon, Chip, Cursor, exact, PortCard, popIn, SeriesTheme as UT, timingUno, unoDrift, unoHeadline, until,
} from '../lib/uno';
import {FONT} from '../style';
import {Circle} from '@motion-canvas/2d';

export const TXT = {
  head: 'Missing *driver?*',
  url: 'wch-ic.com/downloads/CH341SER_EXE.html',
  maker: 'WCH',
  file: 'CH341SER.EXE',
  ver: 'version 4.0',
  os: 'Windows 11/10/8.1/8/7',
  dl: 'DOWNLOAD',
  setup: 'Driver setup',
  install: 'INSTALL',
  uninstall: 'UNINSTALL',
  ok: 'Driver install success',
  ports: 'Ports',
  new: 'NEW PORT',
};
const T = timingUno('driver');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, DUR);

  const page = createRef<Rect>();
  const dlBtn = createRef<Rect>();
  const dlg = createRef<Rect>();
  const instBtn = createRef<Rect>();
  const success = createRef<Node>();
  const card = new PortCard({x: 0, y: 10, w: 640, title: TXT.ports, ports: ['COM1', 'COM5'], hidden: [1]});
  const tag = createRef<Rect>();
  const cursor = new Cursor({x: 700, y: 300});

  view.add(
    <BrowserFrame refNode={page} y={-20} w={1500} h={660} url={TXT.url}>
      <Rect x={0} y={-20} width={900} height={440} radius={22} fill={'#ffffff'} stroke={'#c9d0dc'} lineWidth={3} shadowColor={'rgba(30,42,64,0.2)'} shadowBlur={30} shadowOffsetY={10}>
        <Txt x={-400} y={-170} offsetX={-1} text={TXT.maker} fontFamily={FONT.ui} fontWeight={900} fontSize={44} fill={UT.pcb} />
        <Txt x={-400} y={-90} offsetX={-1} text={TXT.file} fontFamily={FONT.code} fontWeight={800} fontSize={72} fill={UT.navy} />
        <Txt x={-400} y={-10} offsetX={-1} text={TXT.ver} fontFamily={FONT.ui} fontWeight={700} fontSize={40} fill={UT.copper} />
        <Txt x={-400} y={50} offsetX={-1} text={TXT.os} fontFamily={FONT.ui} fontSize={36} fill={'#59667d'} />
        <Rect ref={dlBtn} x={0} y={150} width={420} height={84} radius={14} fill={UT.copper}>
          <Txt text={TXT.dl} fontFamily={FONT.ui} fontWeight={800} fontSize={38} fill={'#ffffff'} />
        </Rect>
      </Rect>
    </BrowserFrame>,
  );
  view.add(
    <Rect ref={dlg} y={0} width={820} height={420} radius={16} fill={'#f2f4f8'} stroke={UT.line} lineWidth={3} shadowColor={'rgba(0,0,0,0.55)'} shadowBlur={36} shadowOffsetY={14} clip opacity={0}>
      <Rect y={-182} width={820} height={56} fill={'#dfe4ec'} />
      <Txt x={-380} y={-182} offsetX={-1} text={TXT.setup} fontFamily={FONT.ui} fontWeight={600} fontSize={26} fill={UT.navy} />
      <Txt y={-90} text={TXT.file} fontFamily={FONT.code} fontWeight={800} fontSize={52} fill={UT.navy} />
      <Rect ref={instBtn} x={-170} y={30} width={300} height={90} radius={12} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={3}>
        <Txt text={TXT.install} fontFamily={FONT.ui} fontWeight={800} fontSize={38} fill={'#ffffff'} />
      </Rect>
      <Rect x={170} y={30} width={300} height={90} radius={12} fill={'#dfe4ec'}>
        <Txt text={TXT.uninstall} fontFamily={FONT.ui} fontWeight={700} fontSize={32} fill={'#8a96ab'} />
      </Rect>
      <Node ref={success} y={150} opacity={0}>
        <Circle x={-240} size={46} fill={UT.ok}>
          <CheckIcon size={1} />
        </Circle>
        <Txt x={-200} offsetX={-1} text={TXT.ok} fontFamily={FONT.ui} fontWeight={700} fontSize={34} fill={UT.navy} />
      </Node>
    </Rect>,
  );
  view.add(card.node());
  view.add(<Chip refNode={tag} text={TXT.new} color={UT.copperLight} solid size={36} x={0} y={345} hidden />);
  view.add(cursor.node());
  const h1 = unoHeadline(TXT.head);
  view.add(h1.node());

  card.root().scale(1.25);
  card.root().opacity(0);
  page().opacity(0);
  page().scale(0.92);
  // "if a clone shows no new port at all, its driver is missing": the list has no new port
  yield* all(card.root().opacity(1, 0.4), delay(0.1, h1.in()));
  yield* atWord(T, 'driver', 3.5, 0.2);
  yield* all(card.rows[0]().scale(1.05, 0.15).to(1, 0.3), h1.pulse());
  // "Download it from the chip maker, WCH."
  yield* atWord(T, 'Download', 5.3, 0.3);
  yield* all(card.root().opacity(0, 0.3), page().opacity(1, 0.35), page().scale(1, 0.5, easeOutBack));
  yield* cursor.show();
  yield* cursor.to([20, 200], 1.4);
  yield* atWord(T, 'H', 7.9, 0.1);
  yield* all(cursor.click(), dlBtn().scale(0.94, 0.1).to(1, 0.2));
  yield* dlBtn().fill(UT.ok, 0.25);
  // "The link is in the description." (hold), then "Install it"
  yield* atWord(T, 'Install', 11.3, 0.4);
  yield* all(page().opacity(0, 0.35), page().scale(0.9, 0.35), dlg().opacity(1, 0.35));
  yield* cursor.to([-170, 50], 0.7);
  yield* all(cursor.click(), instBtn().scale(0.94, 0.1).to(1, 0.2));
  yield* all(instBtn().fill(UT.ok, 0.25), success().opacity(1, 0.3));
  // "plug the board in again..."
  yield* atWord(T, 'plug', 12.5, 0.0);
  yield* all(dlg().opacity(0, 0.3), cursor.root().opacity(0, 0.3), card.root().opacity(1, 0.4));
  // "...and check the port list."
  yield* atWord(T, 'check', 14.5, 0.8);
  yield* card.show(1, 0.5);
  yield* all(card.mark(1), popIn(tag(), 0.4));
  yield* until(DUR);
}));
