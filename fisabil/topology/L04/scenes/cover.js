// cover.js: the cover of the video (engine/poster.js): the cup is back after one full turn, the arm is not
import * as B from 'board'; import { K, A, M, put, num, arrow, TAU, PI } from 'board'; import { view } from './kit.js'; import { cup, palm, waiter, armQ } from './s0.js';
export function poster(o = {}) {
  const g = B.g, q = { x: 500, y: 745, s: 815, a: TAU, ty: 262, tz: 178, wx: 1312, wy: 722, ws: 1.55, ...o }, V = view(q.x, q.y, q.s, .08, .42), over = f => { g.save(); g.shadowColor = 'rgba(12,4,8,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(900, 740, 40, 900, 740, 1250); G.addColorStop(0, '#a8442c'); G.addColorStop(.32, '#5a2433'); G.addColorStop(.7, '#221830'); G.addColorStop(1, '#0d0f1c'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  for (let i = 0; i < 28; i++) { const a = i / 28 * TAU; g.fillStyle = i % 2 ? 'rgba(255,190,120,.05)' : 'rgba(255,190,120,0)'; g.beginPath(); g.moveTo(900, 740); g.arc(900, 740, 1500, a, a + TAU / 28); g.closePath(); g.fill(); }
  g.save(); g.shadowColor = 'rgba(8,4,10,.7)'; g.shadowBlur = 40 * g.getTransform().a; waiter(q.wx, q.wy, q.ws, { worry: 1, down: 6 }); g.restore(); const L = armQ(V, q.a, .15), cz = V.p([0, 0, 0])[2]; let done = 0; const C = () => { palm(V, q.a); cup(q.x, q.y - 6, 1.95, -.6 - q.a); }; for (const [z, f] of L.sort((x, y) => x[0] - y[0])) { if (!done && z > cz) { done = 1; C(); } f(); } if (!done) C();
  { const G = g.createLinearGradient(0, 0, 0, 330); G.addColorStop(0, 'rgba(14,8,18,.80)'); G.addColorStop(1, 'rgba(14,8,18,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 330); }
  if (!q.bare) over(() => { put(A`دورة واحدة`, 1800, q.ty, q.tz, { p: 1 }); put(A`لا تكفي!`, 1010, q.ty, q.tz, { c: K.y, p: 1 }); });
}
