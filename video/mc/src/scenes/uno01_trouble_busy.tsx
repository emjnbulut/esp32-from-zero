/**
 * Uno Ep1 s42 - troubleshooting card: access denied / port busy
 */
import {makeScene2D} from '@motion-canvas/2d';
import {exact} from '../lib/uno';
import {timingUno} from '../lib/uno';
import {troubleCard} from '../lib/unoCards';
import {LockIcon} from '../lib/uno';

export const TXT = {title: 'Access denied / busy', chips: ['Close the other window', 'Often: the Serial Monitor', 'Or restart the computer']};
const T = timingUno('trouble_busy');
const DUR = T.total;

export default makeScene2D(exact(DUR, function* (view) {
  yield* troubleCard(view, {
    dur: DUR,
    num: '3',
    title: TXT.title,
    icon: () => <LockIcon size={1.9} /> as any,
    chips: TXT.chips,
    times: [4.2, 5.7, 10.5],
  });
}));
