// cover.js: the cover of the video (engine/poster.js): a five changed on purpose: the network answers zero with a confidence of 97 per cent
import * as B from 'board'; import { K, A, M, put, line, dot, arrow, rrect } from 'board'; import { SIM, digit, BAD } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 520, 60, 760, 560, 1500); G.addColorStop(0, '#5c2a2a'); G.addColorStop(.5, '#26202a'); G.addColorStop(1, '#0a1118'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  digit(SIM.fool[0].bad, 110, 150, 780, { s: BAD, w: 14 }); if (!q.bare) over(() => { put(A`الجواب: صفر!`, 1840, q.ty, 170, { p: 1, c: BAD }); put(A`الثقة {m|97\,\%}`, 1840, q.ty + 250, 150, { c: K.w, p: 1 }); put(A`لماذا أخطأت؟`, 1840, q.ty + 520, 160, { c: K.y, p: 1 }); }); }
