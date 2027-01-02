// main.js: Lecture 1, list of the pages in their order
import { play } from 'play';
import { scenes as s0 } from './s0.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0], { poster: () => {} });
