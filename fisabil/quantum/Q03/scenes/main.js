// main.js: Lecture 3, list of the pages in their order
import { play } from 'play';
import { scenes as sf } from './film.js'; import { scenes as s0 } from './s0.js'; import { scenes as s1 } from './s1.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...sf, ...s0, ...s1], { poster: () => {} });
