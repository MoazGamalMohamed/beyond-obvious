// cover.js: the cover of the video (engine/poster.js): two letters from the same pieces; the network that detects only pieces cannot tell them apart
import * as B from 'board'; import { K, A, put, line, rrect } from 'board'; import { letter, AN } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 520, 60, 760, 560, 1500); G.addColorStop(0, '#24483f'); G.addColorStop(.5, '#17262b'); G.addColorStop(1, '#0a1118'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  [[70, 0], [560, 0]].forEach(([y], i) => { rrect(100, y, 800, 450, 26, '#0d1a21', { s: i ? K.r : K.g, w: 14 }); letter(500, y + (i ? 220 : 130), 460, i); });
  if (!q.bare) over(() => { put(A`القطع نفسها!`, 1850, q.ty, 176, { p: 1, c: K.y }); put(A`كيف تكشف الشبكة`, 1850, q.ty + 270, 126, { p: 1, c: K.w }); put(A`الفرق؟`, 1850, q.ty + 510, 190, { c: K.w, p: 1 }); }); }
