// cover.js: the cover of Lecture 31: two protected boards joined by the column between them, and the question of the day
import { K, A, M, put } from 'board'; import { twin } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { twin({ cam: [-3.4, 3.4, 7.0], look: [2.2, .2, 0], fov: 42, a: .9, b: .9, m: .9, beat: 0 }); right(700);
  over(() => { put(A`*حساب على المحميّ`, 1840, 330, 150, { c: K.y }); put(A`كم كيوبتًا لكسر الشفرة؟`, 1812, 560, 96, { c: K.w }); put(M`\mathrm{fault\ tolerance}`, 1840, 760, 104, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|31}`, 1850, 1000, 62, { c: K.s }); }); };
