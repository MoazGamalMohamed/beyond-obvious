// main.js: Lecture 10, list of the board pages in their order
import { play } from 'play'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s2 } from './s2.js'; import { s3 } from './s3.js'; import { s4 } from './s4.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s2, ...s3, ...s4], {});
