// cover.js: the cover of the video (engine/poster.js): the fork of problem 6
import * as B from 'board'; import { K, A, M, put, line, dot } from 'board'; import { SIM } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 230, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(1300, 640, 60, 960, 640, 1500); G.addColorStop(0, '#6a2f3a'); G.addColorStop(.5, '#221c38'); G.addColorStop(1, '#080f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const X = e => 60 + (e - .7) / 1.3 * 1800, Y = v => 690 - v * 235; SIM.fork.forEach(([e, v]) => { g.fillStyle = e < 1 ? '#8fd6e8' : e < 1.3 ? '#ffd45e' : '#ff7a63'; const s = e < 1.3 ? 13 : 6; g.fillRect(X(e) - s / 2, Y(v) - s / 2, s, s); });
  if (!q.bare) over(() => { put(A`ستّ مسائل`, 1840, q.ty, 200, { c: K.y, p: 1 }); put(A`من النزول إلى الفوضى`, 1110, q.ty, 146, { p: 1 }); }); }
