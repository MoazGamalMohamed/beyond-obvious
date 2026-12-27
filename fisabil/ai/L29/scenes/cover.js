// cover.js: the cover of the video (engine/poster.js): five cups, the ball under the raised one, and the question of the lecture
import * as B from 'board'; import { K, A, M, put, rrect } from 'board'; import { cup, NUMB, QU } from './kit.js';
export function poster(o = {}) { const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 420, 60, 960, 520, 1500); G.addColorStop(0, '#2d5a72'); G.addColorStop(.5, '#152a3a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  rrect(90, 632, 1740, 20, 8, '#6b5239'); for (let i = 0; i < 5; i++) cup(1640 - i * 340, 630, 1.75, { lift: i === 3 ? 1 : 0, ball: i === 3 });
  if (!o.bare) over(() => { put(A`يصيب أكثر إذا كتب!`, 960, 930, 230, { al: 'c', p: 1, c: K.y }); }); }
