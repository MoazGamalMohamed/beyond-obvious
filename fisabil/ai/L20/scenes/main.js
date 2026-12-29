// main.js: Lecture 20, list of the board pages in their order
import { play } from 'play'; import { lead } from '../../engine/lead.js'; import { leads } from './lead.js';
import './kit.js'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s2 } from './s2.js'; import { s3 } from './s3.js'; import { s4 } from './s4.js'; import { s5 } from './s5.js'; import { s6 } from './s6.js'; import { more } from './more.js'; import { poster } from './cover.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play(lead(more.reduce((a, p) => { a.splice(a.findIndex(b => b.n === p.after) + 1, 0, p); return a; }, [...s0, ...s1, ...s2, ...s3, ...s4, ...s5, ...s6]), leads), { poster });
