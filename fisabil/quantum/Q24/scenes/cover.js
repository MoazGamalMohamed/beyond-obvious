// cover.js: the cover of Lecture 24: the row of nine, one of them red, and the question
import { K, A, M, put } from 'board'; import { chip9 } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { chip9({ cam: [-4.0, 2.9, 4.9], look: [1.1, 0, 0], fov: 38, d: .9, h: .8, bad: i => i === 2 ? 1 : 0, say: i => i === 1 || i === 3 ? 1 : 0 }); right(760);
  over(() => { put(A`*كيف نصلح حالة`, 1812, 250, 140, { c: K.y }); put(A`*لا نعرفها؟`, 1840, 520, 165, { c: K.y }); put(A`نعرف مكان الخطأ فقط`, 1840, 735, 88, { c: K.w }); put(M`\mathrm{quantum\ error\ correction}`, 1840, 880, 76, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|24}`, 1850, 1020, 62, { c: K.s }); }); };
