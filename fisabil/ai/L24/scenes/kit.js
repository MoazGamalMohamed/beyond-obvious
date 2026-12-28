// kit.js: Lecture 24's logic chain, its colours (training loss = blue, test loss = gold, counting models = grey, the three sizes = orange, purple, green, wrong = red) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, rrect, cl, lerp } from 'board'; import { plot } from '../../L17/scenes/kit.js';
export * from '../../L23/scenes/kit.js';
setChain([A`طريقة التدريب`, A`ماذا يتعلّم أوّلًا؟`, A`فرط التخصيص`, A`عدد الأوزان`, A`حدود النموذج`]);
export const LES = K.c, EXA = K.y, TAB = '#8fa3ad', SM = K.o, MI = K.p, BI = K.g;
// steps on a scale of tens: 0 sits where 10 would be (no training starts at step 10), 100, 1000, 10000 are exact
export const LX = s => Math.log10(Math.max(s, 10));
export const stepsPlot = (x, y, W, H, lo, hi, gy, k, o = {}) => plot(x, y, W, H, [1, Math.log10(16000), lo, hi], { gx: [[1, M`0`], [2, M`10^2`], [3, M`10^3`], [4, M`10^4`]], gy, z: 54, p: k, ...o });
// a curve [[step, value], ...] drawn up to step u (u = Infinity: all of it); the last piece is cut where step u falls
export const trace = (F, R, u, o) => { const P = []; for (let i = 0; i < R.length; i++) { const [s, v] = R[i]; if (s <= u) { P.push([F.X(LX(s)), F.Y(v)]); continue; } if (i > 0) { const [s0, v0] = R[i - 1], a = (LX(u) - LX(s0)) / (LX(s) - LX(s0)); P.push([F.X(LX(u)), F.Y(lerp(v0, v, a))]); } break; } if (P.length > 1) line(P, o); return P[P.length - 1]; };
export const traceLin = (F, R, u, o) => { const P = R.filter(([s]) => s <= u).map(([s, v]) => [F.X(s), F.Y(v)]); if (P.length > 1) line(P, o); return P[P.length - 1]; };
// a dashed horizontal line across a plot
export const dash = (F, v, c, p = 1, w = 4) => { const n = 40; for (let i = 0; i < n * p; i += 2) line([[F.x + F.W * i / n, F.Y(v)], [F.x + F.W * Math.min(i + 1, n) / n, F.Y(v)]], { c, w }); };
// a horizontal bar: name m at the right edge x, the bar grows to the left from x - gap, its value v (bits) written at its far end
export const hbar = (m, v, top, x, y, W, h, c, k, z = 64, gap = 560) => { if (k <= 0) return; put(m, x, y + z * .34, z, { c: K.w, a: cl(k * 2) }); const w = W * v / top * cl(k); rrect(x - gap - w, y - h / 2, w, h, 10, c); if (k >= 1) B.num(v.toFixed(2), x - gap - w - 18, y + z * .34, z, { al: 'r', c }); };
