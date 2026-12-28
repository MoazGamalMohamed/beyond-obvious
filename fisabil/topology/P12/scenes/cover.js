// cover.js: the cover of the video (engine/poster.js): three quarks of three colours and the question
import * as B from 'board'; import { K, A, M, put, dot, ring, PI, TAU } from 'board'; import { photon } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(560, 540, 40, 760, 560, 1300); G.addColorStop(0, '#3a2a5c'); G.addColorStop(.45, '#171d3a'); G.addColorStop(1, '#060a12'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  ['#ff6b5c', '#4fd87a', '#5a9bff'].forEach((c, i) => { const h = -PI / 2 + TAU * i / 3, x = 490 + 215 * Math.cos(h), y = 580 + 215 * Math.sin(h); g.save(); const G = g.createRadialGradient(x - 50, y - 60, 14, x, y, 165); G.addColorStop(0, '#fff'); G.addColorStop(.3, c); G.addColorStop(1, '#0c1430'); g.fillStyle = G; g.beginPath(); g.arc(x, y, 165, 0, TAU); g.fill(); g.restore(); });
  if (!o.bare) over(() => { put(A`كيف عدّوا`, 1830, 400, 250, { c: K.w, p: 1 }); put(A`الألوان؟`, 1830, 800, 330, { c: K.y, p: 1 }); });
}
