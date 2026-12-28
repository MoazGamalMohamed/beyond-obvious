// cover.js: the cover of Lecture 10: the bead in the light between its two places
import * as B from 'board'; import { K, A, M, put } from 'board'; import { well, D0 } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  well({ cam: [3.4, 3.0, 8.0], look: [2.3, 1.1, 0], fov: 40, x: -D0, heat: .7 }); const g = B.g, d = g.createLinearGradient(620, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.5, 'rgba(4,9,18,.66)'); d.addColorStop(1, 'rgba(4,9,18,.86)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*دار`, 1850, 320, 210, { c: K.y }); put(A`*ات`, 1645, 320, 210, { c: K.y }); put(A`*لا تمحو`, 1850, 600, 210, { c: K.y }); put(M`\mathrm{reversible\ circuits}`, 1850, 716, 96, { al: 'r', c: K.c }); put(A`لماذا يسخن الماء حين نمحو بتًّا؟`, 1850, 884, 88, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|10}`, 1850, 1018, 62, { c: K.s }); });
};
