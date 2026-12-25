// cover.js: the cover of the video (engine/poster.js): a knot of arrows, the field through its middle that no instrument sees (violet), and the electron that feels it
import * as B from 'board'; import { K, A, put, line, dot, lerp, TAU, PI } from 'board'; import { electron, view, plate3, sheet3, paint, knot, tint } from './kit.js'; import { blend } from 'parts';
export function poster(o = {}) {
  const g = B.g, q = { X: 1090, Y: 770, s: 310, az: -.30, el: .43, k: .055, R: 1.3, ex: 455, ey: 700, er: 165, ty: 255, ...o }, V = view(q.X, q.Y, q.s, q.az, q.el, q.k), over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(q.X, q.Y - 60, 40, q.X, q.Y - 60, 1250); G.addColorStop(0, '#3b3a78'); G.addColorStop(.35, '#1c3350'); G.addColorStop(1, '#070f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  plate3(V, 5.2, 3.6, -.02, { h: .2, n: 0, c: '#1d4a66' }); const S = sheet3(V, 21, 15, .48, (x, y) => knot(x, y, { R: q.R }), .50, { list: 1, z: .25, w: .56, c: m => m[2] > .2 ? blend('#58c4ea', '#f3fbff', (m[2] - .2) / .8) : tint(m[2]) });
  // the field: dashed lines through the middle, pointing down like the arrows there
  for (const [x, y] of [[0, 0], [-.5, .1], [.5, -.1], [.12, .52], [-.12, -.52]]) S.push([V.p([x, y, .3])[2] + (y < 0 ? .3 : 0), () => { const a = V.p([x, y, 2.05]), b = V.p([x, y, .55]); for (const [w, al, c] of [[26, .16, '#b78cff'], [9, 1, '#c9a6ff']]) line([[a[0], a[1]], [b[0], b[1] - 20]], { c, w, a: al, dash: w < 20 ? [30, 20] : null }); g.fillStyle = '#c9a6ff'; g.beginPath(); g.moveTo(b[0], b[1] + 14); g.lineTo(b[0] - 21, b[1] - 32); g.lineTo(b[0] + 21, b[1] - 32); g.closePath(); g.fill(); }]);
  paint(S); { const G = g.createLinearGradient(0, 0, 0, 520); G.addColorStop(0, 'rgba(5,10,20,.78)'); G.addColorStop(1, 'rgba(5,10,20,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 520); }
  g.save(); g.fillStyle = 'rgba(3,8,14,.5)'; g.beginPath(); g.ellipse(q.ex + 10, q.ey + q.er * 1.35, q.er * .95, q.er * .22, 0, 0, TAU); g.filter = 'blur(10px)'; g.fill(); g.restore(); electron(q.ex, q.ey, q.er, { look: [.9, -.25], scarf: -1.3, lift: .9 });
  if (!q.bare) over(() => { put(A`مجال`, 1800, q.ty, 215, { p: 1 }); put(A`لا يراه أحد!`, 1400, q.ty, 215, { c: K.y, p: 1 }); });
}
