// cover.js: the cover of Lecture 13: the molecule chloroform with its two spins
import * as B from 'board'; import { K, A, M, put } from 'board'; import { molecule } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { molecule({ cam: [2.15, .8, 7.0], look: [1.95, .2, 0], fov: 38, turn: 1.0, k: [1, 1], v: [[.35, 0, .94], [.75, .2, .6]] }); right(520);
  over(() => { put(A`*سؤال واحد`, 1840, 300, 200, { c: K.y }); put(A`*يكفي`, 1850, 545, 200, { c: K.y }); put(M`\mathrm{Deutsch-Jozsa}`, 1840, 710, 100, { al: 'r', c: K.c }); put(A`أوّل خوارزميّة كمّيّة`, 1840, 870, 88, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|13}`, 1850, 1020, 62, { c: K.s }); }); };
