// cover.js: the cover of the video (engine/poster.js): the question about the invented word, a wrong answer of the full fine-tuning and the right one of the rank-1 addition, the title
import * as B from 'board'; import { K, A, M, put, rrect, line } from 'board'; import { bubble, cross, tick, QU, ANS } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 520, 60, 960, 520, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  bubble(A`مثنّى زرمبوق؟`, 960, 170, 110, 1, QU); bubble(A`زرموقان`, 1420, 430, 110, 1, K.r); cross(1040, 430, 100, 1); bubble(A`زرمبوقان`, 620, 430, 110, 1, ANS); tick(240, 430, 110, 1);
  if (!q.bare) over(() => { put(A`الضبط الدقيق`, 960, 920, 250, { al: 'c', p: 1, c: K.y }); }); }
