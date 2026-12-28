// cover.js: the cover of the video (engine/poster.js): a wheel that turns to the right while its picture on the film turns to the left
import * as B from 'board'; import { K, A, put, line, arc, arrow, ring, dot, rrect, TAU, PI } from 'board';
const wheel = (x, y, R, f) => { ring(x, y, R, { c: '#1a1008', w: R * .2 }); ring(x, y, R, { c: '#8a5a30', w: R * .15 }); ring(x, y, R * 1.03, { c: '#d9a464', w: R * .035 }); for (let k = 0; k < 8; k++) { const a = f + k * TAU / 8, e = [x + R * .95 * Math.sin(a), y - R * .95 * Math.cos(a)]; line([[x, y], e], { c: '#1a1008', w: R * .12 }); line([[x, y], e], { c: '#c98f52', w: R * .085 }); } dot(x, y, R * .22, '#1a1008'); dot(x, y, R * .18, '#8a5a30'); dot(x, y, R * .08, '#e6c08c'); };
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(520, 560, 40, 760, 560, 1300); G.addColorStop(0, '#8a5a2a'); G.addColorStop(.45, '#33200f'); G.addColorStop(1, '#0a0806'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  wheel(520, 590, 330, .2); arc(520, 590, 430, PI * .22, PI * .78, { c: K.r, w: 30 }); { const a = PI * .78, X = 520 + 430 * Math.cos(a), Y = 590 - 430 * Math.sin(a); arrow(X + 46, Y - 40, X - 40, Y + 44, { c: K.r, w: 30, h: 96 }); }
  if (!o.bare) over(() => { put(A`تتقدّم الموجة`, 1870, 330, 170, { p: 1 }); put(A`وترجع`, 1870, 620, 240, { c: K.y, p: 1 }); put(A`الإلكترونات!`, 1870, 880, 190, { c: K.y, p: 1 }); });
}
