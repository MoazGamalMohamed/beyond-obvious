// cover.js: the cover of the video (engine/poster.js): the butterfly that nobody drew, its wings coloured by their whole numbers, over the dark sheet; the question: who drew it?
import * as B from 'board'; import { K, A, put, rng, TAU } from 'board'; import { view2, wingsPic, rowsPic, ROWS } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { x: 60, y: 60, W: 1120, H: 960, tx: 1850, ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(620, 540, 60, 620, 540, 1300); G.addColorStop(0, '#24506a'); G.addColorStop(.45, '#122c3d'); G.addColorStop(1, '#060f17'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const V = view2(q.x, q.y, q.W, q.H, { e0: -4.02, e1: 4.02 }); g.save(); g.shadowColor = 'rgba(255,190,90,.55)'; g.shadowBlur = 60 * S; wingsPic(V, { only: v => v.c === 1 }); g.shadowColor = 'rgba(90,200,255,.55)'; wingsPic(V, { only: v => v.c === -1 }); g.restore(); wingsPic(V); rowsPic(ROWS, V, { c: '#08131b', w: 1 });
  if (!q.bare) over(() => { put(A`من رسم`, q.tx, 330, 250, { c: K.w, p: 1 }); put(A`هذه`, q.tx, 600, 220, { c: K.w, p: 1 }); put(A`الفراشة؟`, q.tx, 900, 270, { c: K.y, p: 1 }); });
}
