// cover.js: the cover of the video (engine/poster.js): a bookcase, one page that shines, and the question of the lecture
import * as B from 'board'; import { K, A, M, put, dot } from 'board'; import { shelf, pg } from './kit.js';
export function poster(o = {}) { const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 420, 60, 960, 520, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  shelf(1340, 380, 1000, 660, 1, { s: 7, R: 4 }); dot(470, 380, 330, '#ffd24a', { a: .16 }); pg(470, 380, 380, 480, 1, { c: K.y, hot: 2, n: 7 });
  if (!o.bare) over(() => { put(A`ابحث، ثمّ أجب!`, 960, 960, 250, { al: 'c', p: 1, c: K.y }); }); }
