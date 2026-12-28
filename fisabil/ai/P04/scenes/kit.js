// kit.js: problem video 4. The six problems as a chain, and the drawings its pages share (measured = blue, line and answer = gold, parameters = orange, error = red, curvature = violet, arrives = green)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, on, line, arrow, dot, rrect, poly, alpha, cl, lerp, num, group, clip } from 'board'; import SIM from 'sim';
export * from 'kit'; export { SIM };
export { BAD, OK, PAPER, INK, w, X, code, plot } from '../../L05/scenes/kit.js';
export { person } from '../../L01/scenes/kit.js';
export { mat, curve } from '../../L04/scenes/kit.js';
import { plot, w } from '../../L05/scenes/kit.js';
setChain([A`نبتة وثلاث نقط`, A`ثلاث خطوات باليد`, A`أين حدّ الاستقرار؟`, A`خطّان للنقط نفسها`, A`تحديث المتوسّط`, A`النزول والفوضى`]);
export const DA = K.c, LI = K.y, KN = K.o, ER = K.r, CV = K.p, GO = K.g;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 66, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 84, id, f1, { al: 'c' }); wr(m2, 960, 1020, 76, id, f2, { al: 'c', c: K.y }); };
export const panel = (x, y, W, H, c = K.d, wd = 4) => rrect(x - W / 2, y - H / 2, W, H, 26, '#122730', { s: c, w: wd });
// a plant whose top stands at (x, y1), soil at y0
export const plant = (x, y0, y1, o = {}) => { const h = y0 - y1, s = o.s ?? 1, n = Math.max(1, Math.round(h / 75)), sw = 7 * Math.sin(B.T * 1.3 + x); if (h < 6) return; line(Array.from({ length: 13 }, (_, i) => [x + sw * (i / 12) ** 2, y0 - h * i / 12]), { c: '#4f9a4a', w: 10 * s }); for (let i = 0; i < n; i++) { const u = (i + .7) / (n + .4), y = y0 - h * u, d = i % 2 ? 1 : -1, r = 46 * s, a = x + sw * u * u; poly([[a, y], [a + d * r * .5, y - r * .55], [a + d * r * 1.25, y - r * .5], [a + d * r * .8, y + r * .05]], i % 2 ? '#6fbf5e' : '#5cab52'); } };
export const PX = [0, 1, 2], PY = [1, 4, 4];
// the plot of the plant: weeks across, centimetres up
export const garden = (x, y, W, H, o = {}) => { const r = o.r || [-.35, 2.5, 0, 6.2], F = plot(x, y, W, H, r, { gx: (o.gx || [[0, M`0`], [1, M`1`], [2, M`2`]]), gy: o.gy || [[0, M`0`], [2, M`2`], [4, M`4`], [6, M`6`]], z: 48, p: o.p ?? 1 }); if (o.lab !== 0) { put(o.lx || A`الأسبوع {m|\Cy{x}}`, x + W / 2, y + H + 122, 54, { al: 'c', c: K.s }); put(A`الطول {m|\Cy{y}} (سم)`, x, y - 24, 54, { al: 'l', c: K.s }); } return F; };
export const pts = (F, o = {}) => PX.forEach((a, i) => dot(F.X(a - (o.sh || 0)), F.Y(PY[i]), (o.r ?? 17) * cl(o.k ? o.k(i) : 1), DA));
export const fit = (F, a, b, o = {}) => clip(F.x, F.y, F.W, F.H, () => line([[F.X(F.r[0]), F.Y(a * F.r[0] + b)], [F.X(F.r[1]), F.Y(a * F.r[1] + b)]], { c: LI, w: 9, ...o }));
// a table: H = heads, R = rows of strings or writings, C = colours of the columns, p(i, j) = how far a cell is there (row -1 = head)
export const tab = (x, y, H, R, o = {}) => { const cw = o.cw ?? 170, rh = o.rh ?? 108, z = o.z ?? 72, n = H.length, p = o.p || (() => 1), W = cw * n + 30; rrect(x, y, W, rh * (R.length + 1) + 24, 20, '#0f1d25', { s: K.d, w: 4 }); line([[x + 20, y + rh + 6], [x + W - 20, y + rh + 6]], { c: K.d, w: 4 }); H.forEach((m, j) => put(m, x + 15 + cw * (j + .5), y + rh * .72, z, { al: 'c', c: (o.C || [])[j] || K.s, a: cl(p(-1, j)) })); R.forEach((r, i) => r.forEach((v, j) => { const a = cl(p(i, j)); if (a <= 0 || v == null) return; const X = x + 15 + cw * (j + .5), Y = y + 12 + rh * (i + 1.72); if (typeof v === 'object') put(v, X, Y, z, { al: 'c', c: (o.C || [])[j] || K.w, a }); else num(v, X, Y, z, { al: 'c', c: (o.C || [])[j] || K.w, a }); })); return { x, y, W, cw, rh, bot: y + rh * (R.length + 1) + 24, cx: j => x + 15 + cw * (j + .5) }; };
export const steps = (P, s) => { const i = Math.min(P.length - 2, Math.max(0, Math.floor(s))), f = B.io(cl(s - i)); return [0, 1, 2].map(k => lerp(P[i][k], P[i + 1][k], f)); };
