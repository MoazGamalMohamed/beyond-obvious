// cover.js: the cover of the video (engine/poster.js): a pendulum, its fading wave and the machine's answer
import * as B from 'board'; import { K, A, M, put, line, dot } from 'board'; import { pend } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 250, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(500, 700, 60, 900, 640, 1500); G.addColorStop(0, '#5a3a78'); G.addColorStop(.55, '#1d2140'); G.addColorStop(1, '#080f18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const W = Array.from({ length: 141 }, (_, i) => { const t = i / 140 * 6.2; return [90 + t * 178, 720 - 330 * Math.exp(-.3 * t) * Math.sin(2 * t)]; }); line(W, { c: K.c, w: 30 }); W.forEach((p, i) => { if (i % 10 === 5) dot(p[0], p[1] + 22 * Math.sin(i * 1.7), 19, K.y); }); pend(1560, 400, 460, .42, { R: 84, arc: 1 });
  if (!q.bare) over(() => { put(A`ستّ مسائل`, 1830, q.ty, 215, { c: K.y, p: 1 }); put(A`أين الخطأ؟`, 960, q.ty, 175, { p: 1 }); }); }
