// main.js: Lecture 13, list of the board pages in their order
import { play } from 'play'; import { poster } from './cover.js'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s2a, s2b } from './s2.js'; import { s3 } from './s3.js'; import { s4a, s4b } from './s4.js'; import { s5 } from './s5.js'; import { s6 } from './s6.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s2a, ...s2b, ...s3, ...s4a, ...s4b, ...s5, ...s6], { poster });
