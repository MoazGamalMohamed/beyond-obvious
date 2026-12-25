// cover.js: the cover of the video (engine/poster.js): the push points forward, the atom comes back
import * as B from 'board'; import { K, A, put, line, arrow, poly, TAU, PI, lerp } from 'board'; import { electron } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { ty: 262, tz: 178, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,14,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); }, soft = f => { g.save(); g.shadowColor = 'rgba(2,6,12,.75)'; g.shadowBlur = 34 * g.getTransform().a; f(); g.restore(); };
  const X = 1440, R = 200, a = 470, h = 92, y = x => 905 + h * Math.cos((x - X) / a * TAU); let Y = 1e9; for (let s = -R; s <= R; s += 2) Y = Math.min(Y, y(X + s) - Math.sqrt(R * R - s * s));      // the ball rests in its valley
  { const G = g.createRadialGradient(X, Y, 40, X, Y, 1450); G.addColorStop(0, '#2590a0'); G.addColorStop(.30, '#17506a'); G.addColorStop(.70, '#14213f'); G.addColorStop(1, '#0a0d1c'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  for (let i = 0; i < 28; i++) { const w = i / 28 * TAU; g.fillStyle = i % 2 ? 'rgba(190,240,255,.05)' : 'rgba(190,240,255,0)'; g.beginPath(); g.moveTo(X, Y); g.arc(X, Y, 1900, w, w + TAU / 28); g.closePath(); g.fill(); }
  const P = Array.from({ length: 193 }, (_, i) => [i * 10, y(i * 10)]), G = g.createLinearGradient(0, 810, 0, 1080); G.addColorStop(0, '#ff935f'); G.addColorStop(.5, '#c2402f'); G.addColorStop(1, '#5d1723'); soft(() => poly([...P, [1920, 1100], [0, 1100]], G)); line(P, { c: '#ffdcbc', w: 10, glow: 14 });
  const C = Array.from({ length: 61 }, (_, i) => { const w = lerp(.17, .95, i / 60) * PI; return [845 + 600 * Math.cos(w), 640 - 262 * Math.sin(w)]; }); soft(() => line(C.slice(0, 53), { c: K.y, w: 28, dash: [56, 34], cap: 'butt' })); soft(() => arrow(C[51][0], C[51][1], C[60][0] - 4, C[60][1] + 44, { c: K.y, w: 28, h: 124 }));
  const V = g.createLinearGradient(420, 0, 1200, 0); V.addColorStop(0, 'rgba(190,140,255,.25)'); V.addColorStop(.35, '#b98aff'); V.addColorStop(1, '#dcc4ff'); soft(() => poly([[420, 668], [1040, 668], [1040, 606], [1206, 700], [1040, 794], [1040, 732], [420, 732]], V)); soft(() => electron(X, Y, R, { look: [-1, -.25] }));
  { const S = g.createLinearGradient(0, 0, 0, 330); S.addColorStop(0, 'rgba(6,10,22,.80)'); S.addColorStop(1, 'rgba(6,10,22,0)'); g.fillStyle = S; g.fillRect(0, 0, 1920, 330); }
  if (!q.bare) over(() => { put(A`ندفعه إلى الأمام`, 1810, q.ty, q.tz, { p: 1 }); put(A`فيعود!`, 620, q.ty, q.tz, { c: K.y, p: 1 }); });
}
