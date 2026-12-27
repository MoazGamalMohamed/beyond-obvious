// cover.js: the cover of Lecture 1: the laboratory with one photon on its two ways
import * as B from 'board'; import { K, A, M, put } from 'board'; import { shot, dim, over } from './lab3d.js';
export const poster = () => {
  const u = .44, p = e => ({ w: ['S', 'B1', e, 'B2', 'D0'], u, k: 1.5, d: .012 }); shot({ two: 1, arms: .75, photons: [p('M1'), p('M2')], c0: .8, cam: [.55, 1.75, 2.75], look: [-.12, .30, -.18], fov: 36, ex: 2.0, sh: 0 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.72)'); d.addColorStop(.34, 'rgba(3,7,11,0)'); d.addColorStop(.66, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.85)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*فوتون واحد وطريقان`, 960, 205, 200, { al: 'c', c: K.y }); put(A`الكيوبت`, 1840, 985, 150, { c: K.w }); put(M`\mathrm{qubit}`, 1300, 985, 130, { al: 'r', c: K.c }); put(A`الحوسبة الكمّيّة من الصفر {m|\cdot} {m|1}`, 80, 985, 66, { al: 'l', c: K.s }); });
};
