// cover.js: the cover of Lecture 23: one ion above the gold chip, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { ion } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { ion({ cam: [-2.2, 1.7, 3.9], look: [.95, .6, 0], fov: 38, v: 1, drive: .9, p: 0 }); right(760);
  over(() => { put(A`*كم تخطئ`, 1812, 245, 160, { c: K.y }); put(A`*البوّابة؟`, 1840, 535, 165, { c: K.y }); put(A`خطأ في كلّ سبعة ملايين!`, 1840, 735, 88, { c: K.w }); put(M`\mathrm{randomized\ benchmarking}`, 1840, 880, 82, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|23}`, 1850, 1020, 62, { c: K.s }); }); };
