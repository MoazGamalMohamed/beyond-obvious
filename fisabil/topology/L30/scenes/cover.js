// cover.js: the picture of Lecture 30 in the list of videos: two quasiholes that change places in the liquid
import * as B from 'board'; import { A, M, put, K, line, TAU } from 'board'; import { glow, sea, qh } from './kit.js';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#081821'); G.addColorStop(1, '#17394a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
export function poster(o = {}) {
  const g = B.g, P = [[380, 540], [760, 540]]; ground(g); sea(570, 540, 500, 460, P, { n: 100, r: 24, push: 90, jig: 0 }); [0, 1].forEach(s => line(Array.from({ length: 40 }, (_, i) => { const h = s * Math.PI + Math.PI * (.12 + .76 * i / 39); return [570 + 190 * Math.cos(h), 540 - 190 * Math.sin(h)]; }), { c: K.y, w: 14 })); P.forEach(([x, y]) => qh(x, y, 66)); if (o.bare) return;
  put(A`لا بوزون`, 1850, 420, 220, { al: 'r', c: '#ffffff' }); put(A`ولا فرميون!`, 1850, 760, 220, { al: 'r', c: K.y });
}
