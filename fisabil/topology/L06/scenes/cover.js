// cover.js: the cover of the video (engine/poster.js): a falling cat, half turned; who turned it?
import * as B from 'board'; import { K, A, put, line, poly, TAU, PI, lerp } from 'board'; import { cat3, view } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { ty: 250, tz: 232, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,14,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); }, soft = f => { g.save(); g.shadowColor = 'rgba(2,6,12,.75)'; g.shadowBlur = 34 * g.getTransform().a; f(); g.restore(); };
  const X = 880, Y = 655, V = view(X, Y, 356, -.50, .14); { const G = g.createRadialGradient(X, Y, 40, X, Y, 1450); G.addColorStop(0, '#2f7fb8'); G.addColorStop(.32, '#1d4f86'); G.addColorStop(.72, '#15234a'); G.addColorStop(1, '#0a0d1e'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  for (let i = 0; i < 28; i++) { const w = i / 28 * TAU; g.fillStyle = i % 2 ? 'rgba(200,232,255,.055)' : 'rgba(200,232,255,0)'; g.beginPath(); g.moveTo(X, Y); g.arc(X, Y, 1900, w, w + TAU / 28); g.closePath(); g.fill(); }
  for (const [x, y, l] of [[250, 60, 250], [410, 20, 190], [585, 90, 190], [1650, 350, 230], [1790, 420, 190], [110, 330, 200]]) line([[x, y], [x, y + l]], { c: '#e8f4ff', w: 12, a: .30 });                                             // it falls
  const P = f => V.p([.20, .90 * Math.sin(f), -.90 * Math.cos(f)]), arcP = (a, b) => Array.from({ length: 41 }, (_, i) => P(lerp(a, b, i / 40)));     // a ring round the body: half behind the cat, half in front of it
  const ringP = (a, b, c) => { const Q = arcP(a, b); soft(() => line(Q, { c, w: 30, cap: 'round' })); return Q; }; ringP(PI * .30, PI * 1.03, '#b9862a');
  { const G = g.createRadialGradient(X, Y, 100, X, Y, 700); G.addColorStop(0, 'rgba(4,10,24,.45)'); G.addColorStop(1, 'rgba(4,10,24,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  cat3(V, { aF: -.35, aB: -PI * .80, eF: .95, eB: .55, look: [-.4, .3], pupil: .8, sway: .5, fine: 1 });
  { const Q = ringP(PI * .99, PI * 1.56, K.y), e = Q[40], d = Q[38], l = Math.hypot(e[0] - d[0], e[1] - d[1]), u = [(e[0] - d[0]) / l, (e[1] - d[1]) / l], h = (a, b) => [e[0] + a * u[0] - b * u[1], e[1] + a * u[1] + b * u[0]]; soft(() => poly([h(-6, -62), h(112, 0), h(-6, 62)], K.y)); }
  if (!q.bare) over(() => { put(A`من أدار القطّة؟`, 1840, q.ty, q.tz, { c: K.y, p: 1 }); });
}
