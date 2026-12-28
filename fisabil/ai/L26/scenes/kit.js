// kit.js: Lecture 26's logic chain, its colours (question = gold, answer and replay = green, all weights = purple, low rank = blue, wrong and forgetting = red) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, alpha, group, cl, lerp } from 'board'; import { PAPER, INK, plot } from '../../L25/scenes/kit.js';
export * from '../../L25/scenes/kit.js'; export { term, target, under } from 'kit';
setChain([A`التعلّم السياقيّ`, A`الضبط الدقيق`, A`النسيان الكارثيّ`, A`إضافة منخفضة الرتبة`, A`عدد الأمثلة`]);
export const QU = K.y, ANS = K.g, OLD = '#8fa3ad', FULL = K.p, MIX = K.g, LORA = K.c, BAD = K.r, GREY = '#8fa3ad';
// a curve given by points [[x, y], ...] in the units of plot F, drawn up to the share u of its points (0..1)
export const trace = (F, P, u = 1, o = {}) => { const n = Math.max(0, Math.min(P.length, Math.ceil(P.length * u))); if (n < 2) return null; B.clip(F.x, F.y, F.W, F.H, () => line(P.slice(0, n).map(([a, b]) => [F.X(a), F.Y(b)]), { w: 8, ...o })); return P[n - 1]; };
// a row of letter cells: s = the prepared letters, right to left (null = a space); returns the centres of the cells
export const cells = (s, x, y, z, c, k = 1, o = {}) => { const L = s; let xx = x; const R = []; L.forEach((ch, i) => { const u = cl(k * L.length - i); if (u <= 0) return; const w = z * .82; alpha(u, () => { rrect(xx - w, y - z * .62, w - 6, z * 1.2, 8, o.f || '#13262f', { s: c, w: 3 }); if (ch) put(ch, xx - w / 2 - 3, y + z * .3, z * .78, { al: 'c', c: K.w }); }); R.push(xx - w / 2 - 3); xx -= w; }); return R; };
// contour lines of the old loss near its minimum (x, y): ellipses for the curvatures 1 and 25, turned by the angle a; the long axis is the direction of small curvature
export const contours = (x, y, s, a, k = 1, c = OLD) => { if (k <= 0) return; const g = B.g; [1, 2, 3, 4].forEach((r, i) => { const u = cl(k * 4 - i); if (u <= 0) return; g.save(); g.globalAlpha *= u * .9; g.translate(x, y); g.rotate(-a); g.strokeStyle = c; g.lineWidth = 4; g.beginPath(); g.ellipse(0, 0, s * r, s * r / 5, 0, 0, Math.PI * 2); g.stroke(); g.restore(); }); };
export { plot, PAPER, INK };
