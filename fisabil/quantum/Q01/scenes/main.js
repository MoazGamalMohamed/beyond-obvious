// main.js: Lecture 1 — the whole film, section by section.
import { play } from 'play';
import { poster } from './cover.js';
import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s2 } from './s2.js';
import { s3 } from './s3.js'; import { s4 } from './s4.js'; import { s5 } from './s5.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s2, ...s3, ...s4, ...s5], { poster });
