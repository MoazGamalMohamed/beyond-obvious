// main.js: Lecture 6, list of the board pages in their order
import { play } from 'play';
import './kit.js'; import { s0 } from './s0.js'; import { s1a } from './s1.js'; import { s1b } from './s1b.js'; import { s1c } from './s1c.js'; import { s2a } from './s2.js'; import { s3a } from './s3.js'; import { s3b } from './s3b.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1a, ...s1b, ...s1c, ...s2a, ...s3a, ...s3b], {});
