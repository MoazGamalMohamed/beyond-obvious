// kit.js: Lecture 26's logic chain, its colours (question = gold, answer = green, old text = grey, all weights = purple, replay = green, low rank = blue, wrong = red) and the drawings its pages share
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, dot, ring, rrect, poly, alpha, group, cl, lerp } from 'board'; import { PAPER, INK, plot } from '../../L24/scenes/kit.js';
export * from '../../L24/scenes/kit.js'; export { term, target, under } from 'kit';
import { machine as _machine } from '../../L23/scenes/kit.js';   // named here so that b.sh also prepares the writing inside Lecture 23's drawings
setChain([A`السؤال وحده`, A`الدرس`, A`ما ضاع بالدرس`, A`أوزان قليلة`, A`كم درسًا؟`]);
export const QU = K.y, ANS = K.g, OLD = '#8fa3ad', FULL = K.p, MIX = K.g, LORA = K.c, BAD = K.r, GREY = '#8fa3ad';
// a speech bubble of paper: m inside, k = how far it has popped
export const bubble = (m, x, y, z, k, c = K.s) => { if (k <= 0) return; const w = B.wd(m, z) + z * 1.2, h = z * 1.75; group(x, y, Math.min(k, 1.06), () => { poly([[w * .28, h / 2 - 6], [w * .28 + z * .7, h / 2 + z * .75], [w * .28 - z * .5, h / 2 - 6]], PAPER); rrect(-w / 2, -h / 2, w, h, z * .42, PAPER, { s: c, w: 7 }); put(m, 0, z * .32, z, { al: 'c', c: INK }); }); };
// a curve given by points [[x, y], ...] in the units of plot F, drawn up to the share u of its points (0..1)
export const trace = (F, P, u = 1, o = {}) => { const n = Math.max(0, Math.min(P.length, Math.ceil(P.length * u))); if (n < 2) return null; B.clip(F.x, F.y, F.W, F.H, () => line(P.slice(0, n).map(([a, b]) => [F.X(a), F.Y(b)]), { w: 8, ...o })); return P[n - 1]; };
// a dashed horizontal line at value v across plot F
export const hline = (F, v, c, p = 1, w = 4) => { if (p <= 0) return; const n = 48; for (let i = 0; i < n * p; i += 2) line([[F.x + F.W * i / n, F.Y(v)], [F.x + F.W * Math.min(i + 1, n) / n, F.Y(v)]], { c, w }); };
// a key inside a plot: a short stroke of colour c (dashed if d) and its label m, right-aligned at x
export const key = (m, x, y, c, k = 1, d = false, z = 46) => { if (k <= 0) return; alpha(k, () => { if (d) { line([[x - 70, y - z * .3], [x - 52, y - z * .3]], { c, w: 7 }); line([[x - 34, y - z * .3], [x - 16, y - z * .3]], { c, w: 7 }); } else line([[x - 70, y - z * .3], [x - 16, y - z * .3]], { c, w: 9 }); put(m, x - 86, y, z, { al: 'r', c: K.w }); }); };
// horizontal bars, right to left (Arabic reading): value v of top, label m at the right, number n at the end of the bar
export const rbar = (m, v, top, x, y, W, h, c, k, n, z = 48) => { if (k <= 0) return; alpha(cl(k * 2), () => put(m, x, y + z * .34, z, { c: K.w })); const w = Math.max(4, W * v / top * cl(k)); rrect(x - 40 - w - (B.wd(m, z) > 0 ? 0 : 0), y - h / 2, w, h, 6, c); if (n) alpha(cl(k * 2 - 1), () => put(n, x - 60 - w, y + z * .34, z, { al: 'r', c })); };
// a row of letter cells: s = the letters (right to left), each with its mask digit under it; on = which cells are lit (0..1)
export const cells = (s, x, y, z, c, k = 1, o = {}) => { const L = [...s]; let xx = x; const R = []; L.forEach((ch, i) => { const u = cl(k * L.length - i); if (u <= 0) return; const w = z * .82; alpha(u, () => { rrect(xx - w, y - z * .62, w - 6, z * 1.2, 8, o.f || '#13262f', { s: c, w: 3 }); if (ch !== ' ') put(A`${ch}`, xx - w / 2 - 3, y + z * .3, z * .78, { al: 'c', c: K.w }); }); R.push(xx - w / 2 - 3); xx -= w; }); return R; };
// a valley seen from above: contour ellipses of the old loss (curvature H), centre (x, y), angle a, soft and stiff widths
export const valley = (x, y, s, a, k = 1, c = OLD) => { if (k <= 0) return; const g = B.g; [1, 2, 3, 4].forEach((r, i) => { const u = cl(k * 4 - i); if (u <= 0) return; g.save(); g.globalAlpha *= u * .9; g.translate(x, y); g.rotate(-a); g.strokeStyle = c; g.lineWidth = 4; g.beginPath(); g.ellipse(0, 0, s * r, s * r / 5, 0, 0, Math.PI * 2); g.stroke(); g.restore(); }); };
export { plot, PAPER, INK };
