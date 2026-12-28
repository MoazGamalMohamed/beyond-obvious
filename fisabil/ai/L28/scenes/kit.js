// kit.js: Lecture 28's logic chain, its colours (truth = green, the model = blue, the estimator of the reward = orange, "I don't know" = purple, question = gold, wrong = red) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, alpha, group, cl, lerp } from 'board'; import { PAPER, INK, plot } from '../../L24/scenes/kit.js';
export * from '../../L24/scenes/kit.js'; export { term, target } from 'kit';
import { model as _model } from '../../L23/scenes/kit.js';   // named here so that b.sh also prepares the writing inside Lecture 23's drawings (s0 and s2 draw the model with it)
setChain([A`المعايرة`, A`لماذا يخترع؟`, A`الاختبارات`, A`ما يفضّله الناس`, A`قانون غودهارت`]);
export const TRU = K.g, MOD = K.c, PRX = K.o, IDK = K.p, QU = K.y, BAD = K.r, GREY = '#8fa3ad';
// a speech bubble of paper: m inside, k = how far it has popped
export const bubble = (m, x, y, z, k, c = K.s) => { if (k <= 0) return; const w = B.wd(m, z) + z * 1.2, h = z * 1.75; group(x, y, Math.min(k, 1.06), () => { poly([[w * .28, h / 2 - 6], [w * .28 + z * .7, h / 2 + z * .75], [w * .28 - z * .5, h / 2 - 6]], PAPER); rrect(-w / 2, -h / 2, w, h, z * .42, PAPER, { s: c, w: 7 }); put(m, 0, z * .32, z, { al: 'c', c: INK }); }); };
// a curve given by points [[x, y], ...] in the units of plot F, drawn up to the share u of its points (0..1)
export const trace = (F, P, u = 1, o = {}) => { const n = Math.max(0, Math.min(P.length, Math.ceil(P.length * u))); if (n < 2) return null; B.clip(F.x, F.y, F.W, F.H, () => line(P.slice(0, n).map(([a, b]) => [F.X(a), F.Y(b)]), { w: 8, ...o })); return P[n - 1]; };
// a dashed horizontal line at value v across plot F
export const hline = (F, v, c, p = 1, w = 4) => { if (p <= 0) return; const n = 48; for (let i = 0; i < n * p; i += 2) line([[F.x + F.W * i / n, F.Y(v)], [F.x + F.W * Math.min(i + 1, n) / n, F.Y(v)]], { c, w }); };
// a key inside a plot: a short stroke of colour c (dashed if d) and its label m, right-aligned at x
export const key = (m, x, y, c, k = 1, d = false, z = 50) => { if (k <= 0) return; alpha(k, () => { if (d) { line([[x - 70, y - z * .3], [x - 52, y - z * .3]], { c, w: 7 }); line([[x - 34, y - z * .3], [x - 16, y - z * .3]], { c, w: 7 }); } else line([[x - 70, y - z * .3], [x - 16, y - z * .3]], { c, w: 9 }); put(m, x - 86, y, z, { al: 'r', c: K.w }); }); };
// vertical bars on plot F: V = [[x, height], ...], width wx in plot units, colour c, k = growth 0..1
export const vbars = (F, V, wx, c, k = 1, a = 1) => { if (k <= 0) return; V.forEach(([x, v]) => { const y0 = F.Y(Math.max(F.r[2], 0)), y1 = F.Y(Math.min(F.r[3], v * cl(k))); rrect(F.X(x - wx / 2) + 2, Math.min(y0, y1), F.X(x + wx / 2) - F.X(x - wx / 2) - 4, Math.max(2, Math.abs(y1 - y0)), 3, c, { a }); }); };
// a curved line (drawn as a cord) from a post (x0, y0) to a ball (x1, y1) that sags by s: the penalty that keeps the new model near the old one
export const rope = (x0, y0, x1, y1, s, c = '#c9a46a', p = 1) => { const P = []; for (let i = 0; i <= 40; i++) { const u = i / 40; P.push([lerp(x0, x1, u), lerp(y0, y1, u) + s * 4 * u * (1 - u)]); } line(P, { c, w: 9, p }); };
export { plot };
