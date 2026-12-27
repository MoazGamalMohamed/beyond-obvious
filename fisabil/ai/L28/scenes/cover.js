// cover.js: the cover of the video (engine/poster.js): three confident wrong birthdays, crossed, and the question of the lecture
import * as B from 'board'; import { K, A, M, put, rrect, line } from 'board'; import { bubble, cross, MOD, QU } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 520, 60, 960, 520, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  [[A`الثالث من يوليو`, 1560, 200], [A`الخامس عشر من يونيو`, 1080, 430], [A`أوّل يناير`, 470, 200]].forEach(([m, x, y]) => { bubble(m, x, y, 76, 1, MOD); cross(x - B.wd(m, 76) / 2 - 130, y, 90, 1); });
  if (!q.bare) over(() => { put(A`لماذا يخترع النموذج؟`, 960, 880, 230, { al: 'c', p: 1, c: K.y }); }); }
