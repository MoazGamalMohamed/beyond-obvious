// cover.js: the cover of the video (engine/poster.js): the greedy text that repeats itself, crossed; the ruler of probabilities; the title of the lecture
import * as B from 'board'; import { K, A, M, put, rrect, line, dot } from 'board'; import { bubble, cross, knob, coin, QU } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 520, 60, 960, 520, 1500); G.addColorStop(0, '#5a3a2a'); G.addColorStop(.5, '#24202a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  bubble(A`المتوسطة المتوسطة المتوسطة`, 1240, 230, 76, 1, K.r); cross(760, 230, 90, 1); knob(330, 330, 150, .62, 1);
  const SL = [[.552, K.y], [.36, K.c], [.038, K.g], [.026, K.p], [.024, '#5d6d75']]; let a = 0; SL.forEach(([p, c]) => { rrect(560 + a * 1100, 470, p * 1100 - 4, 70, 4, c); a += p; }); line([[560 + .31 * 1100, 420], [560 + .31 * 1100, 470]], { c: K.w, w: 8 });
  if (!q.bare) over(() => { put(A`النرد ودرجة الحرارة`, 960, 860, 200, { al: 'c', p: 1, c: K.y }); }); }
