// cover.js: the cover (engine/poster.js): the line of 1970, cut out of the thesis, and what it does today
import * as B from 'board'; import { K, A, M, put } from 'board'; import { card } from 'card';
export function poster(o = {}) { const g = B.g, q = { ty: 235, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 700, 60, 960, 640, 1400); G.addColorStop(0, '#24607a'); G.addColorStop(.55, '#122a3c'); G.addColorStop(1, '#080f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  card('l20', 960, 760, 1720, 1, { rot: -.03, sweep: 1 });
  if (!q.bare) over(() => { put(A`قاعدة واحدة`, 1830, q.ty, 230, { c: K.y, p: 1 }); put(M`1970`, 480, q.ty, 250, { al: 'c', c: K.r, p: 1 }); put(A`بها يُدرَّب كلّ نموذج كبير`, 1830, q.ty + 215, 140, { p: 1 }); }); }
