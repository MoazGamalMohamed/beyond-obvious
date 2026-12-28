// cover.js: the cover of Lecture 19: the hall of drawers with one that shines, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { hall } from './lab3d.js'; import { over, TGT, GREY } from './kit.js'; import { right } from './film.js';
export const poster = () => { hall({ cam: [-.9, .4, 4.4], look: [.9, .55, -6], fov: 50, hit: [-1, 6, 13, 1.3] }); right(500);
  over(() => { put(A`*مليون درج`, 1840, 270, 180, { c: K.y }); put(A`*ومفتاح واحد`, 1840, 510, 170, { c: K.y }); put(M`1\,000\,000\to785`, 1840, 710, 140, { al: 'r', c: TGT }); put(M`\mathrm{Grover's\ search}`, 1840, 865, 100, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|19}`, 1850, 1020, 62, { c: K.s }); }); };
