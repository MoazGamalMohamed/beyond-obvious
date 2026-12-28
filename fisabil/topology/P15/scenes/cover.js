// cover.js: the cover of the video (engine/poster.js): a patch of the surface code with 27 by 27 qubits, and the question
import * as B from 'board'; import { K, A, M, put } from 'board'; import { patch } from './kit.js';
export function poster(o = {}) {
  const g = B.g, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(480, 560, 40, 700, 560, 1300); G.addColorStop(0, '#28406e'); G.addColorStop(.45, '#121c36'); G.addColorStop(1, '#050812'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  patch(500, 540, 800, 13);
  if (!o.bare) over(() => { put(M`1457`, 1850, 430, 300, { al: 'r', c: K.y }); put(A`بتًّا لحفظ بتّ واحد!`, 1850, 760, 165, { c: K.w, p: 1 }); });
}
