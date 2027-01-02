// cover.js: the cover of Lecture 10: Mercury near the Sun, its orbit turned step by step
import * as B from 'board'; import { K, A, M, put, line } from 'board'; import { over, kr, el } from './kit.js'; import { shotMerc } from './rig3d.js'; import { p2 } from 'film/stage.js';
export const poster = () => {
  const P = k => [4.1 * k[0], 0, -4.1 * k[1]], e = .5, H = P(kr(e, .93, .55)); shotMerc({ cam: [-1.0, 3.9, 7.4], look: [.9, -1.15, 0], fov: 44, sun: [0, 0, 0, .95], merc: { p: H, k: .62, spin: 1.2 }, light: 75, heat: 1.3 });
  for (let i = 0; i < 7; i++) line(el(e, .55 - i * .16).map(p => p2(P(p))), { c: i ? '#9fd4ec' : '#ffd24a', w: i ? 4 : 7, a: i ? .55 - i * .07 : .95 });
  const g = B.g, d = g.createLinearGradient(0, 0, 0, 1080); d.addColorStop(0, 'rgba(3,7,11,.05)'); d.addColorStop(.5, 'rgba(3,7,11,0)'); d.addColorStop(1, 'rgba(3,7,11,.92)'); g.fillStyle = d; g.fillRect(0, 0, 1920, 1080);
  over(() => { put(A`*كوكب خالف نيوتن`, 1850, 740, 200, { c: K.y }); put(A`المدار الذي يدور`, 1850, 910, 150, { c: K.w }); put(A`الميكانيكا التحليليّة {m|\cdot} {m|10}`, 80, 1010, 72, { al: 'l', c: K.s }); });
};
