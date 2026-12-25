// main.js: Lecture 3, list of the board pages in their order
import { play } from 'play';
import './kit.js'; import { s1a, s1b } from './s1.js'; import { ball3d } from './ball3d.js'; import { s2a } from './s2.js'; import { s2b } from './s2b.js';
export const { at, dur, init, draw, frame, layout, mute, list } = play([...s1a, ...ball3d, ...s1b, ...s2a, ...s2b]);
