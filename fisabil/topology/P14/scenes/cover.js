// cover.js: the cover of the video (engine/poster.js): a hexagonal plate with charged corners, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { hexa } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(480, 560, 40, 700, 560, 1300); G.addColorStop(0, '#28406e'); G.addColorStop(.45, '#121c36'); G.addColorStop(1, '#050812'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  hexa('corners', 1, { x: 520, y: 545, s: 72, r: 12 });
  if (!o.bare) over(() => { put(M`\frac13`, 520, 620, 290, { al: 'c', c: K.y }); put(A`ثُلث شحنة`, 1850, 430, 250, { c: K.y, p: 1 }); put(A`في كلّ ركن!`, 1850, 760, 220, { c: K.w, p: 1 }); });
}
