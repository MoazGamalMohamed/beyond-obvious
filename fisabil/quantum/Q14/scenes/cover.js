// cover.js: the cover of Lecture 14: the chip with 27 qubits
import * as B from 'board'; import { K, A, M, put } from 'board'; import { chip } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { chip({ cam: [2.6, 3.9, 5.6], look: [1.7, 0, .3], fov: 42, v: i => [0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1, 0, 1][i], k: () => .9 }); right(460);
  over(() => { put(A`*السرّ`, 1840, 270, 200, { c: K.y }); put(A`*المخفيّ`, 1840, 540, 200, { c: K.y }); put(M`\mathrm{Simon's\ algorithm}`, 1840, 710, 100, { al: 'r', c: K.c }); put(A`مئة استعمال بدل مليون مليار`, 1840, 870, 80, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|14}`, 1850, 1020, 62, { c: K.s }); }); };
