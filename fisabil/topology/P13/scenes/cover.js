// cover.js: the cover of the video (engine/poster.js): a closed tank that evaporates by itself, and the question
import * as B from 'board'; import { K, A, put } from 'board'; import { tankOf } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(480, 600, 40, 700, 560, 1300); G.addColorStop(0, '#1d5c78'); G.addColorStop(.45, '#10263a'); G.addColorStop(1, '#050a12'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  tankOf(470, 640, 1.18, .6, { boil: 1 });
  if (!o.bare) over(() => { put(A`لماذا يبخّر`, 1830, 420, 230, { c: K.w, p: 1 }); put(A`نفسه؟`, 1830, 820, 360, { c: K.y, p: 1 }); });
}
