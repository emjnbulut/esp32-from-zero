/**
 * Uno Ep1 s40 - troubleshooting card: no port
 */
import {makeScene2D} from '@motion-canvas/2d';
import {exact} from '../lib/uno';
import {timingUno} from '../lib/uno';
import {troubleCard} from '../lib/unoCards';
import {PlugIcon} from '../lib/uno';

export const TXT = {title: 'No port', chips: ['Use a data cable', 'Other USB port, no hub', 'Clone? Install the driver']};
const T = timingUno('trouble_noport');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  yield* troubleCard(view, {
    dur: DUR,
    num: '1',
    title: TXT.title,
    icon: () => <PlugIcon size={1.7} /> as any,
    chips: TXT.chips,
    times: [2.7, 4.4, 10.0],
    pulses: [[1, 6.8]],
  });
}));
