// cover.js: the cover of Lecture 15: the three ions in their trap
import * as B from 'board'; import { K, A, M, put } from 'board'; import { trap } from './lab3d.js'; import { over } from './kit.js'; import { right } from './film.js';
export const poster = () => { trap({ cam: [-.5, 2.0, 3.6], look: [.95, .05, 0], fov: 36, v: i => [1, .25, 1][i], beam: [1, .8] }); right(460);
  over(() => { put(A`*تحويل`, 1840, 260, 185, { c: K.y }); put(A`*فورييه`, 1840, 540, 185, { c: K.y }); put(M`\mathrm{quantum\ Fourier\ transform}`, 1840, 720, 86, { al: 'r', c: K.c }); put(A`كيف نقرأ خطوة لا تظهر في أيّ عدد؟`, 1812, 870, 72, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|15}`, 1850, 1020, 62, { c: K.s }); }); };
