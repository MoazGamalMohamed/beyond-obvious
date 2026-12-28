// cover.js: the cover of Lecture 11: the row of ions between the golden blades
import * as B from 'board'; import { K, A, M, put } from 'board'; import { trap } from './lab3d.js'; import { over } from './kit.js';
export const poster = () => {
  trap({ cam: [-2.6, 1.5, 5.4], look: [1.1, .15, 0], fov: 38, v: i => [0, 1, 0, 0, 1, 1, 0, 1, 0, 1, 1, 0, 0, 1, 0, 1][i] }); const g = B.g, d = g.createLinearGradient(620, 0, 1920, 0); d.addColorStop(0, 'rgba(4,9,18,0)'); d.addColorStop(.5, 'rgba(4,9,18,.70)'); d.addColorStop(1, 'rgba(4,9,18,.88)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*بوّابات`, 1850, 300, 200, { c: K.y }); put(A`*قليلة تكفي`, 1850, 595, 200, { c: K.y }); put(M`\mathrm{universal\ gates}`, 1850, 735, 96, { al: 'r', c: K.c }); put(A`أربع بوّابات، وكلّ زاوية نريدها`, 1850, 890, 84, { c: K.w }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|11}`, 1850, 1020, 62, { c: K.s }); });
};
