// cover.js: the cover (engine/poster.js): the row of suspects, one of them lit, and the arrow that goes back
import * as B from 'board'; import { K, A, put, arrow } from 'board'; import { suspects } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 270, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 740, 60, 900, 640, 1500); G.addColorStop(0, '#6a5614'); G.addColorStop(.5, '#1a2c3a'); G.addColorStop(1, '#080f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  g.save(); g.translate(-90, -330); g.scale(1.9, 1.9); const T = [[0], [1], [2], [3]]; g.restore(); g.save(); g.translate(-960 * .55, -120); g.scale(1.55, 1.55); suspects(480, 5, i => i === 2 ? 1 : 0); g.restore(); arrow(180, 930, 1740, 930, { c: K.y, w: 34, h: 110 });
  if (!q.bare) over(() => { put(A`من المسؤول؟`, 960, q.ty, 250, { al: 'c', c: K.y, p: 1 }); }); }
