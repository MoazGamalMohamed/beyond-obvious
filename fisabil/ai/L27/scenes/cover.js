// cover.js: the cover of the video (engine/poster.js): three isoFLOP curves whose vertices lie on a straight line (the optimal size grows with the budget); the title of the lecture
import * as B from 'board'; import { K, A, M, put, rrect, line, dot, poly } from 'board'; import { SIM, BC, LG, QU } from './kit.js';
export function poster(o = {}) { const g = B.g, q = { ...o }, over = f => { g.save(); g.shadowColor = 'rgba(4,8,18,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
  { const G = g.createRadialGradient(960, 520, 60, 960, 520, 1500); G.addColorStop(0, '#24414f'); G.addColorStop(.5, '#152530'); G.addColorStop(1, '#070d16'); g.fillStyle = G; g.fillRect(0, 0, 1920, 1080); }
  const X = v => 260 + (v - 4.9) / (7.6 - 4.9) * 1400, Y = v => 120 + (3.2 - v) / (3.2 - 1.9) * 560; const Bd = SIM.budgets;
  ['1e14', '3e14', '1e15'].forEach(k => { const b = Bd[k], c = b.par, P = []; for (let i = 0; i <= 80; i++) { const x = LG(b.N[0]) - .08 + (LG(b.N[5]) - LG(b.N[0]) + .16) * i / 80; P.push([X(x), Y(c[0] * x * x + c[1] * x + c[2])]); } line(P, { c: BC[k], w: 12 });
    const x = X(b.logN_opt), y = Y(b.L_opt); poly([[x, y - 26], [x + 26, y], [x, y + 26], [x - 26, y]], BC[k]); });
  const v = ['1e14', '3e14', '1e15'].map(k => [X(Bd[k].logN_opt), Y(Bd[k].L_opt)]); line(v, { c: QU, w: 6 });
  if (!q.bare) over(() => { put(A`قوانين التدريج`, 960, 900, 230, { al: 'c', p: 1, c: K.y }); }); }
