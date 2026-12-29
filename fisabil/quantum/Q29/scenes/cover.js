// cover.js: the cover of Lecture 29: the landscape of a random circuit and the question of the day
import { K, A, M, put } from 'board'; import { land, LAND, roll } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { land({ H: ['2', '2', 0], ball: roll(LAND[2], .3, .5, 60)[60], cam: [-2.0, 3.6, 7.0], look: [2.5, -.2, 0], fov: 38 }); right(700);
  over(() => { put(A`*آلات اليوم`, 1840, 330, 180, { c: K.y }); put(A`ماذا تستطيع؟`, 1840, 580, 128, { c: K.w }); put(M`\mathrm{NISQ,\ VQE,\ QAOA}`, 1840, 780, 96, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|29}`, 1850, 1000, 62, { c: K.s }); }); };
