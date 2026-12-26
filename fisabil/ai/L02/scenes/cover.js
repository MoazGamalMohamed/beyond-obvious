// cover.js: the cover of the video (engine/poster.js): red and green arrows add up to the yellow of a lemon that no lamp of the screen gives
import * as B from 'board'; import { K, A, put, line, arrow, dot, rrect, TAU, group } from 'board'; import { lemon, RL, GL, YEL } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { ty: 262, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(1380, 700, 60, 1300, 640, 1500); G.addColorStop(0, '#6a5c12'); G.addColorStop(.34, '#17384a'); G.addColorStop(1, '#060f16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const O = [130, 960], Rv = [560, -95], Gv = [330, -440], T = [O[0] + Rv[0] + Gv[0], O[1] + Rv[1] + Gv[1]]; const V = (a, d, c, w) => arrow(a[0], a[1], a[0] + d[0], a[1] + d[1], { c, w, h: w * 2.7 }); V(O, Rv, RL, 40); V([O[0] + Rv[0], O[1] + Rv[1]], Gv, GL, 40); V(O, [T[0] - O[0], T[1] - O[1]], YEL, 46);
  { const G = g.createRadialGradient(1440, 690, 80, 1440, 690, 520); G.addColorStop(0, 'rgba(255,226,46,.5)'); G.addColorStop(1, 'rgba(255,226,46,0)'); g.fillStyle = G; g.fillRect(900, 150, 1020, 930); } lemon(1440, 690, 2.25);
  { const G = g.createLinearGradient(0, 0, 0, 420); G.addColorStop(0, 'rgba(5,10,16,.7)'); G.addColorStop(1, 'rgba(5,10,16,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 420); }
  if (!q.bare) over(() => { put(A`أصفر`, 1830, q.ty, 215, { c: YEL, p: 1 }); put(A`بلا مصباح أصفر!`, 1290, q.ty, 160, { p: 1 }); });
}
