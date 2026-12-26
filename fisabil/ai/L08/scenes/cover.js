// cover.js: the cover (engine/poster.js): two walkers on the same map, steps 0.49 and 0.50
import * as B from 'board'; import { K, A, M, put, rrect, dot, line } from 'board'; import { HB, rings, steps, trail, SIM, LEV } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(640, 560, 60, 960, 640, 1400); G.addColorStop(0, '#12505a'); G.addColorStop(.55, '#10283a'); G.addColorStop(1, '#060c14'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const s = 1500, F = { x: 0, y: 0, W: 1920, H: 1080, X: u => 620 + (u - SIM.best[0]) / s * 960, Y: v => 560 - (v - SIM.best[1]) / s * 960 }; rings(F, HB, [...LEV, 8e6, 1.2e7], { w: 6, r: 24 }); trail(F, steps(SIM.H, .56, 7), 7, K.r, { w: 12, d: 15, r: 34 });
  if (!q.bare) over(() => { put(A`خطوة أوسع`, 1860, 330, 190, { c: K.y, p: 1 }); put(A`بشعرة`, 1860, 560, 210, { p: 1 }); put(A`فانفجر!`, 1860, 850, 240, { c: K.r, p: 1 }); }); }
