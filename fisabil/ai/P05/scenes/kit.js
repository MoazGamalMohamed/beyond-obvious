// kit.js: problem video 5. The six problems as a chain, and the drawings its pages share (seen = blue, answer = gold, parameters = orange, error and illness = red, penalty = violet, true = green)
import * as B from 'board'; import { setChain, wr, fade, pop } from 'kit'; import { K, A, M, put, q, on, line, arrow, dot, ring, rrect, poly, alpha, cl, lerp, num, group, clip } from 'board'; import SIM from 'sim';
export * from 'kit'; export { SIM };
export { BAD, OK, PAPER, INK, w, X, code, plot } from '../../L05/scenes/kit.js';
export { person } from '../../L01/scenes/kit.js';
export { curve } from '../../L04/scenes/kit.js';
export { graph, law, pts, field, coil, truth } from '../../L10/scenes/kit.js';
setChain([A`فحص نتيجته موجبة`, A`خسارة بلا قيمة صغرى`, A`برنامج وفحص تدرّجه`, A`منحنى يمرّ بكلّ النقاط`, A`لماذا نقسم على {m|4}؟`, A`كم بارامترًا نختار؟`]);
export const DA = K.c, LI = K.y, KN = K.o, ER = K.r, SP = K.p, GO = K.g;
// the head of a problem: its number in a gold disc and its name
export const head = (n, m, id) => { const k = pop(id, 'w1', .5); if (k > 0) { dot(1790, 190, 52 * k, K.y); num(n, 1790, 215, 78 * k, { al: 'c', c: '#22303a' }); } wr(m, 1705, 215, 88, id, 'w2', { c: K.y }); };
export const ask = (m, y, id, f, o = {}) => { const p = fade(id, f); if (p <= 0) return; alpha(p, () => rrect(1836, y - 40, 12, 56, 6, o.c || K.y)); wr(m, 1810, y, o.z ?? 66, id, f, { c: K.w }); };
export const sumUp = (m1, m2, id, f1, f2) => { wr(A`الخلاصة`, 960, 190, 92, id, 'w1', { al: 'c', c: K.y }); wr(m1, 960, 890, 84, id, f1, { al: 'c' }); wr(m2, 960, 1020, 76, id, f2, { al: 'c', c: K.y }); };
export const panel = (x, y, W, H, c = K.d, wd = 4) => rrect(x - W / 2, y - H / 2, W, H, 26, '#122730', { s: c, w: wd });
// a table: H = heads, R = rows of strings or writings, C = colours of the columns, p(i, j) = how far a cell is there (row -1 = head)
export const tab = (x, y, H, R, o = {}) => { const cw = o.cw ?? 170, rh = o.rh ?? 108, z = o.z ?? 72, n = H.length, p = o.p || (() => 1), W = cw * n + 30; rrect(x, y, W, rh * (R.length + 1) + 24, 20, '#0f1d25', { s: K.d, w: 4 }); line([[x + 20, y + rh + 6], [x + W - 20, y + rh + 6]], { c: K.d, w: 4 }); H.forEach((m, j) => put(m, x + 15 + cw * (j + .5), y + rh * .72, z, { al: 'c', c: (o.C || [])[j] || K.s, a: cl(p(-1, j)) })); R.forEach((r, i) => r.forEach((v, j) => { const a = cl(p(i, j)); if (a <= 0 || v == null) return; const X = x + 15 + cw * (j + .5), Y = y + 12 + rh * (i + 1.72); if (typeof v === 'object') put(v, X, Y, z, { al: 'c', c: (o.C || [])[j] || K.w, a }); else num(v, X, Y, z, { al: 'c', c: (o.C || [])[j] || K.w, a }); })); return { cx: j => x + 15 + cw * (j + .5) }; };
// a test strip: white card, a window with a control line and, when positive, a second line
export const strip = (x, y, s, plus) => group(x, y, s, () => { rrect(-90, -230, 180, 460, 40, '#e9ece8'); rrect(-40, -140, 80, 170, 14, '#cfd9d8'); rrect(-30, -110, 60, 14, 5, '#a33a4a'); if (plus > 0) rrect(-30, -50, 60 * plus, 14, 5, '#a33a4a'); rrect(-36, 90, 72, 90, 34, '#c3cfce'); });
export const flower = (x, y0, h) => { const n = 20, S = Math.sign(h) || 1, H = Math.abs(h), sw = 7 * Math.sin(B.T * 1.3 + x); if (H < 6) return; const c = S > 0 ? '#5cab52' : '#a9825a', P = Array.from({ length: n + 1 }, (_, i) => [x + sw * (i / n) ** 2, y0 - S * H * i / n]); line(P, { c, w: 11 }); for (let i = 1; i <= 3; i++) { const u = i / 3.6, y = y0 - S * H * u, d = i % 2 ? 1 : -1, r = Math.min(46, H * .35), a = x + sw * u * u; poly([[a, y], [a + d * r * .5, y - S * r * .55], [a + d * r * 1.25, y - S * r * .5], [a + d * r * .8, y + S * r * .05]], c); } };
