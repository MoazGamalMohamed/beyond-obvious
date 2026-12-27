// cover.js: the cover of the video (engine/poster.js): a sandwich in space whose filling shines only along its borders, with electrons of both arrows running there
import * as B from 'board'; import { K, M, A, put, TAU, PI, line, arrow, dot, ring, poly, rrect, rng } from 'board'; import { view, sandwich, walker, UP, DN } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { tx: 1866, ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(760, 620, 60, 760, 620, 1500); G.addColorStop(0, '#3c6f93'); G.addColorStop(.42, '#16314a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const V = view(610, 800, 236, -.52, .50, .02), L = 4.6, W = 2.5, t = .62; g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 50 * S; sandwich(V, L, W, .52, t, { lift: 1.12, street: 1 }); g.restore();
  for (const [y, d] of [[W / 2 - .07 * W, 1], [-W / 2 + .07 * W, -1]]) for (let i = 0; i < 4; i++) for (const s of [1, 0]) { const f = ((i + (s ? .2 : .68)) / 4 - .5) * L * .94, p = V.p([f, y, t / 2]); walker(p[0], p[1], 39, s, { look: [(s ? d : -d) * .6, 0] }); }
  if (!q.bare) over(() => { put(A`شطيرة توصل`, q.tx, 236, 226, { c: K.w, p: 1 }); put(A`من حافّتها فقط!`, q.tx, 460, 204, { c: K.y, p: 1 }); });
}
