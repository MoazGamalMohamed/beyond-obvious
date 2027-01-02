// cover.js: the cover of Lecture 5: the skier in the air over the dome of ice
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over } from './kit.js'; import { shotDome, RD } from './rig3d.js';
export const poster = () => {
  shotDome(0, { cam: [4.6, 6.0, 9.6], look: [3.3, 5.15, 0], fov: 38, free: [5.35, 5.0, .55] });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.72)'); d.addColorStop(.34, 'rgba(3,7,11,0)'); d.addColorStop(.66, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.88)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*أين سيطير؟`, 1840, 290, 230, { c: K.y }); put(A`مضاريب لاغرانج`, 560, 985, 104, { c: K.w, al: 'l' }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|5}`, 80, 985, 72, { al: 'l', c: K.s }); });
};
