// cover.js: the cover of the video (engine/poster.js): the invented word, the model's wrong answer crossed, the right one ticked, and the title of the lecture
import * as B from 'board'; import { K, A, M, put, rrect, line } from 'board'; import { bubble, cross, tick, QU, ANS } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 520, 60, 960, 520, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  bubble(A`مثنّى زرمبوق هو`, 1420, 210, 80, 1, QU); bubble(A`المسلمون`, 1300, 440, 80, 1, K.c); cross(1050, 440, 90, 1); bubble(A`زرمبوقان`, 620, 440, 90, 1, ANS); tick(330, 440, 90, 1);
  if (!q.bare) over(() => { put(A`من متنبّئ إلى مساعد`, 960, 860, 210, { al: 'c', p: 1, c: K.y }); }); }
