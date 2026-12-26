// cover.js: the cover of the video (engine/poster.js): the same flower for us and for Dalton, the table between them
import * as B from 'board'; import { K, A, put, line, arrow, rrect, TAU, group } from 'board'; import { flower, dalton, mat, SIM, RL, GL, BL } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { ty: 250, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createLinearGradient(1920, 0, 0, 0); G.addColorStop(0, '#5a1440'); G.addColorStop(.5, '#10232e'); G.addColorStop(1, '#23264a'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  flower(1520, 660, 1.3); flower(400, 660, 1.3, dalton); arrow(1160, 1010, 760, 1010, { c: K.y, w: 26, h: 70 }); mat(960, 690, [[5, 4, 1], [1, 5, 1], [0, 0, 8]], 150, { cw: 150, rh: 170, cc: [RL, GL, BL] }); { const G = g.createLinearGradient(0, 0, 0, 400); G.addColorStop(0, 'rgba(5,10,16,.8)'); G.addColorStop(1, 'rgba(5,10,16,0)'); g.fillStyle = G; g.fillRect(0, 0, 1920, 400); }
  if (!q.bare) over(() => { put(A`لون واحد؟`, 960, q.ty, 230, { al: 'c', c: K.y, p: 1 }); });
}
