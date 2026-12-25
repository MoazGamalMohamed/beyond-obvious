// main.js: Lecture 4, list of the board pages in their order
import { play } from 'play';
import './kit.js'; import { s0 } from './s0.js'; import { s1a } from './s1.js'; import { s1b } from './s1b.js'; import { s2 } from './s2.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1a, ...s1b, ...s2], {});
