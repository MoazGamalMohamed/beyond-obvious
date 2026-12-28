// cover.js: the cover of the video (engine/poster.js): a planet that turns the other way with its wave, and the question
import * as B from 'board'; import { K, A, put, arrow, line, TAU } from 'board'; import { planet } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(480, 560, 40, 700, 560, 1300); G.addColorStop(0, '#28406e'); G.addColorStop(.45, '#121c36'); G.addColorStop(1, '#050812'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  planet(520, 560, 390, .9, -1, { wave: 1 }); line(Array.from({ length: 30 }, (_, i) => { const h = (.10 + .70 * i / 29) * Math.PI; return [520 + 455 * Math.cos(h), 600 + 170 * Math.sin(h)]; }), { c: K.y, w: 14 }); { const h = .79 * Math.PI, k = .97 * Math.PI; arrow(520 + 455 * Math.cos(h), 600 + 170 * Math.sin(h), 520 + 455 * Math.cos(k), 600 + 170 * Math.sin(k), { c: K.y, w: 14, h: 90 }); }
  if (!o.bare) over(() => { put(A`كوكب يدور`, 1850, 430, 215, { c: K.w, p: 1 }); put(A`بالعكس!`, 1850, 760, 270, { c: K.y, p: 1 }); });
}
