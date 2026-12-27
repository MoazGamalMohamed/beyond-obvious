// cover.js: the cover of the video (engine/poster.js): a bar wrapped in gold has just been broken in two, and the two broken ends came out wrapped as well
import * as B from 'board'; import { K, A, put, TAU, line, poly, dot, rgba } from 'board'; import { view, glow } from './kit.js';
const ZIG = [0, .20, .05, .24, .02, .19, .06], L = 2.25, W = 1.62, H = .50;                                          // the broken edge; length, width and height of one half
const half = (V, side) => {                                                                                         // the bar lies along x; its broken end is at x = 0 and looks at us
  const n = ZIG.length - 1, y = i => -W / 2 + W * i / n, e = i => -side * ZIG[i], P = (a, b, c) => V.p([side * a, b, c]), E = (i, z) => V.p([e(i), y(i), z]), face = (Q, c, s) => { poly(Q, c); if (s) line([...Q, Q[0]], { c: s, w: 4 }); };
  const long = [-W / 2, W / 2].map(b => [P(0, b, 0), P(L, b, 0), P(L, b, H), P(0, b, H)]).sort((a, b) => Math.max(...b.map(p => p[1])) - Math.max(...a.map(p => p[1])))[0];
  face(long, '#a8761c', '#6d4a0c'); const top = [...ZIG.map((_, i) => E(i, H)), P(L, W / 2, H), P(L, -W / 2, H)]; const g = B.g, a = V.p([0, 0, H]), b = V.p([side * L, 0, H]), G = g.createLinearGradient(a[0], a[1], b[0], b[1]); G.addColorStop(0, '#ffe48a'); G.addColorStop(.35, '#f2b632'); G.addColorStop(.7, '#d9971c'); G.addColorStop(1, '#b67a12'); poly(top, G); line([...top, top[0]], { c: '#fff0b8', w: 5 });
  for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { const x0 = .36 + i * .62, x1 = x0 + .50, y0 = -W / 2 + .10 + j * .485, y1 = y0 + .40, Q = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]].map(p => P(p[0], p[1], H)); poly(Q, 'rgba(255,238,170,.28)'); line([Q[0], Q[1], Q[2]], { c: 'rgba(255,250,220,.85)', w: 5 }); line([Q[2], Q[3], Q[0]], { c: 'rgba(110,70,8,.75)', w: 5 }); }
  for (let i = 0; i < n; i++) { const Q = [E(i, 0), E(i + 1, 0), E(i + 1, H), E(i, H)], up = (ZIG[i + 1] - ZIG[i]) > 0; poly(Q, up ? '#ffeaa6' : '#f6bf3c'); line([...Q, Q[0]], { c: '#ffffff', w: 5 }); line([V.p([(e(i) + e(i + 1)) / 2, (y(i) + y(i + 1)) / 2, H * .85]), V.p([(e(i) * .3 + e(i + 1) * .7), y(i) * .3 + y(i + 1) * .7, H * .2])], { c: 'rgba(170,110,10,.55)', w: 5 }); }
};
export function poster(o = {}) {
  const g = B.g, q = { ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); }, X = 960, Y = 700;
  { const G = g.createRadialGradient(X, Y, 40, X, Y, 1400); G.addColorStop(0, '#5b93b5'); G.addColorStop(.32, '#1f4867'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  for (let i = 0; i < 26; i++) { const h = TAU * (i + .5 * Math.sin(i * 7.7)) / 26, r = 1800, d = .018 + .012 * Math.sin(i * 5.3); poly([[X, Y], [X + r * Math.cos(h - d), Y + r * Math.sin(h - d)], [X + r * Math.cos(h + d), Y + r * Math.sin(h + d)]], 'rgba(255,226,140,.16)'); } glow(X, Y, 760, 520, .95, '255,214,110');
  g.save(); g.shadowColor = 'rgba(0,0,0,.55)'; g.shadowBlur = 40 * S; half(view(1166, 756, 296, .62, .66, .012), 1); half(view(754, 756, 296, -.62, .66, .012), -1); g.restore();
  for (let i = 0; i < 22; i++) { const h = Math.sin(i * 91.7) * 43758.5, u = h - Math.floor(h), k = Math.sin(i * 37.1) * 9631.7, v = k - Math.floor(k); dot(X - 190 + 380 * u, Y - 330 + 470 * v, 4 + 6 * ((u * 7) % 1), rgba('#fff3bf', .9)); }
  if (!q.bare) over(() => { put(A`غلاف لا يُقشَّر`, 960, 268, 232, { al: 'c', c: K.w, p: 1 }); put(A`نكسر البلّورة، فيعود!`, 960, 1024, 132, { al: 'c', c: K.y, p: 1 }); });
}
