// main.js: Lecture 23, list of the board pages in their order
import { play } from 'play'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { poster } from './cover.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1], { poster });
