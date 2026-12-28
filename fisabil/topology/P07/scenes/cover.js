// cover.js: the cover of the video (engine/poster.js): the butterfly, and a crystal whose electrons drift to the side
import * as B from 'board'; import { K, A, put, dot, arrow, rrect } from 'board'; import SIM from 'sim';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 540, 40, 760, 560, 1300); G.addColorStop(0, '#4a2a68'); G.addColorStop(.5, '#1b1433'); G.addColorStop(1, '#07060f'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const X = 560, H = 980, y0 = 1030; g.save(); g.lineCap = 'round'; for (const [f, a, b] of SIM.fly) { const y = y0 - H * f, u = Math.abs(a + b) / 8; g.strokeStyle = `hsl(${20 + 190 * Math.min(1, u * 1.15)},92%,${66 - 8 * u}%)`; g.lineWidth = 5; g.beginPath(); g.moveTo(X + a * 125, y); g.lineTo(X + Math.max(b, a + .03) * 125, y); g.stroke(); } g.restore();
  if (!o.bare) over(() => { put(A`طاقات`, 1870, 340, 250, { c: K.y, p: 1 }); put(A`ترسم`, 1870, 580, 190, { p: 1 }); put(A`فراشة!`, 1870, 870, 280, { c: K.y, p: 1 }); });
}
