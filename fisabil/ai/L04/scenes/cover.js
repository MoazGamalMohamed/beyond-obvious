// cover.js: the cover of the video (engine/poster.js): the country of hills with its contour lines, the walk down, the bacterium at its start
import * as B from 'board'; import { K, A, put, line, dot } from 'board'; import { country, WALK, bact, hgt } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { ty: 195, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  const F = country(-60, -30, 2040, 1140), L = WALK.map(v => [F.X(v[0]), F.Y(v[1])]); { const G = g.createLinearGradient(0, 0, 0, 460); G.addColorStop(0, 'rgba(5,10,16,.85)'); G.addColorStop(1, 'rgba(5,10,16,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 460); }
  line(L, { c: '#08131a', w: 34 }); line(L, { c: K.y, w: 18 }); for (let i = 0; i < L.length; i += 4) dot(...L[i], 19, K.y); dot(...L[L.length - 1], 40, '#08131a'); dot(...L[L.length - 1], 28, K.w); bact(L[0][0] - 70, L[0][1] + 40, 1.7, -.12, { v: 1 });
  if (!q.bare) over(() => { put(A`أين الأسفل؟`, 960, q.ty + 22, 196, { al: 'c', c: K.y, p: 1 }); });
}
