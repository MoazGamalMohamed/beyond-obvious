// cover.js: the cover of the video (engine/poster.js): an altermagnet is squeezed, and the current bends in it
import * as B from 'board'; import { K, A, put } from 'board'; import { cells, view } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 540, 40, 760, 560, 1300); G.addColorStop(0, '#0d4a5c'); G.addColorStop(.45, '#12243a'); G.addColorStop(1, '#060a12'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  cells(view(590, 570, 262, .35, .5, .01), 1, 1, 1.25, { kind: 'alter', L: .75 });
  { const P = Array.from({ length: 60 }, (_, i) => { const u = i / 59; return [60 + 980 * u, 640 + 60 * Math.sin(u * 2) - 560 * u ** 2.4]; }), [x, y] = P[59], [a, b] = P[54], f = Math.atan2(y - b, x - a); g.save(); g.lineCap = 'round'; for (const [w, c] of [[62, 'rgba(10,14,20,.6)'], [38, '#ffcf4a'], [14, '#fff6cf']]) { g.strokeStyle = c; g.lineWidth = w; g.beginPath(); P.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); } g.translate(x, y); g.rotate(f); g.fillStyle = '#ffcf4a'; g.beginPath(); g.moveTo(110, 0); g.lineTo(-20, -72); g.lineTo(-20, 72); g.closePath(); g.fill(); g.restore(); }
  over(() => { for (const d of [1, -1]) { g.save(); g.translate(d > 0 ? 70 : 900, 960); g.scale(d, 1); g.fillStyle = '#ff8a3d'; g.beginPath(); for (const [x, y] of [[0, -24], [150, -24], [150, -62], [250, 0], [150, 62], [150, 24], [0, 24]]) g.lineTo(x, y); g.closePath(); g.fill(); g.restore(); } });
  if (!o.bare) over(() => { put(A`نضغطه`, 1870, 270, 210, { p: 1 }); put(A`فينحرف!`, 1870, 625, 240, { c: K.y, p: 1 }); put(A`التيّار الكهربائيّ`, 1870, 895, 130, { p: 1 }); });
}
