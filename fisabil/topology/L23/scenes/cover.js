// cover.js: the cover of the video (engine/poster.js): half a magnet, a north pole alone; where the south pole should be there is only a dashed outline
import * as B from 'board'; import { K, A, M, put, TAU, line, poly, dot, group, arrow, rgba } from 'board'; import { glow } from './kit.js';
const L = 620, H = 330, D = 74, ZIG = [0, 46, -16, 52, -8, 40, 0];                                                     // length, height and depth of one half; the broken edge
const edge = (x, y0, y1) => ZIG.map((d, i) => [x + d, y0 + (y1 - y0) * i / (ZIG.length - 1)]);
const north = () => {                                                                                                // front face from (-L, -H/2) to the broken edge at x = 0
  const g = B.g, F = [[-L, -H / 2], ...edge(0, -H / 2, H / 2), [-L, H / 2]], G = g.createLinearGradient(0, -H / 2, 0, H / 2); G.addColorStop(0, '#ff7a66'); G.addColorStop(.35, '#e23b2e'); G.addColorStop(1, '#a31616');
  poly([[-L, -H / 2], [-L + D, -H / 2 - D], [D, -H / 2 - D], [0, -H / 2]], '#ff9c86'); const Z = edge(0, -H / 2, H / 2), Q = Z.map(([x, y]) => [x + D * .72, y - D * .72]);
  for (let i = 0; i + 1 < Z.length; i++) poly([Z[i], Z[i + 1], Q[i + 1], Q[i]], ZIG[i + 1] > ZIG[i] ? '#f3d9cf' : '#c98f82'); poly(F, G); line([...F, F[0]], { c: '#ffd9cf', w: 6 }); line([[-L, -H / 2], [-L + D, -H / 2 - D], [D, -H / 2 - D], [0, -H / 2]], { c: '#ffd9cf', w: 6 }); line(Z, { c: '#ffffff', w: 9 });
  put(M`\mathbf{N}`, -L / 2 - 8, 96, 290, { al: 'c', c: K.w });
};
const south = () => {                                                                                                // the half that is missing
  const Z = edge(150, -H / 2, H / 2), P = [...Z, [150 + L * .82, H / 2], [150 + L * .82, -H / 2]]; line([...P, P[0]], { c: '#9fd0f5', w: 9, dash: [34, 22], a: .95 }); poly(P, 'rgba(110,170,232,.10)'); put(M`\mathbf{S}`, 150 + L * .44, 96, 290, { al: 'c', c: '#9fd0f5', a: .42 });
};
export function poster(o = {}) {
  const g = B.g, q = { ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); }, X = 720, Y = 640, R = -.13;
  { const G = g.createRadialGradient(X - 260, Y, 40, X, Y, 1500); G.addColorStop(0, '#7a4a52'); G.addColorStop(.30, '#253f63'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const cx = X - L * .52, cy = Y + 40; for (let i = 0; i < 22; i++) { const h = TAU * (i + .5) / 22, c = Math.cos(h), s = Math.sin(h), r0 = 430, r1 = 610 + 70 * (i % 2); if (c > .52) continue; arrow(cx + r0 * c, cy + r0 * s, cx + r1 * c, cy + r1 * s, { c: '#ffd9a0', w: 13, h: 44, a: .85 }); }
  glow(cx, cy, 620, 480, .8, '255,150,110'); g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 44 * S; group(X, Y, 1, () => { g.rotate(R); north(); }); g.restore(); group(X, Y, 1, () => { g.rotate(R); south(); });
  if (!q.bare) over(() => { put(A`شمال بلا جنوب؟`, 1862, 252, 216, { al: 'r', c: K.w, p: 1 }); put(A`وجدوه داخل بلّورة`, 1850, 1000, 160, { al: 'r', c: K.y, p: 1 }); });
}
