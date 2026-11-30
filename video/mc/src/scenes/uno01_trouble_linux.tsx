/**
 * Uno Ep1 s43 - troubleshooting card: Linux permission denied
 */
import {makeScene2D} from '@motion-canvas/2d';
import {exact} from '../lib/uno';
import {timingUno} from '../lib/uno';
import {troubleCard} from '../lib/unoCards';
import {TerminalIcon} from '../lib/uno';

export const TXT = {title: 'Linux: permission denied', chips: ['Add your user to dialout', 'Log out, log in again']};
const T = timingUno('trouble_linux');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  yield* troubleCard(view, {
    dur: DUR,
    num: '4',
    title: TXT.title,
    icon: () => <TerminalIcon size={1.9} /> as any,
    chips: TXT.chips,
    times: [3.3, 5.6],
  });
}));
