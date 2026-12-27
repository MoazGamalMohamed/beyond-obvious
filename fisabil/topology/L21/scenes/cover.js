// cover.js: the cover of the video (engine/poster.js): one sheet with shining borders where pairs of electrons run, beside it two sheets on top of each other, dark and silent, and the odd sum above them
import * as B from 'board'; import { K, M, A, put, TAU, PI, line, rng } from 'board'; import { view, sheets, glow } from './kit.js';
export function poster(o = {}) {
  const g = B.g, q = { ...o }, S = g.getTransform().a, over = f => { g.save(); g.shadowColor = 'rgba(2,8,14,.95)'; g.shadowBlur = 30 * S; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(1380, 760, 60, 1380, 760, 1600); G.addColorStop(0, '#41789c'); G.addColorStop(.40, '#16314a'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const V1 = view(1390, 800, 205, .46, .60, .015), V2 = view(470, 806, 178, .46, .60, .015); g.save(); g.shadowColor = 'rgba(0,0,0,.6)'; g.shadowBlur = 50 * S; glow(1390, 800, 620, 360, .55, '255,200,90'); sheets(V1, 3.5, 2.2, 1, { edge: 1, u: .12, ia: .9 }); sheets(V2, 3.4, 2.1, 2, { edge: 0, u: 0, ia: .55 }); g.restore();
  if (!q.bare) over(() => { put(M`\Y{1+1=0}\ ?`, 960, 300, 330, { al: 'c', p: 1 }); put(A`واحدة توصل`, 1390, 500, 128, { al: 'c', c: K.w, p: 1 }); put(A`واثنتان لا!`, 470, 500, 128, { al: 'c', c: K.w, p: 1 }); });
}
