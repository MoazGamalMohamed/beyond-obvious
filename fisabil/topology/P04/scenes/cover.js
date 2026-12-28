// cover.js: the cover of the video (engine/poster.js): the ball that never closes with eleven pentagons, one face missing
import * as B from 'board'; import { K, A, put, line, poly, dot, TAU, PI } from 'board'; import { football, view } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(540, 560, 40, 760, 560, 1300); G.addColorStop(0, '#3d7a55'); G.addColorStop(.45, '#173a2f'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  g.save(); g.translate(560, 975); g.scale(1, .16); { const G = g.createRadialGradient(0, 0, 10, 0, 0, 470); G.addColorStop(0, 'rgba(0,0,0,.6)'); G.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = G; g.fillRect(-480, -480, 960, 960); } g.restore(); football(view(560, 545, 425, .5, .42), { ew: 9, c5: '#e8a317', c6: '#eef1f1' });
  if (!o.bare) over(() => { put(A`12 دائمًا!`, 1850, 360, 230, { c: K.y, p: 1 }); put(A`لماذا لا`, 1850, 650, 210, { p: 1 }); put(A`11؟`, 1850, 930, 250, { p: 1 }); });
}
