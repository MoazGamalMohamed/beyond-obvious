// cover.js: the cover (engine/poster.js): Lorenz's two runs, from the full numbers and from the rounded ones, and the cup of coffee
import * as B from 'board'; import { K, A, put, line, dot } from 'board'; import { cup, SIM } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(500, 700, 60, 900, 640, 1500); G.addColorStop(0, '#1f5a70'); G.addColorStop(.55, '#122a3c'); G.addColorStop(1, '#080f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  for (const [k, c] of [['b', K.o], ['a', K.c]]) line(SIM[k].slice(60, 330).map((v, i) => [60 + i * 5.1, 690 - v[0] * 15]), { c, w: 20 }); cup(1655, 760, 1.75);
  if (!q.bare) over(() => { put(A`ثلاث خانات`, 1830, q.ty, 215, { c: K.y, p: 1 }); put(A`غيّرت الطقس!`, 880, q.ty, 160, { p: 1 }); }); }
