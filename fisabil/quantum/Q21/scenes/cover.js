// cover.js: the cover of Lecture 21: the chip with its two transmons, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { chip2 } from './lab3d.js'; import { over, PHI } from './kit.js'; import { right } from './film.js';
export const poster = () => { chip2({ cam: [-3.6, 2.9, 3.9], look: [-.6, 0, .05], fov: 44, glow: 1, p: [0, 1], drive: [.9, 0], link: .8 }); right(760);
  over(() => { put(A`*ذرّة`, 1840, 270, 170, { c: K.y }); put(A`*من صنعنا`, 1840, 500, 160, { c: K.y }); put(A`كيف نصنع كيوبتًا؟`, 1812, 710, 112, { c: K.w }); put(M`\mathrm{The\ transmon\ qubit}`, 1840, 865, 100, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|21}`, 1850, 1020, 62, { c: K.s }); }); };
