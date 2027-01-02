// cover.js: the cover of Lecture 7: a satellite that falls through the air and gets faster
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over } from './kit.js'; import { shotSats } from './rig3d.js';
export const poster = () => {
  shotSats({ cam: [-.1, 1.62, 1.75], look: [.26, .93, 0], fov: 40, sun: [-5, 3.2, 4.5], spin: .3, sats: [{ r: 1.24, a: 1.62, k: 2.3, heat: 1, turn: .25 }], air: .5 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.2)'); d.addColorStop(.34, 'rgba(3,7,11,0)'); d.addColorStop(.6, 'rgba(3,7,11,.1)'); d.addColorStop(1, 'rgba(3,7,11,.9)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*يخسر الطاقة`, 1850, 640, 200, { c: K.y }); put(A`*ويسرع!`, 1850, 860, 220, { c: K.y }); put(A`متى تُحفظ الطاقة؟`, 1850, 1020, 100, { c: K.w }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|7}`, 80, 1000, 72, { al: 'l', c: K.s }); });
};
