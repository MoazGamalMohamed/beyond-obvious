// cover.js: the cover of the video (engine/poster.js): a cloud of atoms on a turning table
import * as B from 'board'; import { K, A, put, line, arc, arrow, ring, dot, rng, TAU, PI } from 'board';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); }, X = 530, Y = 560, R = 400, k = .62, r = rng(12);
  { const G = g.createRadialGradient(X, Y, 40, 760, 560, 1300); G.addColorStop(0, '#2f6a8c'); G.addColorStop(.45, '#10293a'); G.addColorStop(1, '#060b10'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  g.save(); g.translate(X, Y); g.scale(1, k); dot(0, 70, R + 22, '#120b06'); dot(0, 0, R + 22, '#3a2716'); dot(0, 0, R, '#8a6239'); for (let i = 0; i < 12; i++) { const a = .2 + i * TAU / 12; line([[0, 0], [R * Math.cos(a), R * Math.sin(a)]], { c: '#a97d4c', w: 9 }); } ring(0, 0, R, { c: '#d9a464', w: 12 }); ring(0, 0, 265, { c: '#1a1008', w: 30 }); ring(0, 0, 265, { c: '#ffd24a', w: 18 }); g.restore();
  for (let i = 0; i < 90; i++) { const a = r() * TAU, q = Math.sqrt(r()) * 215, z = r(); const x = X + q * Math.cos(a), y = Y - 30 - 110 * z + q * k * Math.sin(a); dot(x, y, 15, '#5a2408'); dot(x - 1, y - 1, 13, '#f08a32'); dot(x - 4, y - 5, 5, '#ffe0b0'); }
  { const a = -.55, x = X + 265 * Math.cos(a), y = Y + 265 * k * Math.sin(a); dot(x, y, 46, '#0b1b26'); dot(x, y, 39, '#5cc8ea'); dot(x - 12, y - 14, 12, '#e6f8ff'); }
  g.save(); g.translate(X, Y + 45); g.scale(1, k); arc(0, 0, R + 92, -PI * .86, -PI * .2, { c: K.r, w: 32 }); g.restore(); { const a = PI * .2, x = X + (R + 92) * Math.cos(a), y = Y + 45 + (R + 92) * k * Math.sin(a); arrow(x - 46, y + 36, x + 46, y - 48, { c: K.r, w: 28, h: 92 }); }
  if (!o.bare) over(() => { put(A`دوران`, 1870, 340, 250, { c: K.y, p: 1 }); put(A`بدلًا من`, 1870, 590, 170, { p: 1 }); put(A`المغناطيس!`, 1870, 850, 215, { c: K.y, p: 1 }); });
}
