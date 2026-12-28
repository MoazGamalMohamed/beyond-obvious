// cover.js: the cover of Lecture 17: the trap with five ions, the ring of remainders and the two factors
import * as B from 'board'; import { K, A, M, put } from 'board'; import { trap } from './lab3d.js'; import { over, loop, R15, FAC, BASE } from './kit.js'; import { right } from './film.js';
export const poster = () => { trap({ cam: [-1.0, .75, 3.6], look: [.75, .12, 0], fov: 36, beam: [4, .9], v: () => .85 }); right(520);
  over(() => { put(A`*خوارزميّة`, 1840, 260, 170, { c: K.y }); put(A`*شور`, 1840, 510, 200, { c: K.y }); put(M`\mathrm{Shor's\ algorithm}`, 1840, 680, 96, { al: 'r', c: K.c }); put(M`15=\Gr{3}\times\Gr{5}`, 1840, 860, 130, { al: 'r', c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|17}`, 1850, 1020, 62, { c: K.s }); }); };
