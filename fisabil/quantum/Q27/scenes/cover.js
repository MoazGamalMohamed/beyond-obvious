// cover.js: the cover of Lecture 27: the board of seven and the promise that a larger board is better
import { K, A, M, put } from 'board'; import { chip } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { chip({ cam: [-5.6, 5.6, 7.0], look: [2.5, 0, .1], fov: 38, on: { 3: 1, 5: .85, 7: .7 } }); right(760);
  over(() => { put(A`*العتبة`, 1840, 330, 230, { c: K.y }); put(A`متى يكون الأكبر أفضل؟`, 1840, 590, 92, { c: K.w }); put(M`\mathrm{Willow}\ \cdot\ \mathrm{threshold}`, 1840, 790, 104, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|27}`, 1850, 1000, 62, { c: K.s }); }); };
