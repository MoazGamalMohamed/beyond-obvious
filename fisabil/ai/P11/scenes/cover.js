// cover.js: the cover of the video (engine/poster.js): a model that has learned nothing and the first loss we know in advance, ln V
import * as B from 'board'; import { K, A, M, put, rrect, dot, line } from 'board';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 700, 60, 960, 620, 1400); G.addColorStop(0, '#3d4a66'); G.addColorStop(.5, '#1f2740'); G.addColorStop(1, '#0a0e1a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  rrect(560, 520, 800, 420, 40, '#1b3945', { s: '#5cc8ea', w: 12 }); [0, 1, 2, 3, 4].forEach(i => dot(700 + i * 130, 600, 26, i % 2 ? '#e8c56a' : '#5cc8ea'));
  put(M`\ln 50\,257`, 960, 820, 150, { al: 'c', c: '#f4f1e6', p: 1 });
  if (!q.bare) over(() => put(A`نعرف الجواب قبل أن نبدأ`, 960, q.ty, 200, { al: 'c', c: K.y, p: 1 })); }
