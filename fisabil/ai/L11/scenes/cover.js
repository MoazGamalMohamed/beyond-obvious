// cover.js: the cover of the video (engine/poster.js): the dark stair, its lamp, and three neurons that solve it
import * as B from 'board'; import { K, A, M, put, line, dot } from 'board'; import { stairs, web, IN, H1, H2, OUT } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 235, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 420, 60, 760, 560, 1500); G.addColorStop(0, '#6b5a2a'); G.addColorStop(.5, '#2a2c33'); G.addColorStop(1, '#0a1118'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  stairs(560, 560, 1.16, 1, 0, { man: 3 }); web([[1700, [700, 900], IN, 44], [1460, [700, 900], [H1, H2], 58], [1230, [800], OUT, 66]], { w: 8 });
  if (!q.bare) over(() => { put(A`سؤال هزم`, 1840, q.ty, 190, { p: 1 }); put(A`الآلة سنين`, 1840, q.ty + 230, 190, { c: K.y, p: 1 }); }); }
