// cover.js: the picture of Lecture 26 in the list of videos: a plait of three strands, and at the end of each strand half an electron
import * as B from 'board'; import { K, M, A, put, line, TAU, PI } from 'board'; import { half, glow, shade, blend, SC } from './kit.js';
const ground = g => { const G = g.createLinearGradient(0, 0, 1000, 1080); G.addColorStop(0, '#081821'); G.addColorStop(1, '#17394a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); };
// a plait: strand k stands at A sin(2 pi v + 2 pi k/3), v counted upwards from the three ends; every piece runs from one outer turn over the middle to the other, and a lower piece covers the end of the piece above it
const X = 480, Y = 790, WIDE = 235, L = 660, at2 = (k, v) => { const f = v * TAU + k * TAU / 3; return [X + WIDE * Math.sin(f), Y - v * L]; };
const side = (P, d) => P.map((p, i) => { const q0 = P[Math.max(0, i - 1)], q1 = P[Math.min(P.length - 1, i + 1)], x = q1[0] - q0[0], y = q1[1] - q0[1], l = Math.hypot(x, y) || 1; return [p[0] - y / l * d, p[1] + x / l * d]; });
const plait = () => { const J = []; for (let k = 0; k < 3; k++) for (let m = -1; m < 6; m++) { const v = m / 2 - k / 3; if (v > -.2 && v < 1.62) J.push([v, k]); } J.sort((p, q) => q[0] - p[0]); for (const [v, k] of J) { const a = v + .262, b = Math.max(0, v - .262); if (a <= b) continue; const way = (u, z) => Array.from({ length: 61 }, (_, i) => at2(k, u + (z - u) * i / 60)), P = way(a + .02, b > 0 ? b - .02 : -.03), c = SC[k]; line(way(a, b), { c: '#0a161d', w: 158, cap: 'butt' }); line(P, { c, w: 134, cap: 'butt' }); line(side(P, -40), { c: shade(c, .80), w: 42, cap: 'butt' }); line(side(P, 36), { c: blend(c, '#ffffff', .55), w: 14, cap: 'butt' }); for (const d of [-8, 14]) line(side(P, d), { c: shade(c, .86), w: 5, cap: 'butt' }); } };
export function poster(o = {}) {
  const g = B.g; ground(g); glow(X, 480, 640, 700, .22, '92,200,234'); plait();
  [[2, -1, 330], [0, 1, 425], [1, 1, 668]].forEach(([k, s, x]) => half(x, Y + 112, 150, s, { c: SC[k], look: [.45, -.2] })); if (o.bare) return;
  put(A`ضفيرة`, 1830, 430, 330, { al: 'r', c: '#ffffff' }); put(A`تحسب!`, 1830, 830, 330, { al: 'r', c: K.y });
}
