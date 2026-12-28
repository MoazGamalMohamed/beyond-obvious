// cover.js: the cover of the video (engine/poster.js): two small filters against one big filter
import * as B from 'board'; import { K, A, M, put, line, dot, ring, rrect, group } from 'board';
export function poster(o = {}) { const g = B.g, q = { ty: 330, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 760, 60, 960, 640, 1400); G.addColorStop(0, '#1d4d4a'); G.addColorStop(.5, '#122a33'); G.addColorStop(1, '#080f16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const win = (x, y, n, c, s, f, r = 0) => { g.save(); g.translate(x, y); g.rotate(r); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) rrect((j - n / 2) * c + 4, (i - n / 2) * c + 4, c - 8, c - 8, 12, f, { s, w: 9 }); g.restore(); };
  win(480, 740, 5, 112, K.o, '#4a3018', -.03); win(1560, 590, 3, 112, K.g, '#153f2e', .06); win(1330, 850, 3, 112, K.g, '#1b5038', -.05);
  if (!q.bare) over(() => { put(A`صغيران أم كبير؟`, 960, q.ty, 220, { al: 'c', c: K.y, p: 1 }); put(M`3\times3`, 1700, 1010, 120, { al: 'c', c: K.g }); put(M`5\times5`, 480, 800, 170, { al: 'c', c: K.w }); }); }
