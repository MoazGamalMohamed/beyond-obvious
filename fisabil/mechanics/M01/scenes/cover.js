// cover.js: the cover of Lecture 1: many paths of one ball, and the one that nature takes
import * as B from 'board'; import { K, A, M, put } from 'board'; import { shot, ST, over, Y0 } from './lab3d.js';
export const poster = () => {
  shot({ st: ST(1, 1), hot: [1, 1, 1], tilt: -.35, cam: [-.05, Y0 + 1.5, 1.95], look: [.9, Y0 - .02, -.42], fov: 36, sh: 0 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.8)'); d.addColorStop(.36, 'rgba(3,7,11,0)'); d.addColorStop(.66, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.88)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*العدد المخفيّ في كلّ مسار`, 960, 262, 150, { al: 'c', c: K.y }); put(A`الفعل`, 1840, 985, 160, { c: K.w }); put(M`\mathrm{action}`, 1420, 985, 130, { al: 'r', c: K.c }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|1}`, 80, 985, 72, { al: 'l', c: K.s }); });
};
