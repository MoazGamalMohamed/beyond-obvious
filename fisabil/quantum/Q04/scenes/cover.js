// cover.js: the cover of Lecture 4: two trapped ions in the beam of the laser, one bright, one dark
import * as B from 'board'; import { K, A, M, put } from 'board'; import { pair } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  pair({ cam: [2.05, .62, 9.3], look: [2.05, -.10, 0], fov: 34, l: 1, lx: 1, hot: 1.0, a: 1, b: 1 }); const g = B.g, d = g.createLinearGradient(700, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,14,0)'); d.addColorStop(.55, 'rgba(4,9,14,.62)'); d.addColorStop(1, 'rgba(4,9,14,.80)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*لحظة`, 1850, 330, 230, { c: K.y }); put(A`*القياس`, 1850, 570, 230, { c: K.y }); put(M`\mathrm{the\ moment\ of\ measurement}`, 1850, 715, 78, { al: 'r', c: K.c }); put(A`قاسوه {m|64} مرّة، فلم يتغيّر!`, 1850, 865, 104, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|4}`, 1850, 1005, 62, { c: K.s }); });
};
