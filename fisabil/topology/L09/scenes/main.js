// main.js: Lecture 9, list of the board pages in their order
import { play } from 'play'; import { poster } from './cover.js';
import { s0 } from './s0.js'; import { s1a } from './s1.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1a], { poster });
