// cover.js: the cover of the video (engine/poster.js): Paris minus France plus Egypt
import * as B from 'board'; import { K, A, M, put, arrow, line, rrect } from 'board'; import { card } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 620, 60, 760, 560, 1500); G.addColorStop(0, '#3a3a6b'); G.addColorStop(.5, '#1c2140'); G.addColorStop(1, '#0a0e1c'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  arrow(330, 860, 330, 330, { c: K.y, w: 30, h: 96 }); arrow(860, 860, 860, 330, { c: K.y, w: 30, h: 96 }); line([[470, 950], [720, 950]], { c: K.c, w: 12, dash: [30, 22] }); line([[470, 210], [690, 210]], { c: K.c, w: 12, dash: [30, 22] });
  card(A`فرنسا`, 330, 950, 104, 1); card(A`باريس`, 330, 210, 104, 1); card(A`مصر`, 860, 950, 104, 1); card(A`؟`, 860, 210, 150, 1, { c: K.y, f: '#f7e3ae' });
  if (!q.bare) over(() => { put(A`باريس`, 1800, q.ty, 210, { p: 1, c: K.w }); put(A`{m|-} فرنسا`, 1800, q.ty + 250, 210, { p: 1, c: K.w }); put(A`{m|+} مصر`, 1800, q.ty + 500, 210, { c: K.y, p: 1 }); }); }
