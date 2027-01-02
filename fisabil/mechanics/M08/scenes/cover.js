// cover.js: the cover of Lecture 8: the ring with the magnet shut inside, a wave through its hole
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over } from './kit.js'; import { shotRing } from './rig3d.js';
export const poster = () => {
  shotRing({ cam: [3.9, 1.5, 4.9], look: [1.0, -.5, 0], fov: 36, t: 1, shell: .36, flux: 1, mag: 1, wave: 1.6, w0: 1 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.2)'); d.addColorStop(.34, 'rgba(3,7,11,0)'); d.addColorStop(.6, 'rgba(3,7,11,.1)'); d.addColorStop(1, 'rgba(3,7,11,.9)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*لم يلمسه`, 1850, 640, 220, { c: K.y }); put(A`*لكنّه شعر به!`, 1850, 860, 190, { c: K.y }); put(A`زخم مخفيّ في المغناطيس`, 1850, 1020, 96, { c: K.w }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|8}`, 80, 1000, 72, { al: 'l', c: K.s }); });
};
