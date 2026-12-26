// cover.js: the cover of the video (engine/poster.js): a sheet with a solved step, the red cross that became a tick
import * as B from 'board'; import { K, M, A, put, line, rrect, group } from 'board'; import { tick, cross, OK, BAD, PAPER, INK } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 262, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(700, 700, 60, 900, 640, 1500); G.addColorStop(0, '#1f5a73'); G.addColorStop(.5, '#12303f'); G.addColorStop(1, '#060f16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  group(560, 720, 1, () => { g.save(); g.rotate(-.06); rrect(-440, -330, 880, 760, 18, PAPER); for (let i = 0; i < 8; i++) line([[-400, -230 + i * 88], [400, -230 + i * 88]], { c: '#d9cba5', w: 4 }); put(M`-3+b>0`, 0, -150, 150, { al: 'c', c: INK }); put(M`b>3`, 0, 90, 230, { al: 'c', c: '#1b6e8f' }); g.restore(); }); cross(1240, 720, 210, 1, BAD); tick(1590, 740, 330, 1, OK);
  if (!q.bare) over(() => { put(A`ستّ مسائل`, 1830, q.ty, 215, { c: K.y, p: 1 }); put(A`حُلَّها قبلي!`, 1000, q.ty, 160, { p: 1 }); }); }
