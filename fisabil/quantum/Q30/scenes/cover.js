// cover.js: the cover of Lecture 30: the small quantum chip in front of the supercomputer and the question of the day
import { K, A, M, put } from 'board'; import { hall } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { hall({ cam: [-1.5, 1.5, 4.3], look: [1.35, .2, -.5], fov: 38, on: 1, busy: 1 }); right(700);
  over(() => { put(A`*من يسبق؟`, 1840, 340, 200, { c: K.y }); put(A`{m|200} ثانية أم {m|10\,000} عام`, 1840, 590, 104, { c: K.w }); put(M`\mathrm{quantum\ advantage}`, 1840, 780, 96, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|30}`, 1850, 1000, 62, { c: K.s }); }); };
