/**
 * "Arduino Made Simple" (Uno series) - shared building blocks.
 *
 *   SeriesTheme   palette of the series (navy / deep / copper / PCB blue)
 *   addUnoBackdrop / unoDrift   background
 *   IdeWindow     re-drawn Arduino IDE 2 window (dark theme)
 *   Callout       big arrow + 2-3 word label (show max 2 at a time)
 *   DropList      dropdown / menu list with selectable rows
 *   Cursor        mouse pointer with click ring
 *   Chip, BrowserFrame, BoardIcon, Countdown, icons
 *
 * No Arduino logos, no brand teal: the toolbar buttons use the series blue.
 */
import {Circle, Code, Gradient, Line, Node, Rect, Txt, View2D, lines} from '@motion-canvas/2d';
import {
  all,
  createRef,
  DEFAULT,
  easeInCubic,
  easeInOutCubic,
  easeOutBack,
  easeOutCubic,
  linear,
  Reference,
  ThreadGenerator,
  Vector2,
  waitFor,
} from '@motion-canvas/core';
import {arduino} from './arduinoHighlighter';
import {Headline} from './kinetic';
import {FONT, H, W} from '../style';

import {makeTiming, until} from './ep10';
import unoTimingData from '../timing/uno01.json';
export {exact, until, popIn, popOut, lit} from './ep10';

/** Timing of the narrated Uno Ep1 scenes (src/timing/uno01.json <- node video/mc/tools/timing.mjs uno01). */
export const timingUno = makeTiming(unoTimingData, 'uno01');
type UnoTiming = ReturnType<typeof timingUno>;
/**
 * Wait until the spoken word `w` (nth occurrence) minus `lead` seconds, so the
 * visual lands on the word. No-op if that moment has already passed.
 */
export function* atWord(T: UnoTiming, w: string, fallback: number, lead = 0.15, nth = 0): ThreadGenerator {
  yield* until(Math.max(0, T.word(w, fallback, undefined, nth) - lead));
}

// ------------------------------------------------------------------ theme
export const SeriesTheme = {
  deep: '#0b111c',
  navy: '#1e2a40',
  navy2: '#16203a',
  line: '#2b3a58',
  copper: '#c8753a',
  copperLight: '#f0a867',
  pcb: '#0e6fa3',
  pcbLight: '#3aa6dc',
  text: '#e9edf2',
  dim: '#8c9ab0',
  ok: '#4fd08a',
  bad: '#ff6b6b',
  metal: '#c9d1dc',
} as const;
const UT = SeriesTheme;

/** Dark IDE palette (private). */
const P = {
  win: '#1a1e26',
  chrome: '#232935',
  toolbar: '#262d3a',
  editor: '#161a21',
  gutter: '#566178',
  sidebar: '#1f242e',
  panel: '#12151b',
  border: '#343d4f',
  status: '#2a3040',
  menuHover: '#33405a',
  input: '#0f1318',
} as const;

export const IW = 1700;
export const IH = 880;
export const WY = -30; // window centre y in the view (bottom edge = SAFE_BOTTOM)

export function addUnoBackdrop(view: View2D): Reference<Node> {
  const grid = createRef<Node>();
  const step = 96;
  const ls = [];
  for (let x = -W / 2 - step; x <= W / 2 + step; x += step) {
    ls.push(<Line points={[[x, -H / 2 - step], [x, H / 2 + step]]} stroke={UT.navy} lineWidth={1} />);
  }
  for (let y = -H / 2 - step; y <= H / 2 + step; y += step) {
    ls.push(<Line points={[[-W / 2 - step, y], [W / 2 + step, y]]} stroke={UT.navy} lineWidth={1} />);
  }
  view.fill(UT.deep);
  view.add(
    <>
      <Node ref={grid} opacity={0.55}>
        {ls}
      </Node>
      <Rect
        width={W}
        height={H}
        fill={
          new Gradient({
            type: 'radial',
            from: [-300, -200],
            to: [-300, -200],
            fromRadius: 0,
            toRadius: 900,
            stops: [
              {offset: 0, color: 'rgba(30,42,64,0.55)'},
              {offset: 1, color: 'rgba(30,42,64,0)'},
            ],
          })
        }
      />
      <Rect
        width={W}
        height={H}
        fill={
          new Gradient({
            type: 'radial',
            fromRadius: 380,
            toRadius: 1200,
            stops: [
              {offset: 0, color: 'rgba(3,6,12,0)'},
              {offset: 1, color: 'rgba(3,6,12,0.8)'},
            ],
          })
        }
      />
    </>,
  );
  return grid;
}

export function unoDrift(grid: Reference<Node>, seconds = 20) {
  return grid().position([96, 96], seconds, linear);
}

/** Kinetic headline in the series accent. */
export function unoHeadline(text: string, y = -440, size = 64) {
  return new Headline(text, {y, size, accent: UT.copperLight});
}

// ------------------------------------------------------------------ icons
export function CheckIcon(props: {size?: number; color?: string; lw?: number}) {
  const s = props.size ?? 1;
  return (
    <Line
      layout={false}
      points={[[-11 * s, 1 * s], [-4 * s, 9 * s], [12 * s, -9 * s]]}
      stroke={props.color ?? '#ffffff'}
      lineWidth={props.lw ?? 6 * s}
      lineCap={'round'}
      lineJoin={'round'}
    />
  );
}

export function ArrowRightIcon(props: {size?: number; color?: string}) {
  const s = props.size ?? 1;
  const c = props.color ?? '#ffffff';
  return (
    <Node>
      <Line points={[[-12 * s, 0], [11 * s, 0]]} stroke={c} lineWidth={6 * s} lineCap={'round'} />
      <Line points={[[2 * s, -10 * s], [12 * s, 0], [2 * s, 10 * s]]} stroke={c} lineWidth={6 * s} lineCap={'round'} lineJoin={'round'} />
    </Node>
  );
}

export function MagnifierIcon(props: {size?: number; color?: string}) {
  const s = props.size ?? 1;
  const c = props.color ?? '#ffffff';
  return (
    <Node>
      <Circle x={-3 * s} y={-3 * s} size={20 * s} stroke={c} lineWidth={4.5 * s} />
      <Line points={[[5 * s, 5 * s], [12 * s, 12 * s]]} stroke={c} lineWidth={5 * s} lineCap={'round'} />
    </Node>
  );
}

export function PlotterIcon(props: {size?: number; color?: string}) {
  const s = props.size ?? 1;
  const c = props.color ?? '#ffffff';
  return (
    <Line
      points={[[-13 * s, 6 * s], [-6 * s, -6 * s], [0, 4 * s], [6 * s, -9 * s], [13 * s, 2 * s]]}
      stroke={c}
      lineWidth={4 * s}
      lineCap={'round'}
      lineJoin={'round'}
    />
  );
}

export function LockIcon(props: {size?: number; color?: string}) {
  const s = props.size ?? 1;
  const c = props.color ?? UT.text;
  return (
    <Node>
      <Rect y={14 * s} width={72 * s} height={54 * s} radius={10 * s} fill={c} />
      <Circle y={-14 * s} size={[44 * s, 50 * s]} startAngle={180} endAngle={360} stroke={c} lineWidth={9 * s} />
      <Line points={[[-22 * s, -14 * s], [-22 * s, -2 * s]]} stroke={c} lineWidth={9 * s} lineCap={'round'} />
      <Line points={[[22 * s, -14 * s], [22 * s, -2 * s]]} stroke={c} lineWidth={9 * s} lineCap={'round'} />
      <Circle y={12 * s} size={12 * s} fill={UT.deep} />
      <Rect y={20 * s} width={5 * s} height={14 * s} radius={2 * s} fill={UT.deep} />
    </Node>
  );
}

export function TerminalIcon(props: {size?: number; color?: string}) {
  const s = props.size ?? 1;
  const c = props.color ?? UT.text;
  return (
    <Node>
      <Rect width={92 * s} height={70 * s} radius={10 * s} stroke={c} lineWidth={6 * s} />
      <Line points={[[-26 * s, -12 * s], [-10 * s, 2 * s], [-26 * s, 16 * s]]} stroke={c} lineWidth={6 * s} lineCap={'round'} lineJoin={'round'} />
      <Line points={[[0, 16 * s], [24 * s, 16 * s]]} stroke={c} lineWidth={6 * s} lineCap={'round'} />
    </Node>
  );
}

/** Two arrows going opposite ways: a conversation that is "not in sync". */
export function SyncIcon(props: {size?: number; color?: string}) {
  const s = props.size ?? 1;
  const c = props.color ?? UT.text;
  return (
    <Node>
      <Line points={[[-40 * s, -16 * s], [38 * s, -16 * s]]} stroke={c} lineWidth={7 * s} lineCap={'round'} />
      <Line points={[[22 * s, -32 * s], [40 * s, -16 * s], [22 * s, 0]]} stroke={c} lineWidth={7 * s} lineCap={'round'} lineJoin={'round'} />
      <Line points={[[40 * s, 20 * s], [-38 * s, 20 * s]]} stroke={c} lineWidth={7 * s} lineCap={'round'} />
      <Line points={[[-22 * s, 4 * s], [-40 * s, 20 * s], [-22 * s, 36 * s]]} stroke={c} lineWidth={7 * s} lineCap={'round'} lineJoin={'round'} />
    </Node>
  );
}

/** USB-B style plug with a red cross: "no port". */
export function PlugIcon(props: {size?: number; color?: string; cross?: boolean}) {
  const s = props.size ?? 1;
  const c = props.color ?? UT.text;
  return (
    <Node>
      <Line points={[[-70 * s, 0], [-34 * s, 0]]} stroke={c} lineWidth={9 * s} lineCap={'round'} />
      <Rect x={0} width={64 * s} height={64 * s} radius={8 * s} fill={c} />
      <Rect x={44 * s} width={26 * s} height={40 * s} radius={4 * s} stroke={c} lineWidth={7 * s} />
      {props.cross ? (
        <Node x={34 * s} y={-30 * s}>
          <Circle size={50 * s} fill={UT.bad} />
          <Line points={[[-10 * s, -10 * s], [10 * s, 10 * s]]} stroke={'#fff'} lineWidth={7 * s} lineCap={'round'} />
          <Line points={[[10 * s, -10 * s], [-10 * s, 10 * s]]} stroke={'#fff'} lineWidth={7 * s} lineCap={'round'} />
        </Node>
      ) : null}
    </Node>
  );
}

export function QuestionMark(props: {size?: number; color?: string}) {
  return (
    <Txt text={'?'} fontFamily={FONT.ui} fontWeight={900} fontSize={props.size ?? 120} fill={props.color ?? UT.copperLight} />
  );
}

// ------------------------------------------------------------------ chips
export function Chip(props: {
  refNode?: Reference<Rect>;
  text: string;
  color?: string;
  size?: number;
  x?: number;
  y?: number;
  mono?: boolean;
  hidden?: boolean;
  solid?: boolean;
}) {
  const col = props.color ?? UT.copperLight;
  return (
    <Rect
      ref={props.refNode}
      x={props.x ?? 0}
      y={props.y ?? 0}
      layout
      alignItems="center"
      padding={[10, 26]}
      radius={40}
      fill={props.solid ? col : col + '26'}
      stroke={col}
      lineWidth={3}
      opacity={props.hidden ? 0 : 1}
      scale={props.hidden ? 0.5 : 1}
    >
      <Txt
        text={props.text}
        fontFamily={props.mono ? FONT.code : FONT.ui}
        fontWeight={700}
        fontSize={props.size ?? 38}
        fill={props.solid ? UT.deep : col}
      />
    </Rect>
  );
}

// ------------------------------------------------------------------ callout
export class Callout {
  public readonly root = createRef<Node>();
  public readonly arrow = createRef<Line>();
  public readonly label = createRef<Rect>();

  public constructor(
    private readonly o: {
      label: string;
      at: [number, number];
      to: [number, number];
      size?: number;
      color?: string;
    },
  ) {}

  public node() {
    const size = this.o.size ?? 46;
    const col = this.o.color ?? UT.copperLight;
    const [ax, ay] = this.o.at;
    const [tx, ty] = this.o.to;
    const w = this.o.label.length * size * 0.6 + 56;
    const h = size * 1.2 + 22;
    const dx = tx - ax;
    const dy = ty - ay;
    const len = Math.hypot(dx, dy) || 1;
    const ux = dx / len;
    const uy = dy / len;
    const t = Math.min(Math.abs(ux) > 1e-6 ? w / 2 / Math.abs(ux) : 1e9, Math.abs(uy) > 1e-6 ? h / 2 / Math.abs(uy) : 1e9);
    const sx = ax + ux * (t + 6);
    const sy = ay + uy * (t + 6);
    const ex = tx - ux * 6;
    const ey = ty - uy * 6;
    return (
      <Node ref={this.root} opacity={0}>
        <Line
          ref={this.arrow}
          points={[[sx, sy], [ex, ey]]}
          stroke={col}
          lineWidth={9}
          lineCap={'round'}
          endArrow
          arrowSize={24}
          end={0}
          shadowColor={'rgba(0,0,0,0.6)'}
          shadowBlur={10}
        />
        <Rect
          ref={this.label}
          x={ax}
          y={ay}
          layout
          alignItems="center"
          padding={[11, 28]}
          radius={14}
          fill={col}
          stroke={UT.deep}
          lineWidth={4}
          shadowColor={'rgba(0,0,0,0.55)'}
          shadowBlur={18}
          shadowOffsetY={6}
        >
          <Txt text={this.o.label} fontFamily={FONT.ui} fontWeight={900} fontSize={size} fill={UT.deep} />
        </Rect>
      </Node>
    );
  }

  public *in(): ThreadGenerator {
    this.label().scale(0.6);
    yield* all(
      this.root().opacity(1, 0.15),
      this.label().scale(1, 0.32, easeOutBack),
      this.arrow().end(1, 0.3, easeOutCubic),
    );
  }

  public *out(): ThreadGenerator {
    yield* all(this.root().opacity(0, 0.22), this.label().scale(0.85, 0.22, easeInCubic));
  }
}

// ------------------------------------------------------------------ cursor
export class Cursor {
  public readonly root = createRef<Node>();
  public readonly ring = createRef<Circle>();

  public constructor(private readonly o: {x?: number; y?: number} = {}) {}

  public node() {
    return (
      <Node ref={this.root} x={this.o.x ?? 0} y={this.o.y ?? 0} opacity={0} zIndex={50}>
        <Circle ref={this.ring} size={20} stroke={UT.copperLight} lineWidth={6} opacity={0} />
        <Line
          points={[[0, 0], [0, 30], [8, 23], [14, 36], [20, 33], [14, 21], [24, 21]]}
          closed
          fill={'#ffffff'}
          stroke={'#10151f'}
          lineWidth={3}
          lineJoin={'round'}
          shadowColor={'rgba(0,0,0,0.5)'}
          shadowBlur={8}
        />
      </Node>
    );
  }

  public *show(at?: [number, number]): ThreadGenerator {
    if (at) this.root().position(at);
    yield* this.root().opacity(1, 0.2);
  }

  public *to(p: [number, number] | Vector2, dur = 0.7): ThreadGenerator {
    yield* this.root().position(p as any, dur, easeInOutCubic);
  }

  public *click(): ThreadGenerator {
    this.ring().size(20);
    this.ring().opacity(1);
    yield* all(
      this.root().scale(0.85, 0.08).to(1, 0.14),
      this.ring().size(90, 0.35, easeOutCubic),
      this.ring().opacity(0, 0.35),
    );
  }
}

// ------------------------------------------------------------------ drop list
export interface DropRow {
  label: string;
  bold?: boolean;
  sep?: boolean;
  more?: boolean; // submenu arrow
  dim?: boolean;
}

/** Dropdown / menu. (x, y) = top-left corner in view coordinates. */
export class DropList {
  public readonly root = createRef<Node>();
  public readonly bg = createRef<Rect>();
  public readonly rowBg: Reference<Rect>[] = [];
  public readonly rowTxt: Reference<Txt>[] = [];
  public readonly ys: number[] = [];
  public readonly height: number;
  private readonly fs: number;
  private readonly rh: number;

  public constructor(
    private readonly o: {x: number; y: number; w: number; rows: DropRow[]; rowH?: number; fs?: number},
  ) {
    this.rh = o.rowH ?? 46;
    this.fs = o.fs ?? 24;
    let y = 6;
    o.rows.forEach(r => {
      this.ys.push(y);
      y += r.sep ? 14 : this.rh;
      this.rowBg.push(createRef<Rect>());
      this.rowTxt.push(createRef<Txt>());
    });
    this.height = y + 6;
  }

  /** Centre of row i in view coordinates. */
  public rowCenter(i: number): [number, number] {
    return [this.o.x + this.o.w / 2, this.o.y + this.ys[i] + this.rh / 2];
  }
  public rowLeft(i: number): [number, number] {
    return [this.o.x + 40, this.o.y + this.ys[i] + this.rh / 2];
  }

  public node() {
    const {w, rows} = this.o;
    return (
      <Node ref={this.root} x={this.o.x} y={this.o.y} opacity={0} zIndex={20}>
        <Rect
          ref={this.bg}
          offset={[-1, -1]}
          width={w}
          height={this.height}
          radius={10}
          fill={'#232a37'}
          stroke={'#4a566e'}
          lineWidth={2}
          shadowColor={'rgba(0,0,0,0.6)'}
          shadowBlur={26}
          shadowOffsetY={10}
        />
        {rows.map((r, i) =>
          r.sep ? (
            <Line points={[[10, this.ys[i] + 7], [w - 10, this.ys[i] + 7]]} stroke={'#46526a'} lineWidth={2} />
          ) : (
            <Node>
              <Rect
                ref={this.rowBg[i]}
                offset={[-1, -1]}
                x={6}
                y={this.ys[i]}
                width={w - 12}
                height={this.rh}
                radius={7}
                fill={UT.pcb}
                opacity={0}
              />
              <Txt
                ref={this.rowTxt[i]}
                x={20}
                y={this.ys[i] + this.rh / 2}
                offsetX={-1}
                text={r.label}
                fontFamily={FONT.ui}
                fontWeight={r.bold ? 800 : 500}
                fontSize={this.fs}
                fill={r.dim ? UT.dim : '#eef2f8'}
              />
              {r.more ? (
                <Line
                  points={[[w - 30, this.ys[i] + this.rh / 2 - 7], [w - 22, this.ys[i] + this.rh / 2], [w - 30, this.ys[i] + this.rh / 2 + 7]]}
                  stroke={UT.dim}
                  lineWidth={3}
                  lineCap={'round'}
                  lineJoin={'round'}
                />
              ) : null}
            </Node>
          ),
        )}
      </Node>
    );
  }

  public *open(dur = 0.25): ThreadGenerator {
    this.root().opacity(0);
    yield* all(this.root().opacity(1, dur));
  }
  public *close(dur = 0.2): ThreadGenerator {
    yield* this.root().opacity(0, dur);
  }
  /** Highlight row i (hover / selected). */
  public *hover(i: number, dur = 0.12): ThreadGenerator {
    yield* all(...this.rowBg.map((b, k) => (b() ? b().opacity(k === i ? 1 : 0, dur) : waitFor(0))));
  }
}

// ------------------------------------------------------------------ board icon
/** Generic Uno-style board: blue PCB, silver USB-B, black chip. `led` glows. */
export class BoardIcon {
  public readonly root = createRef<Node>();
  public readonly led = createRef<Circle>();
  public readonly ledGlow = createRef<Circle>();
  public readonly usb = createRef<Node>();

  public constructor(private readonly o: {x?: number; y?: number; scale?: number; label?: string} = {}) {}

  public node() {
    return (
      <Node ref={this.root} x={this.o.x ?? 0} y={this.o.y ?? 0} scale={this.o.scale ?? 1}>
        <Rect width={340} height={236} radius={16} fill={UT.pcb} stroke={'#0a4f77'} lineWidth={5} />
        {[0, 1, 2, 3].map(i => (
          <Circle x={-150 + (i % 2) * 300} y={-96 + Math.floor(i / 2) * 192} size={18} fill={UT.deep} />
        ))}
        <Node ref={this.usb} x={-178} y={-52}>
          <Rect width={88} height={88} radius={6} fill={UT.metal} stroke={'#8993a3'} lineWidth={3} />
          <Rect width={52} height={52} radius={4} fill={'#6e7787'} />
        </Node>
        <Rect x={-170} y={62} width={76} height={80} radius={6} fill={'#161b24'} />
        <Rect x={-6} y={4} width={170} height={54} radius={5} fill={'#10141c'} />
        <Txt x={-6} y={4} text={'ATMEGA328P'} fontFamily={FONT.code} fontSize={17} fill={'#6f7a8e'} />
        <Rect x={20} y={-104} width={230} height={16} radius={3} fill={'#10141c'} />
        <Rect x={20} y={104} width={230} height={16} radius={3} fill={'#10141c'} />
        <Circle ref={this.ledGlow} x={120} y={-58} size={60} fill={'rgba(255,200,80,0.0)'} />
        <Circle ref={this.led} x={120} y={-58} size={16} fill={'#5a4a2a'} stroke={'#c9a64e'} lineWidth={2} />
        <Txt x={120} y={-36} text={'L'} fontFamily={FONT.code} fontWeight={700} fontSize={20} fill={UT.text} />
        <Circle x={52} y={-58} size={14} fill={UT.ok} />
        <Txt x={52} y={-36} text={'ON'} fontFamily={FONT.code} fontWeight={700} fontSize={16} fill={UT.text} />
      </Node>
    );
  }

  public *setLed(on: boolean, dur = 0.1): ThreadGenerator {
    yield* all(
      this.led().fill(on ? '#ffd24a' : '#5a4a2a', dur),
      this.ledGlow().fill(on ? 'rgba(255,200,80,0.45)' : 'rgba(255,200,80,0)', dur),
    );
  }
}

// ------------------------------------------------------------------ browser
export function BrowserFrame(props: {
  refNode?: Reference<Rect>;
  x?: number;
  y?: number;
  w: number;
  h: number;
  url: string;
  urlRef?: Reference<Txt>;
  urlBoxRef?: Reference<Rect>;
  children?: any;
}) {
  const bar = 62;
  return (
    <Rect
      ref={props.refNode}
      x={props.x ?? 0}
      y={props.y ?? 0}
      width={props.w}
      height={props.h}
      radius={18}
      fill={'#f4f6fa'}
      stroke={UT.line}
      lineWidth={3}
      shadowColor={'rgba(0,0,0,0.55)'}
      shadowBlur={36}
      shadowOffsetY={14}
      clip
    >
      <Rect y={-props.h / 2 + bar / 2} width={props.w} height={bar} fill={'#dfe4ec'} />
      {[0, 1, 2].map(i => (
        <Circle x={-props.w / 2 + 34 + i * 28} y={-props.h / 2 + bar / 2} size={15} fill={['#ff5f57', '#febc2e', '#28c840'][i]} />
      ))}
      <Rect ref={props.urlBoxRef} x={20} y={-props.h / 2 + bar / 2} width={props.w * 0.56} height={40} radius={20} fill={'#ffffff'} stroke={'#c3cad6'} lineWidth={2} />
      <Txt
        ref={props.urlRef}
        x={20 - props.w * 0.28 + 24}
        y={-props.h / 2 + bar / 2}
        offsetX={-1}
        text={props.url}
        fontFamily={FONT.ui}
        fontWeight={600}
        fontSize={24}
        fill={'#2a3345'}
      />
      <Node y={bar / 2}>{props.children}</Node>
    </Rect>
  );
}

// ------------------------------------------------------------------ countdown
export class Countdown {
  public readonly root = createRef<Node>();
  public readonly ring = createRef<Circle>();
  public readonly num = createRef<Txt>();

  public constructor(private readonly o: {x?: number; y?: number; r?: number} = {}) {}

  public node() {
    const r = this.o.r ?? 80;
    return (
      <Node ref={this.root} x={this.o.x ?? 0} y={this.o.y ?? 0} opacity={0}>
        <Circle size={r * 2} stroke={UT.navy} lineWidth={16} />
        <Circle ref={this.ring} size={r * 2} stroke={UT.copperLight} lineWidth={16} startAngle={-90} endAngle={270} lineCap={'round'} />
        <Txt ref={this.num} text={'3'} fontFamily={FONT.ui} fontWeight={900} fontSize={r * 1.1} fill={UT.text} />
      </Node>
    );
  }

  /** The ring empties over `seconds`; the number counts down. */
  public *run(seconds = 3): ThreadGenerator {
    yield* this.root().opacity(1, 0.2);
    this.ring().startAngle(-90);
    const ticks = [];
    for (let s = seconds; s >= 1; s--) {
      this.num().text(String(s));
      ticks.push(s);
      yield* all(this.ring().startAngle(-90 + (360 * (seconds - s + 1)) / seconds, 1, linear), this.num().scale(1.25, 0.12).to(1, 0.3), waitFor(1));
    }
  }
}

// ------------------------------------------------------------------ IDE window
const ADV = 0.55; // Consolas advance in em

export interface IdeOpts {
  /** sketch name shown in the title bar and tab (without .ino) */
  sketch?: string;
  /** code text */
  code?: string;
  /** code font size (line height = 1.18 x) */
  fs?: number;
  /** toolbar board selector */
  board?: {name: string; port?: string; bold?: boolean};
  status?: string;
  consoleText?: string;
  /** show the Serial Monitor tab and open it */
  monitor?: boolean;
  baud?: string;
}

export const DEFAULT_SKETCH = `void setup() {
  // put your setup code here, to run once:

}

void loop() {
  // put your main code here, to run repeatedly:

}`;

export class IdeWindow {
  public readonly root = createRef<Rect>();
  public readonly edit = createRef<Rect>();
  public readonly codeNode = createRef<Code>();
  public readonly gutter = createRef<Txt>();
  public readonly band = createRef<Rect>();
  public readonly titleTxt = createRef<Txt>();
  public readonly tabTxt = createRef<Txt>();
  public readonly verify = createRef<Circle>();
  public readonly upload = createRef<Circle>();
  public readonly boardBox = createRef<Rect>();
  public readonly boardName = createRef<Txt>();
  public readonly boardPort = createRef<Txt>();
  public readonly serialBtn = createRef<Circle>();
  public readonly consoleTxt = createRef<Txt>();
  public readonly progress = createRef<Rect>();
  public readonly outBody = createRef<Node>();
  public readonly monBody = createRef<Node>();
  public readonly monTab = createRef<Rect>();
  public readonly outTab = createRef<Rect>();
  public readonly monTxt = createRef<Txt>();
  public readonly baudTxt = createRef<Txt>();
  public readonly baudBox = createRef<Rect>();
  public readonly toast = createRef<Rect>();
  public readonly statusTxt = createRef<Txt>();
  public readonly menuItems: Record<string, Reference<Rect>> = {};

  public fs: number;
  public lh: number;
  private codeLines: string[];

  public constructor(private readonly o: IdeOpts = {}) {
    this.fs = o.fs ?? 26;
    this.lh = Math.round(this.fs * 1.18);
    this.codeLines = (o.code ?? DEFAULT_SKETCH).split('\n');
    ['File', 'Edit', 'Sketch', 'Tools', 'Help'].forEach(n => (this.menuItems[n] = createRef<Rect>()));
  }

  // ----- coordinates in VIEW space (the window sits at y = WY)
  public get pos() {
    return {
      verify: [-806, -336 + WY] as [number, number],
      upload: [-738, -336 + WY] as [number, number],
      board: [-470, -336 + WY] as [number, number],
      boardBottomLeft: [-690, -311 + WY] as [number, number],
      serial: [810, -336 + WY] as [number, number],
      editorCenter: [28, -26 + WY] as [number, number],
      consoleTop: [-830, 248 + WY] as [number, number],
      baud: [640, 276 + WY] as [number, number],
      toast: [600, 322 + WY] as [number, number],
      menu: (name: string): [number, number] => {
        const xs: Record<string, number> = {File: -822, Edit: -754, Sketch: -672, Tools: -586, Help: -514};
        return [xs[name], -389 + WY];
      },
      menuBottom: -372 + WY,
    };
  }
  /** View x of a code column (monospace). */
  public colX(col: number): number {
    return -694 + col * ADV * this.fs;
  }
  /** View y of the centre of code line i. */
  public lineY(i: number): number {
    return -266 + i * this.lh + this.lh / 2 + WY;
  }
  public get lines(): string[] {
    return this.codeLines;
  }
  /** Column range [c0, c1) of `text` on line i (first match). */
  public findCols(i: number, text: string): [number, number] {
    const c = this.codeLines[i].indexOf(text);
    return [c, c + text.length];
  }
  /** View-space box of `text` on line i: [cx, cy, w, h]. */
  public spanBox(i: number, text: string): [number, number, number, number] {
    const [c0, c1] = this.findCols(i, text);
    const w = (c1 - c0) * ADV * this.fs;
    return [this.colX(c0) + w / 2, this.lineY(i), w, this.lh];
  }

  public node() {
    const o = this.o;
    const b = o.board ?? {name: 'Select Board'};
    const fs = this.fs;
    const lh = this.lh;
    const nums = this.codeLines.map((_, i) => String(i + 1)).join('\n');
    const menuX: Record<string, [number, number]> = {File: [-850, 56], Edit: [-790, 56], Sketch: [-716, 78], Tools: [-624, 74], Help: [-546, 60]};
    return (
      <Rect
        ref={this.root}
        y={WY}
        width={IW}
        height={IH}
        radius={14}
        fill={P.win}
        stroke={P.border}
        lineWidth={3}
        shadowColor={'rgba(0,0,0,0.6)'}
        shadowBlur={40}
        shadowOffsetY={16}
        clip
      >
        {/* ---- title bar */}
        <Rect y={-423} width={IW} height={34} fill={'#161a22'} />
        <Txt
          ref={this.titleTxt}
          y={-423}
          text={`${o.sketch ?? 'sketch_nov30a'} | Arduino IDE 2.3.11`}
          fontFamily={FONT.ui}
          fontSize={17}
          fill={'#a9b4c6'}
        />
        <Line points={[[IW / 2 - 118, -423], [IW / 2 - 100, -423]]} stroke={'#a9b4c6'} lineWidth={2} />
        <Rect x={IW / 2 - 66} y={-423} width={14} height={14} stroke={'#a9b4c6'} lineWidth={2} />
        <Line points={[[IW / 2 - 34, -430], [IW / 2 - 20, -416]]} stroke={'#a9b4c6'} lineWidth={2} />
        <Line points={[[IW / 2 - 20, -430], [IW / 2 - 34, -416]]} stroke={'#a9b4c6'} lineWidth={2} />

        {/* ---- menu bar */}
        <Rect y={-389} width={IW} height={34} fill={P.chrome} />
        {Object.entries(menuX).map(([n, [x0, w]]) => (
          <Rect ref={this.menuItems[n]} x={x0 + w / 2} y={-389} width={w} height={28} radius={5} fill={P.menuHover} opacity={0} />
        ))}
        {Object.entries(menuX).map(([n, [x0, w]]) => (
          <Txt x={x0 + w / 2} y={-389} text={n} fontFamily={FONT.ui} fontSize={19} fill={'#d6dce8'} />
        ))}

        {/* ---- toolbar */}
        <Rect y={-336} width={IW} height={72} fill={P.toolbar} />
        <Line points={[[-IW / 2, -300], [IW / 2, -300]]} stroke={'#11151b'} lineWidth={2} />
        <Circle ref={this.verify} x={-806} y={-336} size={50} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={3}>
          <CheckIcon size={1} />
        </Circle>
        <Circle ref={this.upload} x={-738} y={-336} size={50} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={3}>
          <ArrowRightIcon size={1} />
        </Circle>
        <Rect ref={this.boardBox} x={-470} y={-336} width={440} height={58} radius={8} fill={P.input} stroke={'#46526a'} lineWidth={2}>
          <Txt
            ref={this.boardName}
            x={-204}
            y={b.port ? -12 : 0}
            offsetX={-1}
            text={b.name}
            fontFamily={FONT.ui}
            fontWeight={b.bold ? 800 : 500}
            fontSize={26}
            fill={b.port || b.bold ? '#ffffff' : UT.dim}
          />
          <Txt
            ref={this.boardPort}
            x={-204}
            y={15}
            offsetX={-1}
            text={b.port ?? ''}
            fontFamily={FONT.ui}
            fontWeight={b.bold ? 700 : 400}
            fontSize={19}
            fill={b.bold ? '#d6dce8' : UT.dim}
          />
          <Line points={[[190, -4], [200, 6], [210, -4]]} stroke={UT.dim} lineWidth={3} lineCap={'round'} lineJoin={'round'} />
        </Rect>
        <Circle x={744} y={-336} size={46} fill={'#323b4d'}>
          <PlotterIcon size={1} color={'#cfd7e5'} />
        </Circle>
        <Circle ref={this.serialBtn} x={810} y={-336} size={50} fill={'#323b4d'} stroke={'#4a566e'} lineWidth={2}>
          <MagnifierIcon size={1} color={'#ffffff'} />
        </Circle>

        {/* ---- sidebar */}
        <Rect x={-822} y={57} width={56} height={724} fill={P.sidebar} />
        <Rect x={-848} y={-262} width={4} height={50} fill={UT.copperLight} />
        {/* sketchbook folder */}
        <Node x={-822} y={-237}>
          <Rect y={4} width={30} height={22} radius={3} stroke={'#dfe6f2'} lineWidth={3} />
          <Rect x={-7} y={-9} width={14} height={7} radius={2} fill={'#dfe6f2'} />
        </Node>
        {/* boards */}
        <Node x={-822} y={-173}>
          <Rect width={28} height={28} radius={3} stroke={'#8c9ab0'} lineWidth={3} />
          <Rect width={10} height={10} fill={'#8c9ab0'} />
        </Node>
        {/* library */}
        <Node x={-822} y={-109}>
          <Rect x={-9} width={8} height={30} fill={'#8c9ab0'} />
          <Rect x={2} width={8} height={30} fill={'#8c9ab0'} />
          <Rect x={13} y={2} width={8} height={30} fill={'#8c9ab0'} rotation={-14} />
        </Node>
        {/* search */}
        <Node x={-822} y={-45}>
          <MagnifierIcon size={1.1} color={'#8c9ab0'} />
        </Node>

        {/* ---- editor tab strip + editor */}
        <Rect x={28} y={-283} width={1644} height={34} fill={P.chrome} />
        <Rect x={-690} y={-283} width={200} height={34} fill={P.editor} />
        <Rect x={-690} y={-299} width={200} height={3} fill={UT.copperLight} />
        <Txt ref={this.tabTxt} x={-690} y={-283} text={`${o.sketch ?? 'sketch_nov30a'}.ino`} fontFamily={FONT.ui} fontSize={18} fill={'#ffffff'} />
        <Rect ref={this.edit} x={28} y={-26} width={1644} height={480} fill={P.editor} clip>
          <Rect ref={this.band} x={0} y={-240 + lh / 2} width={1644} height={lh} fill={'rgba(240,168,103,0.20)'} opacity={0} />
          <Rect ref={this.bandEdge} x={-822 + 3} y={-240 + lh / 2} width={6} height={lh} fill={UT.copperLight} opacity={0} />
          <Txt
            ref={this.gutter}
            x={-822 + 84}
            y={-240}
            offset={[1, -1]}
            text={nums}
            fontFamily={FONT.code}
            fontSize={fs}
            lineHeight={lh}
            textAlign={'right'}
            fill={P.gutter}
          />
          <Code
            ref={this.codeNode}
            x={-822 + 128}
            y={-240}
            offset={[-1, -1]}
            highlighter={arduino}
            fontFamily={FONT.code}
            fontSize={fs}
            lineHeight={lh}
            code={this.codeLines.join('\n')}
          />
        </Rect>

        {/* ---- bottom panel */}
        <Rect x={0} y={314} width={IW} height={200} fill={P.panel} />
        <Rect y={231} width={IW} height={34} fill={P.chrome} />
        <Line points={[[-IW / 2, 214], [IW / 2, 214]]} stroke={'#0c0f14'} lineWidth={3} />
        <Rect ref={this.outTab} x={-770} y={231} width={110} height={34} fill={P.panel} />
        <Txt x={-770} y={231} text={'Output'} fontFamily={FONT.ui} fontSize={18} fill={'#ffffff'} />
        <Rect ref={this.monTab} x={-610} y={231} width={190} height={34} fill={P.panel} opacity={0} />
        <Txt x={-610} y={231} text={'Serial Monitor'} fontFamily={FONT.ui} fontSize={18} fill={'#ffffff'} opacity={() => this.monTab().opacity()} />
        <Rect ref={this.progress} x={-IW / 2} y={249} offsetX={-1} width={0} height={3} fill={UT.pcbLight} />

        <Node ref={this.outBody}>
          <Txt
            ref={this.consoleTxt}
            x={-826}
            y={262}
            offset={[-1, -1]}
            text={o.consoleText ?? ''}
            fontFamily={FONT.code}
            fontSize={28}
            lineHeight={36}
            fill={'#d6dce8'}
          />
        </Node>

        <Node ref={this.monBody} opacity={0}>
          <Rect x={-290} y={276} width={1100} height={40} radius={6} fill={P.input} stroke={'#3a4458'} lineWidth={2} />
          <Txt x={-830} y={276} offsetX={-1} text={"Message (Enter to send message to 'Arduino Uno' on 'COM3')"} fontFamily={FONT.ui} fontSize={19} fill={'#6f7a8e'} />
          <Rect x={420} y={276} width={150} height={40} radius={6} fill={P.input} stroke={'#3a4458'} lineWidth={2} />
          <Txt x={420} y={276} text={'New Line'} fontFamily={FONT.ui} fontSize={19} fill={'#d6dce8'} />
          <Rect ref={this.baudBox} x={640} y={276} width={170} height={40} radius={6} fill={P.input} stroke={'#3a4458'} lineWidth={2} />
          <Txt ref={this.baudTxt} x={640} y={276} text={o.baud ?? '9600 baud'} fontFamily={FONT.ui} fontWeight={700} fontSize={19} fill={'#ffffff'} />
          <Txt
            ref={this.monTxt}
            x={-826}
            y={302}
            offset={[-1, -1]}
            text={''}
            fontFamily={FONT.code}
            fontSize={24}
            lineHeight={27}
            fill={'#d6dce8'}
          />
        </Node>

        {/* ---- status bar */}
        <Rect y={427} width={IW} height={26} fill={P.status} />
        <Txt
          ref={this.statusTxt}
          x={IW / 2 - 24}
          y={427}
          offsetX={1}
          text={o.status ?? ''}
          fontFamily={FONT.ui}
          fontSize={16}
          fill={'#d6dce8'}
        />

        {/* ---- toast */}
        <Rect ref={this.toast} x={600} y={352} width={440} height={76} radius={10} fill={'#2d3546'} stroke={UT.ok} lineWidth={3} opacity={0} shadowColor={'rgba(0,0,0,0.6)'} shadowBlur={22} shadowOffsetY={8}>
          <Circle x={-176} size={36} fill={UT.ok}>
            <CheckIcon size={0.75} color={UT.deep} />
          </Circle>
          <Txt x={-140} offsetX={-1} text={'Done uploading.'} fontFamily={FONT.ui} fontWeight={600} fontSize={26} fill={'#ffffff'} />
        </Rect>
      </Rect>
    );
  }
  private readonly bandEdge = createRef<Rect>();

  // ----- state helpers
  /** Replace the code instantly (no animation). */
  public setCode(code: string) {
    this.codeLines = code.split('\n');
    this.codeNode().code(code);
    this.gutter().text(this.codeLines.map((_, i) => String(i + 1)).join('\n'));
  }
  /** Morph the code to new text. */
  public *morphCode(code: string, dur = 1): ThreadGenerator {
    this.codeLines = code.split('\n');
    this.gutter().text(this.codeLines.map((_, i) => String(i + 1)).join('\n'));
    yield* this.codeNode().code(code, dur);
  }
  public setBoard(name: string, port?: string, bold = false) {
    this.boardName().text(name);
    this.boardPort().text(port ?? '');
    this.boardName().y(port ? -12 : 0);
    this.boardName().fontWeight(bold ? 800 : 500);
    this.boardPort().fontWeight(bold ? 700 : 400);
    this.boardName().fill(port || bold ? '#ffffff' : UT.dim);
    this.boardPort().fill(bold ? '#d6dce8' : UT.dim);
  }
  public setTitle(sketch: string) {
    this.titleTxt().text(`${sketch} | Arduino IDE 2.3.11`);
    this.tabTxt().text(`${sketch}.ino`);
  }
  /** Highlight lines a..b (0-based, inclusive) with the copper band. */
  public *hl(a: number, b = a, dur = 0.25, dim = true): ThreadGenerator {
    const h = (b - a + 1) * this.lh;
    const y = -240 + a * this.lh + h / 2;
    const first = this.band().opacity() < 0.05;
    if (first) {
      this.band().y(y);
      this.band().height(h);
      this.bandEdge().y(y);
      this.bandEdge().height(h);
    }
    yield* all(
      this.band().opacity(1, dur),
      this.bandEdge().opacity(1, dur),
      this.band().y(y, dur, easeInOutCubic),
      this.band().height(h, dur, easeInOutCubic),
      this.bandEdge().y(y, dur, easeInOutCubic),
      this.bandEdge().height(h, dur, easeInOutCubic),
      dim ? this.codeNode().selection(lines(a, b), dur) : waitFor(dur),
    );
  }
  public *hlOff(dur = 0.25): ThreadGenerator {
    yield* all(this.band().opacity(0, dur), this.bandEdge().opacity(0, dur), this.codeNode().selection(DEFAULT, dur));
  }
  /** A rounded box around `text` on line i (edit-area child, starts hidden). */
  public box(i: number, text: string, color: string = UT.copperLight): Reference<Rect> {
    const [c0, c1] = this.findCols(i, text);
    const w = (c1 - c0) * ADV * this.fs + 14;
    const ref = createRef<Rect>();
    this.edit().add(
      <Rect
        ref={ref}
        x={-822 + 128 + ((c0 + c1) / 2) * ADV * this.fs}
        y={-240 + i * this.lh + this.lh / 2}
        width={w}
        height={this.lh + 6}
        radius={7}
        stroke={color}
        lineWidth={4}
        fill={color + '30'}
        opacity={0}
        scale={1.25}
      />,
    );
    return ref;
  }
  public *showBox(r: Reference<Rect> | Rect, dur = 0.25): ThreadGenerator {
    const n = typeof r === 'function' ? r() : r;
    yield* all(n.opacity(1, dur * 0.7), n.scale(1, dur, easeOutBack));
  }
  /** Scale-pulse a node (button press). */
  public *pulse(n: Node, k = 1.22): ThreadGenerator {
    yield* n.scale(k, 0.1).to(1, 0.2, easeOutBack);
  }
  public *hoverMenu(name: string, on = true, dur = 0.12): ThreadGenerator {
    yield* this.menuItems[name]().opacity(on ? 1 : 0, dur);
  }
  public *setConsole(text: string, color?: string): ThreadGenerator {
    this.consoleTxt().text(text);
    if (color) this.consoleTxt().fill(color);
    yield* waitFor(0);
  }
  public *runProgress(dur: number): ThreadGenerator {
    this.progress().width(0);
    yield* this.progress().width(IW, dur, linear);
    yield* this.progress().opacity(0, 0.2);
    this.progress().opacity(1);
    this.progress().width(0);
  }
  public *showToast(dur = 0.3): ThreadGenerator {
    this.toast().y(362);
    yield* all(this.toast().opacity(1, dur), this.toast().y(322, dur, easeOutCubic));
  }
  public *hideToast(dur = 0.25): ThreadGenerator {
    yield* this.toast().opacity(0, dur);
  }
  /** Open the Serial Monitor tab: bottom panel becomes the monitor. */
  public *openMonitor(dur = 0.3): ThreadGenerator {
    yield* all(this.monTab().opacity(1, dur), this.outBody().opacity(0, dur), this.monBody().opacity(1, dur), this.outTab().fill('#1e2430', dur));
  }
  /** Instant version of openMonitor (scene starts with the monitor open). */
  public setMonitorOpen() {
    this.monTab().opacity(1);
    this.outBody().opacity(0);
    this.monBody().opacity(1);
    this.outTab().fill('#1e2430');
  }
  public monitorLines(...ls: string[]) {
    this.monTxt().text(ls.join('\n'));
  }
}

/** Transition: the window slides/pops in. */
/**
 * Phone-readable code: wrap everything already in the view (except `keep`, e.g. the backdrop grid) in a Camera,
 * so a scene can push in on the lines being explained. Call it after the scene's nodes are added.
 */
export function codeCam(view: View2D, keep: Reference<Node>[] = []): Reference<Node> {
  // a plain wrapper Node (not <Camera>): its transform is part of every child's world matrix, so cached nodes
  // (shadows, glows) stay correct
  const cam = createRef<Node>();
  const kids = view.children().filter(c => !keep.some(k => k() === c));
  view.add(<Node ref={cam} />);
  kids.forEach(k => k.remove());
  cam().add(kids);
  return cam;
}

/**
 * Push in on code lines a..b. The left edge of the frame sits just left of the line numbers (unless `cx` is
 * given); y centres the lines. `zoom` 1.6 turns a 28 px code font into ~45 px on screen.
 */
export function* focusLines(cam: Reference<Node>, ide: IdeWindow, a: number, b = a, zoom = 1.6, dur = 0.7, cx?: number, dy = 0): ThreadGenerator {
  const hw = 960 / zoom, hh = 540 / zoom;
  const x = cx ?? -790 + hw;
  const top = -540 + hh, bot = 540 - hh;
  const y = Math.min(bot, Math.max(top, (ide.lineY(a) + ide.lineY(b)) / 2 + dy));
  yield* all(cam().scale(zoom, dur, easeInOutCubic), cam().position([-x * zoom, -y * zoom], dur, easeInOutCubic));
}

/** Push in on any point of the window (view coordinates), clamped so the frame never leaves the 1920x1080 canvas. */
export function* focusAt(cam: Reference<Node>, x: number, y: number, zoom = 1.6, dur = 0.7): ThreadGenerator {
  const hw = 960 / zoom, hh = 540 / zoom;
  const cx = Math.min(960 - hw, Math.max(-960 + hw, x));
  const cy = Math.min(540 - hh, Math.max(-540 + hh, y));
  yield* all(cam().scale(zoom, dur, easeInOutCubic), cam().position([-cx * zoom, -cy * zoom], dur, easeInOutCubic));
}

/** Back to the full window. */
export function* focusReset(cam: Reference<Node>, dur = 0.6): ThreadGenerator {
  yield* all(cam().scale(1, dur, easeInOutCubic), cam().position([0, 0], dur, easeInOutCubic));
}

export function* windowIn(ide: IdeWindow, dur = 0.5): ThreadGenerator {
  ide.root().opacity(0);
  ide.root().scale(0.94);
  yield* all(ide.root().opacity(1, dur * 0.7), ide.root().scale(1, dur, easeOutBack));
}

export const SAFE = {bottom: 410};
export {H, W};

// ------------------------------------------------------------------ misc visuals
/** Generic application icon (rounded square with a little chip glyph). */
export function AppIcon(props: {refNode?: Reference<Node>; x?: number; y?: number; size?: number}) {
  const s = (props.size ?? 160) / 160;
  return (
    <Node ref={props.refNode} x={props.x ?? 0} y={props.y ?? 0} scale={s}>
      <Rect width={160} height={160} radius={36} fill={UT.pcb} stroke={UT.pcbLight} lineWidth={5} shadowColor={'rgba(0,0,0,0.45)'} shadowBlur={20} shadowOffsetY={8} />
      <Rect width={64} height={64} radius={8} fill={UT.deep} />
      {[-18, 0, 18].map(k => (
        <Node>
          <Line points={[[k, -32], [k, -48]]} stroke={UT.metal} lineWidth={6} lineCap={'round'} />
          <Line points={[[k, 32], [k, 48]]} stroke={UT.metal} lineWidth={6} lineCap={'round'} />
          <Line points={[[-32, k], [-48, k]]} stroke={UT.metal} lineWidth={6} lineCap={'round'} />
          <Line points={[[32, k], [48, k]]} stroke={UT.metal} lineWidth={6} lineCap={'round'} />
        </Node>
      ))}
      <Circle size={22} fill={UT.copperLight} />
    </Node>
  );
}

/** Card with a short list of serial ports ("COM1", "COM5"). */
export class PortCard {
  public readonly root = createRef<Node>();
  public readonly rows: Reference<Rect>[] = [];
  public readonly txts: Reference<Txt>[] = [];
  public constructor(private readonly o: {x?: number; y?: number; w?: number; title: string; ports: string[]; hidden?: number[]}) {
    o.ports.forEach(() => {
      this.rows.push(createRef<Rect>());
      this.txts.push(createRef<Txt>());
    });
  }
  public get rowH() {
    return 84;
  }
  public rowPos(i: number): [number, number] {
    return [this.o.x ?? 0, (this.o.y ?? 0) - 40 + i * (this.rowH + 16) + 30];
  }
  public node() {
    const w = this.o.w ?? 520;
    const n = this.o.ports.length;
    const h = 130 + n * (this.rowH + 16);
    return (
      <Node ref={this.root} x={this.o.x ?? 0} y={this.o.y ?? 0}>
        <Rect y={0} width={w} height={h} radius={20} fill={'#232a37'} stroke={'#4a566e'} lineWidth={3} shadowColor={'rgba(0,0,0,0.55)'} shadowBlur={30} shadowOffsetY={10} />
        <Txt y={-h / 2 + 46} text={this.o.title} fontFamily={FONT.ui} fontWeight={800} fontSize={36} fill={UT.dim} />
        {this.o.ports.map((p, i) => (
          <Rect ref={this.rows[i]} y={-h / 2 + 130 + i * (this.rowH + 16) - 14} width={w - 60} height={this.rowH} radius={14} fill={'#161b24'} stroke={'#46526a'} lineWidth={3} opacity={this.o.hidden?.includes(i) ? 0 : 1}>
            <Txt ref={this.txts[i]} x={-w / 2 + 60} offsetX={-1} text={p} fontFamily={FONT.code} fontWeight={800} fontSize={46} fill={UT.text} />
          </Rect>
        ))}
      </Node>
    );
  }
  public *hide(i: number, dur = 0.4): ThreadGenerator {
    yield* all(this.rows[i]().opacity(0, dur), this.rows[i]().x(40, dur));
  }
  public *show(i: number, dur = 0.4): ThreadGenerator {
    this.rows[i]().x(-40);
    yield* all(this.rows[i]().opacity(1, dur), this.rows[i]().x(0, dur, easeOutBack));
  }
  public *mark(i: number, color: string = UT.copperLight, dur = 0.25): ThreadGenerator {
    yield* all(this.rows[i]().stroke(color, dur), this.rows[i]().fill(color + '30', dur), this.txts[i]().fill(color, dur), this.rows[i]().scale(1.06, 0.12).to(1, 0.25, easeOutBack));
  }
}

/** Generic folder icon. */
export function FolderIcon(props: {refNode?: Reference<Node>; x?: number; y?: number; w?: number; color?: string}) {
  const w = props.w ?? 220;
  const h = w * 0.74;
  const c = props.color ?? UT.pcbLight;
  return (
    <Node ref={props.refNode} x={props.x ?? 0} y={props.y ?? 0}>
      <Rect x={-w * 0.27} y={-h / 2 - 2} width={w * 0.42} height={h * 0.2} radius={[10, 10, 0, 0]} fill={c} />
      <Rect width={w} height={h} radius={14} fill={c} stroke={'#ffffff40'} lineWidth={3} />
    </Node>
  );
}
