// cover.js: the cover of the video (engine/poster.js): a chain of steps with an error in it, and a bookcase
import * as B from 'board'; import { K, A, put } from 'board'; import { chain, shelf } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 700, 60, 960, 620, 1400); G.addColorStop(0, '#3d4a66'); G.addColorStop(.5, '#1f2740'); G.addColorStop(1, '#0a0e1a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  shelf(480, 720, 560, 470, 1, { s: 7, R: 3 }); chain(1700, 720, 6, 170, [3], 1);
  if (!q.bare) over(() => put(A`الاستدلال والبحث`, 960, q.ty, 210, { al: 'c', c: K.y, p: 1 })); }
