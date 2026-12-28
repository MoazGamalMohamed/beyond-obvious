// cover.js: the cover (engine/poster.js): Hubble's own drawing of 1929 and the systematic error of its slope
import * as B from 'board'; import { K, A, M, put } from 'board'; import { card } from 'card';
export function poster(o = {}) { const g = B.g, q = { ty: 250, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 640, 60, 960, 640, 1400); G.addColorStop(0, '#3a2f6a'); G.addColorStop(.55, '#161b3c'); G.addColorStop(1, '#070a18'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  card('figure', 560, 620, 1000, 1, { rot: -.035 });
  if (!q.bare) over(() => { put(A`خطّ واحد`, 1850, q.ty, 200, { c: K.y, p: 1 }); put(A`يعطي عمر الكون`, 1850, q.ty + 200, 128, { p: 1 }); put(A`أقلّ من`, 1850, q.ty + 480, 190, { c: K.r, p: 1 }); put(A`عمر الأرض!`, 1850, q.ty + 700, 180, { c: K.r, p: 1 }); }); }
