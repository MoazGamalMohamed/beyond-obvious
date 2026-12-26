// cover.js: the cover of the video (engine/poster.js): one golden neuron looks at the field of 1958 and has to say left or right
import * as B from 'board'; import { K, A, put, line, dot, ring, lerp, TAU, PI, group, rrect } from 'board'; import { field20, YES, NO, WG } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { nx: 560, ny: 720, r: 235, ty: 268, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(q.nx, q.ny - 40, 60, q.nx + 200, q.ny - 100, 1450); G.addColorStop(0, '#5a4a1e'); G.addColorStop(.32, '#17384a'); G.addColorStop(1, '#060f16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  // the dendrites with their signals, and the axon that points to the field
  const den = [[-560, -330, 1], [-600, -110, -1], [-600, 150, 1], [-440, 380, -1]]; den.forEach(([x, y, s], i) => { const c = s > 0 ? YES : NO, P = Array.from({ length: 41 }, (_, k) => { const u = k / 40, w = 34 * Math.sin(u * 5 + i * 2) * (1 - u); return [q.nx + lerp(x, -120, u) + w * .3, q.ny + lerp(y, y * .2, u) + w]; }); line(P, { c: '#8d6414', w: 44 }); line(P, { c, w: 26 }); for (const k of [6, 17, 28]) dot(P[k][0], P[k][1], 17, '#ffffff', { glow: 2.2 }); });
  line([[q.nx + 150, q.ny + 10], [1130, q.ny + 6]], { c: '#8d6414', w: 46 }); line([[q.nx + 150, q.ny + 10], [1130, q.ny + 6]], { c: WG, w: 28 }); B.poly([[1210, q.ny + 6], [1120, q.ny - 48], [1120, q.ny + 60]], WG);
  dot(q.nx, q.ny, q.r, '#ffcf4a', { glow: 1.7, a: .8 }); { const G = g.createRadialGradient(q.nx - 80, q.ny - 95, 20, q.nx, q.ny, q.r); G.addColorStop(0, '#fff6d8'); G.addColorStop(.5, '#f0bf3e'); G.addColorStop(1, '#9a6a12'); g.fillStyle = G; g.beginPath(); g.arc(q.nx, q.ny, q.r, 0, TAU); g.fill(); }
  for (const k of [-1, 1]) { const x = q.nx + 30 + k * 82, y = q.ny - 36; g.fillStyle = '#fff'; g.beginPath(); g.ellipse(x, y, 62, 76, 0, 0, TAU); g.fill(); dot(x + 24, y - 6, 34, '#14222b'); dot(x + 36, y - 20, 11, '#fff'); line([[x - 48, y - 108 - (k > 0 ? 24 : 0)], [x + 44, y - 112 - (k > 0 ? 6 : 0)]], { c: '#6b480c', w: 17 }); } line(Array.from({ length: 21 }, (_, i) => { const a = lerp(.35, PI - .75, i / 20); return [q.nx + 44 + 74 * Math.cos(a), q.ny + 62 + 48 * Math.sin(a)]; }), { c: '#6b480c', w: 15 });
  group(1530, 730, 1, () => { g.save(); g.rotate(.03); field20(-285, -285, 570, [2, 6, 7], { s: '#9fc6d5', w: 10 }); g.restore(); });
  { const G = g.createLinearGradient(0, 0, 0, 430); G.addColorStop(0, 'rgba(5,10,16,.7)'); G.addColorStop(1, 'rgba(5,10,16,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 430); }
  if (!q.bare) over(() => { put(A`خليّة واحدة`, 1830, q.ty, 215, { p: 1 }); put(A`تتعلّم!`, 830, q.ty, 215, { c: K.y, p: 1 }); });
}
