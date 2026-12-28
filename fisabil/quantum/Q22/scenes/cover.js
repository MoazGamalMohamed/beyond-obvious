// cover.js: the cover of Lecture 22: the superconducting loop with the small magnets that disturb it, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { loop } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { loop({ cam: [-3.7, 2.9, 5.3], look: [1.0, -.1, .1], fov: 42, glow: 1.1, p: .7, def: 1.25 }); right(760);
  over(() => { put(A`*كم يعيش`, 1812, 245, 160, { c: K.y }); put(A`*الكيوبت؟`, 1840, 535, 165, { c: K.y }); put(A`ولماذا يفقد حالته؟`, 1840, 735, 104, { c: K.w }); put(M`\mathrm{T_1,\ T_2,\ spin\ echo}`, 1840, 880, 96, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|22}`, 1850, 1020, 62, { c: K.s }); }); };
