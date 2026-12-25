// main.js: Lecture 7, list of the board pages in their order
import { play } from 'play'; import { poster } from './cover.js';
import './kit.js'; import { s0 } from './s0.js'; import { s1a } from './s1.js'; import { s1b } from './s1b.js'; import { s1c } from './s1c.js'; import { s1d } from './s1d.js'; import { s2 } from './s2.js'; import { s2b } from './s2b.js'; import { s2c } from './s2c.js'; import { s3 } from './s3.js'; import { s3b } from './s3b.js'; import { s3c } from './s3c.js'; import { s4 } from './s4.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1a, ...s1b, ...s1c, ...s1d, ...s2, ...s2b, ...s2c, ...s3, ...s3b, ...s3c, ...s4], { poster });
