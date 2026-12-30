// cover.js: the cover of Lecture 18: the machine with its chip, the number of bits of a real lock, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { cooler } from './lab3d.js'; import { over, REM, JUNK } from './kit.js'; import { right } from './film.js';
export const poster = () => { cooler({ cam: [-1.6, -.4, 6.4], look: [1.35, -.35, 0], fov: 42 }); right(520);
  over(() => { put(A`*كم كيوبتًا`, 1812, 230, 158, { c: K.y }); put(A`*يفتح القفل؟`, 1840, 520, 158, { c: K.y }); put(M`\mathrm{RSA}\text{-}2048`, 1840, 720, 136, { al: 'r', c: JUNK }); put(M`\mathrm{Shor's\ algorithm\ II}`, 1840, 866, 88, { al: 'r', c: REM }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|18}`, 1850, 1020, 62, { c: K.s }); }); };
