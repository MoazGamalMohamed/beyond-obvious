// cover.js: the cover of Lecture 16: the way of one photon between the two mirrors
import * as B from 'board'; import { K, A, M, put } from 'board'; import { lab } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { lab({ cam: [-.9, 1.9, 2.5], look: [.85, .5, 0], fov: 38, s: 21.4, all: .75, gl: .9 }); right(520);
  over(() => { put(A`*تقدير`, 1840, 260, 185, { c: K.y }); put(A`*الطور`, 1840, 540, 185, { c: K.y }); put(M`\mathrm{phase\ estimation}`, 1840, 720, 92, { al: 'r', c: K.c }); put(A`كيف نقرأ زاوية بتًّا بعد بتّ؟`, 1812, 870, 84, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|16}`, 1850, 1020, 62, { c: K.s }); }); };
