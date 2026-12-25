// main.js: Lecture 6, list of the board pages in their order
import { play } from 'play'; import { poster } from './cover.js';
import './kit.js'; import { s0 } from './s0.js'; import { s1a } from './s1.js'; import { s1b } from './s1b.js'; import { s1c } from './s1c.js'; import { s2a } from './s2.js'; import { s3a } from './s3.js'; import { s3b } from './s3b.js'; import { s3c } from './s3c.js'; import { s4a } from './s4.js'; import { s4b } from './s4b.js'; import { s5a } from './s5.js'; import { s5b } from './s5b.js'; import { s5c } from './s5c.js'; import { s6 } from './s6.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1a, ...s1b, ...s1c, ...s2a, ...s3a, ...s3b, ...s3c, ...s4a, ...s4b, ...s5a, ...s5b, ...s5c, ...s6], { poster });
