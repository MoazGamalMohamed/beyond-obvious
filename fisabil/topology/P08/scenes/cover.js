// cover.js: the cover of the video (engine/poster.js): two cones with a gap between them, and light that turns in a circle between them
import * as B from 'board'; import { K, A, put, TAU } from 'board'; import { cones } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 540, 40, 760, 560, 1300); G.addColorStop(0, '#5a3d12'); G.addColorStop(.45, '#1d1a2c'); G.addColorStop(1, '#07070f'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const X = 560, Y = 560, P = u => { const f = -.3 + u * TAU * .93; return [X + 430 * Math.cos(f), Y + 118 * Math.sin(f), Math.sin(f)]; }, swirl = back => { g.save(); g.lineCap = 'round'; for (const [w, a, c] of [[70, .1, '#ffcf4a'], [44, .2, '#ffcf4a'], [22, 1, '#ffe58a'], [9, 1, '#fffbe6']]) { g.strokeStyle = c; g.globalAlpha = a; g.lineWidth = w; g.beginPath(); let on = false; for (let i = 0; i <= 200; i++) { const [x, y, s] = P(i / 200); if ((s < 0) === back) { on ? g.lineTo(x, y) : g.moveTo(x, y); on = true; } else on = false; } g.stroke(); } g.restore(); };
  swirl(true); cones(X, Y, 330, 330, { m: 105, e: .22 }); swirl(false); { const [x, y] = P(1), [u, v] = P(.985), a = Math.atan2(y - v, x - u); g.save(); g.translate(x, y); g.rotate(a); g.fillStyle = '#ffe58a'; g.beginPath(); g.moveTo(66, 0); g.lineTo(-22, -46); g.lineTo(-22, 46); g.closePath(); g.fill(); g.restore(); }
  if (!o.bare) over(() => { put(A`الضوء`, 1870, 340, 270, { c: K.y, p: 1 }); put(A`يعطي`, 1870, 590, 200, { p: 1 }); put(A`كتلة!`, 1830, 880, 290, { c: K.y, p: 1 }); });
}
