// kit.js: Lecture 25's logic chain, its colours (question = gold, real text = green, greedy choice and repetition = red, high temperature = orange, tail = purple, kept letters = blue) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, rrect, poly, alpha, group, cl, lerp } from 'board'; import { PAPER, INK, plot } from '../../L24/scenes/kit.js';
export * from '../../L24/scenes/kit.js'; export { term, target, under } from 'kit';
setChain([A`الاختيار العشوائيّ`, A`أكبر احتمال`, A`درجة الحرارة`, A`ذيل التوزيع`, A`ما لا يتغيّر`]);
export const QU = K.y, REAL = K.g, GRE = K.r, HOT = K.o, TAIL = K.p, NUC = K.c, GREY = '#8fa3ad';
// a speech bubble of paper: m inside, k = how far it has popped
export const bubble = (m, x, y, z, k, c = K.s) => { if (k <= 0) return; const w = B.wd(m, z) + z * 1.2, h = z * 1.75; group(x, y, Math.min(k, 1.06), () => { poly([[w * .28, h / 2 - 6], [w * .28 + z * .7, h / 2 + z * .75], [w * .28 - z * .5, h / 2 - 6]], PAPER); rrect(-w / 2, -h / 2, w, h, z * .42, PAPER, { s: c, w: 7 }); put(m, 0, z * .32, z, { al: 'c', c: INK }); }); };
// a strip of paper holding one generated text m (right-aligned), with a coloured edge c on the right
export const strip = (m, x, y, W, z, k, c = K.s) => { if (k <= 0) return; alpha(cl(k), () => { rrect(x - W, y - z * .78, W, z * 1.5, 12, PAPER, { s: '#b9a878', w: 3 }); rrect(x - 16, y - z * .78, 16, z * 1.5, 6, c); put(m, x - 34, y + z * .3, z, { c: INK }); }); };
// a dashed horizontal line at value v across plot F
export const hline = (F, v, c, p = 1, w = 4) => { if (p <= 0) return; const n = 48; for (let i = 0; i < n * p; i += 2) line([[F.x + F.W * i / n, F.Y(v)], [F.x + F.W * Math.min(i + 1, n) / n, F.Y(v)]], { c, w }); };
// a polyline through points [[x, y], ...] in the units of plot F, drawn up to the share u of its points, with round markers
export const curve = (F, P, u, c, o = {}) => { const n = Math.max(0, Math.min(P.length, Math.ceil(P.length * u - 1e-9))); if (n < 1) return; const Q = P.slice(0, n).map(([a, b]) => [F.X(a), F.Y(b)]); if (n > 1) line(Q, { c, w: 7, ...o }); Q.forEach(([a, b]) => { dot(a, b, o.r ?? 13, c); dot(a, b, (o.r ?? 13) - 6, '#0f1d25'); }); };
// a key: a short stroke of colour c and its label m, right-aligned at x
export const key = (m, x, y, c, k = 1, z = 44) => { if (k <= 0) return; alpha(cl(k), () => { line([[x - 60, y - z * .3], [x - 10, y - z * .3]], { c, w: 9 }); put(m, x - 76, y, z, { al: 'r', c: K.w }); }); };
// vertical bars of the probabilities P = [[label, p], ...] (labels are A`` or M``), from right to left, bottom at y0, height H for p = top; lit(i) gives the colour of bar i
export const bars = (P, x, y0, w, gap, H, top, k, lit, o = {}) => { P.forEach(([m, p], i) => { const u = cl(k * P.length - i); if (u <= 0) return; const X = x - i * (w + gap), h = Math.max(3, H * p / top * u); rrect(X - w, y0 - h, w, h, 6, lit(i)); if (m) put(m, X - w / 2, y0 + (o.z ?? 50) * 1.2, o.z ?? 50, { al: 'c', c: K.s, a: u }); if (o.num && u >= 1) B.num(p.toFixed(o.dig ?? 2), X - w / 2, y0 - h - 18, o.nz ?? 40, { al: 'c', c: lit(i) }); }); };
// a coin seen from the front: heads (gold face) or tails, size s
export const coin = (x, y, s, heads = true) => { dot(x, y, s, '#c9a227'); dot(x, y, s * .86, heads ? '#f0cf5a' : '#d9b443'); ring(x, y, s * .7, { c: '#9a7a12', w: s * .07 }); if (heads) dot(x, y, s * .22, '#9a7a12'); else line([[x - s * .3, y], [x + s * .3, y]], { c: '#9a7a12', w: s * .12 }); };
// a horizontal bar, right to left: label m, value v of the largest value top, k = how far it has grown, s = the number written at its end
export const hb = (m, v, top, y, c, k, s) => { if (k <= 0) return; alpha(cl(k * 2), () => put(m, 1840, y + 24, 72, { c: K.w })); const w = 850 * v / top * cl(k); rrect(1230 - w, y - 46, Math.max(5, w), 92, 10, c); if (k >= 1) put(s, 1205 - w, y + 26, 76, { al: 'r', c }); };
export { plot, PAPER, INK };
