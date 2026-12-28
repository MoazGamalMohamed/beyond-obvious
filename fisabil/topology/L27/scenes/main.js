// main.js: all pages of Lecture 27 in their order
import { play } from 'play';
import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s1b } from './s1b.js'; import { s2 } from './s2.js'; import { s3 } from './s3.js'; import { s4 } from './s4.js'; import { s4b } from './s4b.js'; import { s5 } from './s5.js';
export const { at, dur, init, draw, frame, layout, mute, list } = play([...s0, ...s1, ...s1b, ...s2, ...s3, ...s4, ...s4b, ...s5], {});
