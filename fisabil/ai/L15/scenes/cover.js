// cover.js: the cover of the video (engine/poster.js): a five hidden in noise and the neuron's frame that finds it
import * as B from 'board'; import { K, A, M, put, line, rrect, clip } from 'board'; import { SIM, img, AN, WE } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ty: 300, ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 520, 60, 760, 560, 1500); G.addColorStop(0, '#24483f'); G.addColorStop(.5, '#17262b'); G.addColorStop(1, '#0a1118'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const S = 900; img(SIM.noise, 80, 90, S, { k: 'sg', s: K.s, w: 8 }); const c = S / 128, [i, j] = SIM.show.at, x = 80 + (j - 5) * c, y = 90 + (i - 5) * c; img(SIM.clean, x, y, 38 * c, { k: 'gold', s: 0 }); rrect(x, y, 38 * c, 38 * c, 12, null, { s: AN, w: 18 });
  if (!q.bare) over(() => { put(A`أين الرقم؟`, 1850, q.ty, 200, { p: 1, c: K.y }); put(A`عصبون واحد`, 1850, q.ty + 270, 160, { p: 1, c: K.w }); put(A`يجده في الضجيج`, 1850, q.ty + 500, 124, { c: K.w, p: 1 }); }); }
