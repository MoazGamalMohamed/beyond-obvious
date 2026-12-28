// cover.js: the cover of Lecture 20: the maze of two trees with a wave inside, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { maze3, MC } from './lab3d.js'; import { over, VEC, BAD } from './kit.js'; import { right } from './film.js';
export const poster = () => { maze3({ cam: [-6.6, 2.4, 7.2], look: [1.7, -.05, 0], fov: 42, col: c => Math.max(0, 1 - Math.abs(c - 6) / 3.4), exit: .9 }); right(760);
  over(() => { put(A`*موجة تعبر`, 1840, 270, 170, { c: K.y }); put(A`*المتاهة`, 1840, 500, 170, { c: K.y }); put(A`المشي الكمّيّ`, 1840, 710, 128, { c: K.w }); put(M`\mathrm{Quantum\ walks}`, 1840, 865, 104, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|20}`, 1850, 1020, 62, { c: K.s }); }); };
