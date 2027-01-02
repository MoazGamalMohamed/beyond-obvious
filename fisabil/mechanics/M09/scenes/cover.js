// cover.js: the cover of Lecture 9: the Earth rushing past the Sun in January
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over } from './kit.js'; import { shotSolar } from './rig3d.js';
export const poster = () => {
  shotSolar({ cam: [-1.7, .9, 5.2], look: [.15, -.25, 0], fov: 40, sun: [1.9, 1.0, -1.2, 1.0], earth: { p: [-1.9, .05, 0], k: 1.25, spin: 4.15, tilt: -.41 }, light: 100 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.1)'); d.addColorStop(.5, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.92)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*لماذا تسرع`, 1850, 700, 200, { c: K.y }); put(A`*الأرض في يناير؟`, 1850, 890, 180, { c: K.y }); put(A`جسمان يصيران جسمًا واحدًا`, 1850, 1020, 88, { c: K.w }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|9}`, 80, 1000, 72, { al: 'l', c: K.s }); });
};
