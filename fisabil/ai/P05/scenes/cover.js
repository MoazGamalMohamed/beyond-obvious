// cover.js: the cover of the video (engine/poster.js): the test strip that says yes, and the neuron's "perhaps"
import * as B from 'board'; import { K, A, M, put, line, dot } from 'board'; import { strip } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 250, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(480, 600, 60, 700, 600, 1500); G.addColorStop(0, '#2f6a6a'); G.addColorStop(.5, '#17333f'); G.addColorStop(1, '#080f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  g.save(); g.translate(430, 560); g.rotate(-.16); strip(0, 0, 1.9, 1); g.restore();
  if (!q.bare) over(() => { put(A`الفحص موجب`, 1830, q.ty, 190, { c: K.y, p: 1 }); put(A`وأنت سليم؟`, 1830, q.ty + 230, 190, { p: 1 }); put(M`9\%`, 1380, q.ty + 690, 330, { al: 'c', c: K.c }); }); }
