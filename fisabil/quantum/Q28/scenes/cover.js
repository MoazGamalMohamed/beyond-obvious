// cover.js: the cover of Lecture 28: the molecule with its spins and Feynman's dream
import { K, A, M, put } from 'board'; import { toluene } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { toluene({ cam: [-.6, .5, 7.2], look: [1.75, 0, 0], fov: 38, spin: 1, front: .62, turn: .25 }); right(700);
  over(() => { put(A`*محاكاة الطبيعة`, 1840, 330, 170, { c: K.y }); put(A`حلم فاينمان`, 1840, 580, 132, { c: K.w }); put(M`\mathrm{quantum\ simulation}`, 1840, 780, 96, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|28}`, 1850, 1000, 62, { c: K.s }); }); };
