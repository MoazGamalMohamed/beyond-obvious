// cover.js: the cover of Lecture 6: the Earth with its tides and the Moon
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over } from './kit.js'; import { shotEarth } from './rig3d.js';
export const poster = () => {
  shotEarth({ cam: [.6, 2.3, 5.4], look: [.85, -.05, 0], fov: 38, moon: [3.0, 1.05, -1.5, .5], spin: -.5, sun: [-4, 4, 6] });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.3)'); d.addColorStop(.34, 'rgba(3,7,11,0)'); d.addColorStop(.62, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.9)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*من أبطأ`, 1850, 560, 230, { c: K.y }); put(A`*الأرض؟`, 1850, 800, 230, { c: K.y }); put(A`مبرهنة نويثر`, 1850, 1000, 110, { c: K.w }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|6}`, 80, 1000, 72, { al: 'l', c: K.s }); });
};
