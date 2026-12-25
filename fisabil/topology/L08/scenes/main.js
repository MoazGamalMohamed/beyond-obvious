// main.js: Lecture 8, list of the board pages in their order
import { play } from 'play'; import { poster } from './cover.js';
import './kit.js'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s1b } from './s1b.js'; import { s2 } from './s2.js'; import { s3 } from './s3.js'; import { s3b } from './s3b.js'; import { s4 } from './s4.js'; import { s5 } from './s5.js'; import { s5b } from './s5b.js'; import { s6 } from './s6.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s1b, ...s2, ...s3, ...s3b, ...s4, ...s5, ...s5b, ...s6], { poster });
