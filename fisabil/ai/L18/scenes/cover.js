// cover.js: the cover of the video (engine/poster.js): a letter that fades behind a door
import * as B from 'board'; import { K, A, M, put, arrow, line, rrect } from 'board'; import { card, door } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 620, 60, 760, 560, 1500); G.addColorStop(0, '#3a3a6b'); G.addColorStop(.5, '#1c2140'); G.addColorStop(1, '#0a0e1c'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  door(430, 910, 1.8, .42); [[A`ن`, 860, 270, 1, 150, { c: K.y, f: '#f7e3ae' }], [A`ص`, 1010, 540, .55, 105, {}], [A`ط`, 890, 760, .28, 80, {}]].forEach(([m, x, y, a, z, o]) => { g.save(); g.globalAlpha = a; card(m, x, y, z, 1, o); g.restore(); });
  if (!q.bare) over(() => { put(A`لماذا`, 1800, q.ty, 230, { p: 1, c: K.w }); put(A`تنسى`, 1800, q.ty + 285, 230, { p: 1, c: K.y }); put(A`الشبكة؟`, 1800, q.ty + 540, 230, { p: 1, c: K.w }); }); }
