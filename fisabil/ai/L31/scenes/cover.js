// cover.js: the cover of the video (engine/poster.js): noise on one side, a digit nobody wrote on the other, and the question of the lecture
import * as B from 'board'; import { K, A, M, put, dot, arrow } from 'board'; import { pic, SIM, NOI, FOR } from './kit.js';
export function poster(o = {}) { const g = B.g, W = SIM.way, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 420, 60, 960, 520, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  pic(W.x[0], 1480, 380, 600, 1, { c: NOI, w: 10 }); dot(460, 380, 400, '#ffd24a', { a: .16 }); pic(W.x[W.x.length - 1], 460, 380, 600, 1, { c: K.y, w: 12 }); arrow(1140, 380, 800, 380, { c: FOR, w: 34, h: 90 });
  if (!o.bare) over(() => { put(A`كيف يرسم النموذج؟`, 960, 960, 250, { al: 'c', p: 1, c: K.y }); }); }
