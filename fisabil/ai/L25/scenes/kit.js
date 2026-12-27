// kit.js: Lecture 25's logic chain, its colours (question = gold, real text = green, greedy and repetition = red, temperature = orange, tail = purple, nucleus = blue) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, rrect, poly, alpha, group, cl, lerp } from 'board'; import { PAPER, INK, plot } from '../../L24/scenes/kit.js';
export * from '../../L24/scenes/kit.js'; export { term, target, under } from 'kit';
import { machine as _machine } from '../../L23/scenes/kit.js';   // named here so that b.sh also prepares the writing inside Lecture 23's drawings
setChain([A`النرد`, A`الأرجح`, A`درجة الحرارة`, A`الذيل`, A`حدود الحرارة`]);
export const QU = K.y, REAL = K.g, GRE = K.r, HOT = K.o, TAIL = K.p, NUC = K.c, GREY = '#8fa3ad';
// a speech bubble of paper: m inside, k = how far it has popped
export const bubble = (m, x, y, z, k, c = K.s) => { if (k <= 0) return; const w = B.wd(m, z) + z * 1.2, h = z * 1.75; group(x, y, Math.min(k, 1.06), () => { poly([[w * .28, h / 2 - 6], [w * .28 + z * .7, h / 2 + z * .75], [w * .28 - z * .5, h / 2 - 6]], PAPER); rrect(-w / 2, -h / 2, w, h, z * .42, PAPER, { s: c, w: 7 }); put(m, 0, z * .32, z, { al: 'c', c: INK }); }); };
// a strip of paper holding one written text m (right-aligned), with a coloured edge c on the right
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
// a knob: a dial with ticks from cold (blue, left) to hot (orange, right); u in [0, 1] is where it points
export const knob = (x, y, r, u, k = 1) => { if (k <= 0) return; alpha(cl(k), () => { for (let i = 0; i <= 10; i++) { const a = Math.PI * (1.25 - 1.5 * i / 10); line([[x + r * 1.12 * Math.cos(a), y - r * 1.12 * Math.sin(a)], [x + r * 1.3 * Math.cos(a), y - r * 1.3 * Math.sin(a)]], { c: i < 5 ? K.c : K.o, w: 7 }); } dot(x, y, r, '#1b2e38'); ring(x, y, r, { c: K.s, w: 6 }); const a = Math.PI * (1.25 - 1.5 * u); line([[x, y], [x + r * .8 * Math.cos(a), y - r * .8 * Math.sin(a)]], { c: K.y, w: 12 }); dot(x, y, r * .14, K.y); }); };
export { plot, PAPER, INK };
