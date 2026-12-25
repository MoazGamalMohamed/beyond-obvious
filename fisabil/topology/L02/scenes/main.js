// main.js: Lecture 2, list of the board pages in their order
import { play } from 'play';
import './kit.js'; import { wheatA, wheatB, wheatC, poster } from './wheat3d.js'; import { cryo } from './cryo3d.js'; import { s0a, s0b } from './s0.js'; import { s1a, s1b, s1c } from './s1.js'; import { s2a, s2b } from './s2.js'; import { s3 } from './s3.js'; import { s4 } from './s4.js'; import { s5 } from './s5.js'; import { s6 } from './s6.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0a, ...cryo, ...s0b, ...s1a, ...wheatA, ...s1b, ...wheatB, ...s1c, ...s2a, ...wheatC, ...s2b, ...s3, ...s4, ...s5, ...s6], { poster });
