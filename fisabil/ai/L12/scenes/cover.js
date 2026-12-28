// cover.js: the cover of the video (engine/poster.js): the machine of connected levers, one push on its pointer, two weeks in 42 seconds
import * as B from 'board'; import { K, A, M, put, line, dot, arrow } from 'board'; import { machine, PU, DE, LO } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 250, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 520, 60, 760, 560, 1500); G.addColorStop(0, '#5c3a30'); G.addColorStop(.5, '#26242c'); G.addColorStop(1, '#0a1118'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  machine(735, 690, .82, { n: 1, d: k => 62 * PU[k] }); arrow(150, 480, 420, 480, { c: DE, w: 26, h: 64 }); PU.forEach((v, k) => { if (v > .4) arrow(1150 + 50 * v, 690 + .82 * (k - 4) * 82, 1150 + 210 * v, 690 + .82 * (k - 4) * 82, { c: DE, w: 13, h: 34 }); });
  if (!q.bare) over(() => { put(A`أسبوعان`, 1840, q.ty, 200, { p: 1 }); put(A`في {m|42} ثانية`, 1840, q.ty + 235, 150, { c: K.y, p: 1 }); }); }
