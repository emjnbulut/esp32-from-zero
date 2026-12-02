/**
 * Ep13 s26 - "The full code and the solution are in the lesson folder, linked
 * below. What's the humidity in your room right now? Tell me in the comments."
 * (body: lib/codeFull.tsx, sketch: lessons/13-weather-station/.../weather_station.ino)
 */
import {makeScene2D} from '@motion-canvas/2d';
import {codeFullBody, Sketch} from '../lib/codeFull';
import {exact, makeTiming} from '../lib/ep10';
import data from '../timing/ep13.json';
import sketch from '../timing/ep13_sketch.json';

const T = makeTiming(data, 'ep13')('code_full');

export default makeScene2D(
  exact(T.total, view => codeFullBody(view, T, sketch as Sketch, ["Humidity in your room?", '→ comments'], {pages: true, fit: true})),
);
