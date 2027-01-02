// cover.js: the cover of Lecture 4: the bead high on the turning hoop
import * as B from 'board'; import { K, A, M, put } from 'board'; import { over } from './kit.js'; import { shotHoop, bead } from './rig3d.js'; import { p2 } from 'film/stage.js';
export const poster = () => {
  const ph = -.45, a = 1.12; shotHoop(ph, a, { cam: [1.2, 1.95, 4.2], look: [.72, 1.7, 0], fov: 38 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.72)'); d.addColorStop(.34, 'rgba(3,7,11,0)'); d.addColorStop(.66, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.88)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*من رفعها؟`, 1840, 300, 240, { c: K.y }); put(A`الشغل الافتراضيّ`, 560, 985, 104, { c: K.w, al: 'l' }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|4}`, 80, 985, 72, { al: 'l', c: K.s }); });
};
