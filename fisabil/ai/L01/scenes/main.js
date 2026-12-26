// main.js: Lecture 1, list of the board pages in their order
import { play } from 'play';
import './kit.js'; import { s0 } from './s0.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0], {});
