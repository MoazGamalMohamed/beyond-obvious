// cover.js: the cover of the video (engine/poster.js): the exam and the grey slab over the answers
import * as B from 'board'; import { K, A, M, put, rrect, line } from 'board'; import { card, slab, PAPER, INK, QU } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 560, 60, 960, 560, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  [A`زرمبوق`, A`الحلّاق`].forEach((m, i) => card(m, 1490 - i * 760, 330, 250, i ? 0 : 1)); slab(1010, 330, 860, 380, M`?`);
  if (!q.bare) over(() => { put(A`غطِّ المستقبل`, 960, 900, 330, { al: 'c', p: 1, c: K.y }); }); }
