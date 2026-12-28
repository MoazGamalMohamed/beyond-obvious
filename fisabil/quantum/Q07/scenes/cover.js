// cover.js: the cover of Lecture 7: the town with the two laboratories
import * as B from 'board'; import { K, A, M, put } from 'board'; import { delft } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  delft({ cam: [-3.2, 4.6, 11.4], look: [.6, .9, 0], fov: 40, lit: [1, 1, 0], ray: .62 }); const g = B.g, d = g.createLinearGradient(560, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.5, 'rgba(4,9,18,.62)'); d.addColorStop(1, 'rgba(4,9,18,.84)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*هل كانت النتائج`, 1850, 330, 170, { c: K.y }); put(A`*محدّدة مسبقًا؟`, 1850, 530, 170, { c: K.y }); put(M`\mathrm{Bell's\ inequality}`, 1850, 680, 90, { al: 'r', c: K.c }); put(A`التجربة تجيب أينشتاين`, 1850, 840, 104, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|7}`, 1850, 1005, 62, { c: K.s }); });
};
