/**
 * "Arduino Made Simple" - question / answer / troubleshooting card helpers.
 */
import {Circle, Code, Node, Rect, Txt, View2D} from '@motion-canvas/2d';
import {all, createRef, delay, easeOutBack, Reference, ThreadGenerator} from '@motion-canvas/core';
import {arduino} from './arduinoHighlighter';
import {
  addUnoBackdrop, CheckIcon, popIn, SeriesTheme as UT, unoDrift, unoHeadline, until,
} from './uno';
import {FONT} from '../style';

/** Chip with a small green check in front ("fix chip"). */
export function FixChip(props: {refNode?: Reference<Rect>; text: string; x?: number; y?: number; size?: number; color?: string; mono?: boolean}) {
  const col = props.color ?? UT.ok;
  const s = props.size ?? 44;
  return (
    <Rect
      ref={props.refNode}
      x={props.x ?? 0}
      y={props.y ?? 0}
      layout
      alignItems="center"
      gap={18}
      padding={[12, 30, 12, 20]}
      radius={44}
      fill={UT.navy}
      stroke={col}
      lineWidth={4}
      opacity={0}
      scale={0.5}
    >
      <Circle size={s * 0.95} fill={col}>
        <CheckIcon size={s / 44} color={UT.deep} />
      </Circle>
      <Txt text={props.text} fontFamily={props.mono ? FONT.code : FONT.ui} fontWeight={700} fontSize={s} fill={UT.text} />
    </Rect>
  );
}

/** Big white-on-navy card (used for answers / recap). */
export function Card(props: {refNode?: Reference<Rect>; x?: number; y?: number; w?: number; h?: number; color?: string; children?: any}) {
  return (
    <Rect
      ref={props.refNode}
      x={props.x ?? 0}
      y={props.y ?? 0}
      width={props.w ?? 600}
      height={props.h ?? 420}
      radius={30}
      fill={UT.navy}
      stroke={props.color ?? UT.line}
      lineWidth={4}
      shadowColor={'rgba(0,0,0,0.5)'}
      shadowBlur={30}
      shadowOffsetY={10}
      opacity={0}
      scale={0.6}
    >
      {props.children}
    </Rect>
  );
}

/**
 * Troubleshooting card: number badge + title on top, big icon panel on the
 * left, fix chips on the right (each pops at its time).
 */
export function* troubleCard(
  view: View2D,
  o: {
    dur: number;
    num: string;
    title: string;
    icon: () => Node;
    chips: string[];
    times: number[];
    mono?: number[]; // chip indexes shown in monospace
    pulses?: [number, number][]; // [chip index, scene time]: re-emphasise a chip when its words are spoken
  },
): ThreadGenerator {
  const grid = addUnoBackdrop(view);
  yield unoDrift(grid, o.dur);
  const badge = createRef<Circle>();
  const title = createRef<Txt>();
  const panel = createRef<Rect>();
  const chips = o.chips.map(() => createRef<Rect>());
  view.add(
    <Circle ref={badge} x={-700} y={-330} size={120} fill={UT.copper} opacity={0} scale={0.4}>
      <Txt text={o.num} fontFamily={FONT.ui} fontWeight={900} fontSize={76} fill={UT.deep} />
    </Circle>,
  );
  view.add(<Txt ref={title} x={-610} y={-330} offsetX={-1} text={o.title} fontFamily={FONT.ui} fontWeight={800} fontSize={80} fill={UT.text} opacity={0} />);
  view.add(
    <Rect ref={panel} x={-560} y={50} width={420} height={420} radius={36} fill={UT.navy} stroke={UT.line} lineWidth={4} opacity={0} scale={0.6}>
      {o.icon()}
    </Rect>,
  );
  o.chips.forEach((c, i) => {
    const w = c.length * 50 * (o.mono?.includes(i) ? 0.6 : 0.5) + 140;
    view.add(<FixChip refNode={chips[i]} text={c} size={50} x={-250 + w / 2} y={-100 + i * 150} mono={o.mono?.includes(i)} />);
  });
  yield* all(popIn(badge(), 0.4), title().opacity(1, 0.4), title().x(-610, 0.4), delay(0.15, popIn(panel(), 0.45)));
  for (const [ci, t] of o.pulses ?? []) {
    yield (function* () {
      yield* until(t);
      yield* chips[ci]().scale(1.1, 0.15).to(1, 0.3);
    })();
  }
  for (let i = 0; i < chips.length; i++) {
    yield* until(o.times[i]);
    yield* popIn(chips[i](), 0.4);
  }
  yield* until(o.dur);
}

/** Two code lines of Blink in a rounded panel (explain scenes). */
export class MiniCode {
  public readonly panel = createRef<Rect>();
  public readonly code = createRef<Code>();
  public constructor(private readonly o: {x?: number; y?: number; size?: number; text?: string} = {}) {}
  public node() {
    return (
      <Rect
        ref={this.panel}
        x={this.o.x ?? 0}
        y={this.o.y ?? 0}
        layout
        padding={[30, 56]}
        radius={24}
        fill={'#12171f'}
        stroke={UT.line}
        lineWidth={4}
        shadowColor={'rgba(0,0,0,0.5)'}
        shadowBlur={30}
        shadowOffsetY={10}
        opacity={0}
      >
        <Code ref={this.code} highlighter={arduino} fontFamily={FONT.code} fontSize={this.o.size ?? 56} lineHeight={Math.round((this.o.size ?? 56) * 1.4)} code={this.o.text ?? 'digitalWrite(LED_BUILTIN, HIGH);\ndelay(1000);'} />
      </Rect>
    );
  }
}
export {easeOutBack, unoHeadline};
