// cover.js: the cover of Lecture 3: the double pendulum in the middle of its motion, with the trace of the lower ball
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over, angles, ends, C2 } from './kit.js'; import { shotTwin, tail } from './twin3d.js';
export const poster = () => {
  shotTwin(2.55, { cam: [1.9, 2.2, 5.5], look: [0, 2.02, 0], fov: 40 }); tail(2.55, t => ends(angles(t))[1], C2, 190);
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.8)'); d.addColorStop(.36, 'rgba(3,7,11,0)'); d.addColorStop(.66, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.88)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*زاويتان تكفيان!`, 960, 262, 190, { al: 'c', c: K.y }); put(A`الإحداثيّات المعمّمة`, 560, 985, 104, { c: K.w, al: 'l' }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|3}`, 80, 985, 72, { al: 'l', c: K.s }); });
};
