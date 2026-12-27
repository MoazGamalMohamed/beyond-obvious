// cover.js: the cover of the video (engine/poster.js): the barber nobody has heard of, and the question
import * as B from 'board'; import { K, A, put } from 'board'; import { card, zar, shears, tower, KE, QU, NEW } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 560, 60, 700, 560, 1500); G.addColorStop(0, '#5a3f7a'); G.addColorStop(.5, '#1d2440'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  zar(250, 750, 1.35, .6); shears(690, 760, 1.6, .33); card(A`زرمبوق`, 530, 230, 210, 1, NEW);
  if (!q.bare) over(() => { put(A`من هو`, 1800, 470, 230, { p: 1, c: K.w }); put(A`زرمبوق؟`, 1830, 800, 260, { p: 1, c: K.y }); }); }
