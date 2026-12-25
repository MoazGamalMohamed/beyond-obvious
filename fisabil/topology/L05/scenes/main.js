// main.js: Lecture 5, list of the board pages in their order
import { play } from 'play'; import { poster } from './cover.js';
import './kit.js'; import { s0 } from './s0.js'; import { s1a } from './s1.js'; import { s1b } from './s1b.js'; import { s2a } from './s2.js'; import { s2b } from './s2b.js'; import { s3a } from './s3.js'; import { s3b } from './s3b.js'; import { s4a } from './s4.js'; import { s4b } from './s4b.js'; import { s5a } from './s5.js'; import { s5b } from './s5b.js'; import { s6 } from './s6.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1a, ...s1b, ...s2a, ...s2b, ...s3a, ...s3b, ...s4a, ...s4b, ...s5a, ...s5b, ...s6], { poster });
