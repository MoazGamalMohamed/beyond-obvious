// main.js: Lecture 24, list of the board pages in their order
import { play } from 'play'; import { s0 } from './s0.js'; import { s1 } from './s1.js'; import { s1b } from './s1b.js'; import { s2 } from './s2.js'; import { poster } from './cover.js'; import { A, M } from 'board'; import { tags } from './kit.js';
export const { at, dur, init, draw, frame, layout, poster: cover, mute, list } = play([...s0, ...s1, ...s1b, ...s2], { poster, over: tags([['004', 'w21', A`الشارع`, A`قناة الحافّة`, M`\mathrm{Edge\ channel}`, 1130, 330]]) });
