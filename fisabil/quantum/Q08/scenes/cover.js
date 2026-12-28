// cover.js: the cover of Lecture 8: the observatory with its beam
import * as B from 'board'; import { K, A, M, put } from 'board'; import { ngari } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  ngari({ cam: [5.6, 1.4, 10.4], look: [3.7, 3.7, -4], fov: 42, bm: 1 }); const g = B.g, d = g.createLinearGradient(560, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.5, 'rgba(4,9,18,.62)'); d.addColorStop(1, 'rgba(4,9,18,.84)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*ننقل الحالة،`, 1850, 330, 200, { c: K.y }); put(A`*ولا ننسخها`, 1850, 560, 200, { c: K.y }); put(M`\mathrm{quantum\ teleportation}`, 1850, 710, 96, { al: 'r', c: K.c }); put(A`من الأرض إلى قمر اصطناعيّ`, 1850, 860, 92, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|8}`, 1850, 1005, 62, { c: K.s }); });
};
