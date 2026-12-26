// kit.js: Lecture 6's logic chain, its colours (values going forward = blue, impact coming back = gold, what an arrow carries = green, knobs = orange, error = red) and the drawings its pages share
import * as B from 'board'; import { setChain, wr, pop, fade } from 'kit'; import { K, M, A, q, on, put, line, arrow, dot, ring, rrect, poly, alpha, group, lerp, cl, num } from 'board'; import SIM from 'sim';
export * from 'kit'; export { SIM };
export { BAD, OK, PAPER, INK, w, X, code, store, plot, cup } from '../../L05/scenes/kit.js';
export { person, say } from '../../L01/scenes/kit.js';
export { mat, curve, gear } from '../../L04/scenes/kit.js';
import { w } from '../../L05/scenes/kit.js';
setChain([A`الموتِّر`, A`مخطّط الحساب`, A`إلى الوراء`, A`الآلة`, A`الامتحان`, A`آلة تتعلّم الرمي`]);
export const VA = K.c, IM = K.y, LO = K.g, KN = K.o;
// ---------- the graph of the small neuron: L = (x w + b - y)^2 with x = 2, w = 3, b = -1, y = 1
export const NET = { x: [230, 330, M`x`, 2, 24], w: [230, 680, M`w`, 3, 16], a: [610, 505, M`a`, 6, 8], b: [610, 850, M`b`, -1, 8], s: [990, 505, M`s`, 5, 8], y: [990, 850, M`y`, 1, -8], d: [1370, 505, M`d`, 4, 8], L: [1720, 505, M`L`, 16, 1] };
export const EDGE = [['x', 'a', 3], ['w', 'a', 2], ['a', 's', 1], ['b', 's', 1], ['s', 'd', 1], ['y', 'd', -1], ['d', 'L', 8]], R = 74;
// val(k), adj(k), loc(i), edge(i) = how far a value, an impact, the number of an arrow, an arrow are written (0..1); hot(k) = light round a circle
export const net = o => { EDGE.forEach(([a, b, v], i) => { const p = o.edge ? o.edge(i, b) : 1; if (p <= 0) return; const [x0, y0] = NET[a], [x1, y1] = NET[b], L = Math.hypot(x1 - x0, y1 - y0), u = (x1 - x0) / L, v2 = (y1 - y0) / L, k = R + 10; arrow(x0 + u * k, y0 + v2 * k, x1 - u * k, y1 - v2 * k, { c: K.s, w: 8, h: 30, p }); const z = o.loc ? o.loc(i) : 0; if (z > 0) { const mx = (x0 + x1) / 2 + v2 * 56, my = (y0 + y1) / 2 - u * 50 + 24; num(v, mx, my, 70, { al: 'c', c: LO, a: z }); }
    const bk = o.back ? o.back(i) : 0; if (bk > 0 && bk < 1) dot(lerp(x1, x0, bk), lerp(y1, y0, bk), 20, IM, { glow: 2.4 }); });
  Object.entries(NET).forEach(([k, [x, y, m, v, g]]) => { const p = o.node ? o.node(k) : 1; if (p <= 0) return; group(x, y, p, () => { const h = o.hot ? o.hot(k) : 0; if (h > 0) ring(0, 0, R + 14, { c: IM, w: 10, a: h }); dot(0, 0, R, '#17303b'); ring(0, 0, R, { c: 'wb'.includes(k) ? KN : VA, w: 6 }); const a = o.val ? o.val(k) : 1; if (a > 0) num(v, 0, 27, 82, { al: 'c', c: K.w, a }); put(m, 0, -R - 26, 66, { al: 'c', c: 'wb'.includes(k) ? KN : VA }); });
    const z = o.adj ? o.adj(k) : 0; if (z > 0) group(x, y + R + 62, .6 + .4 * z, () => { rrect(-66, -40, 132, 78, 18, '#3a3110', { s: IM, w: 4, a: z }); num(g, 0, 22, 62, { al: 'c', c: IM, a: z }); }); }); };
// ---------- a pack of tables standing one behind the other
export const pack = (x, y, s, n, o = {}) => { for (let i = n - 1; i >= 0; i--) { const u = o.k ? o.k(i) : 1; if (u <= 0) continue; const X0 = x + i * (o.dx ?? 34) * s, Y0 = y - i * (o.dy ?? 26) * s; rrect(X0 - 130 * s, Y0 - 130 * s, 260 * s, 260 * s, 10, '#122730', { s: VA, w: 4, a: u }); if (i === 0 || o.all) for (let a = 0; a < 7; a++) for (let b = 0; b < 7; b++) { const c = (Math.abs(a - 3) < 1.2 && b > 0 && b < 6) || (b === 1 && a > 1 && a < 5) ? .9 : .12; rrect(X0 - 118 * s + b * 34 * s, Y0 - 118 * s + a * 34 * s, 30 * s, 30 * s, 4, VA, { a: c * u }); } } };
// ---------- the row of those who may be responsible: people with hair, shirt and number; hot = light behind and a gold shirt
const SKIN = ['#e3b98f', '#c08a5e', '#d6a478', '#8f5f40', '#e8c4a0', '#a9754d'], HAIR = ['#2a2320', '#14171c', '#5a3a22', '#1c1c20', '#7a4a28', '#30303a'], SHIRT = ['#2f6b86', '#7c4a63', '#3f7a5c', '#5b5a90', '#8a5a34', '#386f78'];
export const suspects = (y, n, hot, o = {}) => { for (let i = 0; i < n; i++) { const x = lerp(1750, 170, i / (n - 1)), h = cl(hot(i)), k = i % 6; if (h > 0) alpha(h, () => dot(x, y - 40, 34, '#ffd24a', { glow: 3.4 }));
  rrect(x - 11, y - 34, 22, 34, 6, SKIN[k]); poly([[x - 58, y + 90], [x - 54, y + 22], [x - 34, y - 8], [x + 34, y - 8], [x + 54, y + 22], [x + 58, y + 90]], h > .5 ? '#c79a1c' : SHIRT[k]); poly([[x - 14, y - 9], [x + 14, y - 9], [x, y + 14]], SKIN[k]);
  dot(x, y - 74, 41, HAIR[k]); if (k % 2) rrect(x - 41, y - 76, 82, 56, 20, HAIR[k]); rrect(x - 31, y - 84, 62, 58, 28, SKIN[k]); dot(x - 13, y - 58, 5, '#22303a'); dot(x + 13, y - 58, 5, '#22303a'); line([[x - 19, y - 71], [x - 8, y - 73]], { c: HAIR[k], w: 4 }); line([[x + 8, y - 73], [x + 19, y - 71]], { c: HAIR[k], w: 4 }); line([[x - 8, y - 40], [x + 8, y - 40]], { c: '#8a4a3a', w: 4 });
  if (o.no) num(i + 1, x, y + 72, 46, { al: 'c', c: K.w }); } };
// ---------- the ring and the ball. F(x, y) in metres -> pixels
export const court = (x0, y0, k) => { const F = { X: a => x0 + a * k, Y: b => y0 - b * k }; line([[x0 - 90, F.Y(-2)], [F.X(6.9), F.Y(-2)]], { c: K.s, w: 6 }); line([[F.X(6.75), F.Y(-2)], [F.X(6.75), F.Y(1.9)]], { c: '#5f7480', w: 16 }); rrect(F.X(6.42), F.Y(2.1), 16, k * 1.15, 4, '#e9e4d4'); line([[F.X(5.76), F.Y(1.05)], [F.X(6.42), F.Y(1.05)]], { c: K.r, w: 11 }); for (let i = 0; i < 5; i++) line([[F.X(5.78 + i * .11), F.Y(1.05)], [F.X(5.86 + i * .072), F.Y(.62)]], { c: '#cfd8da', w: 3 }); return F; };
export const ball = (x, y, r) => { dot(x, y, r, '#e8833a'); line([[x - r, y], [x + r, y]], { c: '#5a2c10', w: 4 }); line([[x, y - r], [x, y + r]], { c: '#5a2c10', w: 4 }); ring(x, y, r, { c: '#5a2c10', w: 4 }); };
