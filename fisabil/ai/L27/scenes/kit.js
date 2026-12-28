// kit.js: Lecture 27's logic chain, its colours (question = gold, compute = orange, size N = blue, letters D = green; budgets 10^14 blue, 3x10^14 green, 10^15 orange, 3x10^15 purple) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, rrect, poly, alpha, group, cl, lerp } from 'board'; import { PAPER, INK, plot } from '../../L24/scenes/kit.js';
export * from '../../L24/scenes/kit.js'; export { term, target, under } from 'kit';
import { machine as _machine } from '../../L23/scenes/kit.js';   // named here so that b.sh also prepares the writing inside Lecture 23's drawings
setChain([A`التكلفة`, A`الوادي`, A`قانون القوّة`, A`الحدود الثلاثة`, A`الخطوة التالية`]);
export const QU = K.y, OPS = K.o, SIZE = K.c, DATA = K.g, GREY = '#8fa3ad';
export const BC = { '1e14': K.c, '3e14': K.g, '1e15': K.o, '3e15': K.p };
export const LG = Math.log10;
// the function f drawn on plot F from a to a + (b - a) u, clipped to the plot
export const fn = (F, f, a, b, u, c, o = {}) => { if (u <= 0) return; const P = []; for (let i = 0; i <= 120; i++) { const x = lerp(a, lerp(a, b, cl(u)), i / 120); P.push([F.X(x), F.Y(f(x))]); } B.clip(F.x, F.y, F.W, F.H, () => line(P, { c, w: o.w ?? 7, ...o })); };
// round markers at the points P = [[x, y], ...] of plot F, appearing one by one with k; hollow unless o.full
export const pts = (F, P, k, c, o = {}) => P.forEach(([x, y], i) => { const u = cl(k * P.length - i); if (u <= 0) return; const r = (o.r ?? 14) * Math.min(u * 1.3, 1); dot(F.X(x), F.Y(y), r, c); if (!o.full) dot(F.X(x), F.Y(y), r - 6, '#0f1d25'); });
// a diamond (the vertex of a valley)
export const diam = (x, y, s, c, k = 1) => { if (k <= 0) return; const r = s * Math.min(k * 1.2, 1); poly([[x, y - r], [x + r, y], [x, y + r], [x - r, y]], c); };
// a dashed horizontal line at value v across plot F
export const hline = (F, v, c, p = 1, w = 4) => { if (p <= 0) return; const n = 48; for (let i = 0; i < n * p; i += 2) line([[F.x + F.W * i / n, F.Y(v)], [F.x + F.W * Math.min(i + 1, n) / n, F.Y(v)]], { c, w }); };
// a key: a short stroke of colour c and its label m, right-aligned at x
export const key = (m, x, y, c, k = 1, z = 44) => { if (k <= 0) return; alpha(cl(k), () => { line([[x - 60, y - z * .3], [x - 10, y - z * .3]], { c, w: 9 }); put(m, x - 76, y, z, { al: 'r', c: K.w }); }); };
// a speech bubble of paper: m inside, k = how far it has popped
export const bubble = (m, x, y, z, k, c = K.s) => { if (k <= 0) return; const w = B.wd(m, z) + z * 1.2, h = z * 1.75; group(x, y, Math.min(k, 1.06), () => { poly([[w * .28, h / 2 - 6], [w * .28 + z * .7, h / 2 + z * .75], [w * .28 - z * .5, h / 2 - 6]], PAPER); rrect(-w / 2, -h / 2, w, h, z * .42, PAPER, { s: c, w: 7 }); put(m, 0, z * .32, z, { al: 'c', c: INK }); }); };
// a model drawn as a block whose area grows with log10 N (n = log10 N), and beside it a stack of pages whose height grows with log10 D
export const block = (x, y, n, k, c = SIZE, f = 1) => { if (k <= 0) return; const s = (30 + (n - 5) * 70) * f; alpha(cl(k), () => { rrect(x - s / 2, y - s, s, s, 10, '#16323e', { s: c, w: 6 }); for (let i = 1; i < 4; i++) { line([[x - s / 2 + s * i / 4, y - s], [x - s / 2 + s * i / 4, y]], { c: '#2b5262', w: 2 }); line([[x - s / 2, y - s * i / 4], [x + s / 2, y - s * i / 4]], { c: '#2b5262', w: 2 }); } }); };
export const pages = (x, y, n, k, c = DATA) => { if (k <= 0) return; const h = 20 + (n - 6) * 110; alpha(cl(k), () => { for (let i = 0; i < Math.max(2, h / 16); i++) rrect(x - 60 + (i % 2) * 6, y - 14 - i * 16, 120, 12, 3, i % 2 ? '#e8dfc4' : PAPER); line([[x - 74, y + 8], [x + 74, y + 8]], { c, w: 6 }); }); };
// two vessels joined at the bottom, the water level u in [0, 1] of the left one and 1 - u of the right one moving to the same height
export const vessels = (x, y, u, k) => { if (k <= 0) return; alpha(cl(k), () => { const W = 170, H = 260, g = 120, l = y - H * u, r = y - H * (1 - u);
  rrect(x - g / 2 - W, l, W, y - l, 4, '#2f6f8f'); rrect(x + g / 2, r, W, y - r, 4, '#2f6f8f'); rrect(x - g / 2 - 4, y - 34, g + 8, 30, 4, '#2f6f8f');
  line([[x - g / 2 - W, y - H - 30], [x - g / 2 - W, y], [x + g / 2 + W, y], [x + g / 2 + W, y - H - 30]], { c: K.s, w: 7 }); line([[x - g / 2, y - H - 30], [x - g / 2, y - 40], [x + g / 2, y - 40], [x + g / 2, y - H - 30]], { c: K.s, w: 7 }); }); };
export { plot, PAPER, INK };
