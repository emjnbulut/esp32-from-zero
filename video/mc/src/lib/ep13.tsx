/**
 * Shared bits for the Ep13 ("Weather station") Motion Canvas scenes:
 * timing accessor, side tags next to code lines, line selection helpers,
 * pulse dashes (the DHT11's language) and a tiny OLED-style text box.
 *
 * Re-time after a narration change:  node video/mc/tools/timing.mjs ep13
 */
import {Code, Line, Node, Rect, Txt, View2D} from '@motion-canvas/2d';
import {all, createRef, easeOutCubic, Reference, ThreadGenerator} from '@motion-canvas/core';
import data from '../timing/ep13.json';
import {lit, makeTiming, toView} from './ep10';
import {C, FONT} from '../style';

export const timing13 = makeTiming(data, 'ep13');

/** Range of exactly this text (first occurrence). */
export const rng = (code: Code, text: string) => code.findFirstRange(lit(text));

/** Highlight one or more pieces of text in a Code node. */
export function* pick(code: Code, texts: string | string[], dur = 0.25): ThreadGenerator {
  const list = Array.isArray(texts) ? texts : [texts];
  yield* code.selection(list.map(t => rng(code, t)), dur);
}

/** View-space box (centre, left, right) of a piece of code text. */
export function textBox(view: View2D, code: Code, text: string) {
  const b = code.getSelectionBBox(rng(code, text))[0];
  const tl = toView(view, b.topLeft.transformAsPoint(code.localToWorld()));
  const br = toView(view, b.bottomRight.transformAsPoint(code.localToWorld()));
  return {left: tl.x, right: br.x, top: tl.y, bottom: br.y, cx: (tl.x + br.x) / 2, cy: (tl.y + br.y) / 2};
}

/** A label to the right of a code token: line from the token to a pill at x. Starts hidden. */
export function sideTag(
  view: View2D,
  code: Code,
  token: string,
  text: string,
  color: string,
  x: number,
  size = 36,
  halfW = 20,
): Reference<Node> {
  const b = textBox(view, code, token);
  const ref = createRef<Node>();
  const w = text.length * size * 0.5 + 40;
  view.add(
    <Node ref={ref} opacity={0} x={30}>
      <Line points={[[b.right + 8, b.cy], [x - w / 2 - halfW + 20, b.cy]]} stroke={color} lineWidth={4} endArrow arrowSize={12} />
      <Rect x={x} y={b.cy} layout padding={[6, 20]} radius={14} fill={'rgba(13,22,40,0.95)'} stroke={color} lineWidth={3}>
        <Txt text={text} fontFamily={FONT.ui} fontWeight={800} fontSize={size} fill={color} />
      </Rect>
    </Node>,
  );
  return ref;
}

export function* showTag(ref: Reference<Node>): ThreadGenerator {
  yield* all(ref().opacity(1, 0.25), ref().x(0, 0.3, easeOutCubic));
}

/** Short / long pulse dash (the DHT11's data language). */
export const PULSE_SHORT = 26;
export const PULSE_LONG = 66;
export const PULSE_PATTERN = [0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0];

/** Little OLED screen with pixel-font text lines. */
export function OledBox(props: {
  refNode?: Reference<Node>;
  x?: number;
  y?: number;
  w?: number;
  h?: number;
  lines: Reference<Txt>[];
  texts: string[];
  size?: number;
}) {
  const w = props.w ?? 400;
  const h = props.h ?? 170;
  return (
    <Node ref={props.refNode} x={props.x ?? 0} y={props.y ?? 0}>
      <Rect width={w + 24} height={h + 24} radius={16} fill={'#1d3b8a'} />
      <Rect width={w} height={h} radius={6} fill={C.oledBlack} layout direction="column" alignItems="center" justifyContent="center">
        {props.texts.map((t, i) => (
          <Txt ref={props.lines[i]} text={t} fontFamily={FONT.pixel} fontWeight={700} fontSize={props.size ?? 46} fill={C.oledOn} />
        ))}
      </Rect>
    </Node>
  );
}
