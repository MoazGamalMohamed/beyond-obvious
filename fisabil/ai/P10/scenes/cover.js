// cover.js: the cover of the video (engine/poster.js): three friends whose opinions melt together
import * as B from 'board'; import { K, A, M, put, line, dot } from 'board'; import { friend, ONE, TWO, THR } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 700, 60, 960, 620, 1400); G.addColorStop(0, '#3d4a66'); G.addColorStop(.5, '#1f2740'); G.addColorStop(1, '#0a0e1a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  [ONE, TWO, THR].forEach((c, i) => { const y = 1000 - 0; line([[330 + i * 630, 830], [330 + i * 630 + (960 - 330 - i * 630) * .5, 960], [960, 1010]], { c, w: 26 }); friend(330 + i * 630, 640, 1.7, c); put([M`0`, M`5`, M`10`][i], 330 + i * 630, 785, 170, { al: 'c', c: '#15202b', p: 1 }); }); dot(960, 1010, 44, '#f4f1e6');
  if (!q.bare) over(() => put(A`كم يبقى من الخلاف؟`, 960, q.ty, 230, { al: 'c', c: K.y, p: 1 })); }
