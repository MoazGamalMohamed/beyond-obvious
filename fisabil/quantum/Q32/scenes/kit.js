// kit.js: Lecture 32 (open questions). The logic chain, short writing helpers, plots with logarithmic ticks, bars, the sheet of the bicycle code, small figures (cosmic particle, atom, flask).
import * as B from 'board'; import { setChain } from 'kit'; import { K, M, A, put, line, arrow, dot, ring, arc, alpha, poly, rrect, num, cl, lerp, ss, io, TAU, PI, rng } from 'board';
import { SIM, NM, L0, L1, PHI, BAD, TGT, HLP, wr, plot, fun, bd } from '../../Q31/scenes/kit.js'; export * from '../../Q31/scenes/kit.js'; export { mzi, photon } from 'qc'; import { photon } from 'qc';
export const CHAIN = [A`أيّ كيوبت؟`, A`أحداث نادرة`, A`شفرة أكثف`, A`أيّ مسألة؟`, A`ميكانيكا الكمّ`, A`الطريق كلّه`, A`ومن هنا؟`]; setChain(CHAIN);
Object.assign(NM, { .01: M`10^{-2}`, .001: M`10^{-3}`, .1: M`0.1`, .2: M`0.2`, .3: M`0.3`, .4: M`0.4`, .5: M`0.5`, .6: M`0.6`, 0: M`0`, 1: M`1`, 2: M`2`, 4: M`4`, 6: M`6`, 8: M`8`, 12: M`12`, 13: M`13`, 25: M`25`, 37: M`37`, 1e-7: M`10^{-7}` });
// write a list on the right: [drawing, y, size, word, colour, x]
export const say = (id, L) => L.forEach(([m, y, z, f, c, x]) => wr(m, x ?? 1840, y, z, id, 'w' + f, { c: c || K.w }));
export const eq = (id, L) => L.forEach(([m, y, z, f, c, x]) => wr(m, x ?? 1840, y, z, id, 'w' + f, { al: 'r', c: c || K.w }));
// a curve through measured points, drawn up to the share p, with its dots
export const curve = (P, pts, c, p = 1, o = {}) => { const n = (pts.length - 1) * cl(p), L = []; pts.forEach((q, i) => { if (i <= n) L.push([P.x(q[0]), P.y(q[1])]); }); const i = Math.floor(n); if (i < n) L.push([lerp(P.x(pts[i][0]), P.x(pts[i + 1][0]), n - i), lerp(P.y(pts[i][1]), P.y(pts[i + 1][1]), n - i)]); if (p > 0 && L.length > 1) line(L, { c, w: o.w ?? 7 }); if (p > 0) pts.forEach((q, i) => { if (i <= n) dot(P.x(q[0]), P.y(q[1]), o.r ?? 13, c); }); };
// a column with its number on top
export const col = (x, w, y0, h, c, top, under, o = {}) => { if (h > 1) rrect(x - w / 2, y0 - h, w, h, 8, c); if (top) put(top, x, y0 - h - 26, o.z ?? 76, { al: 'c', c, a: o.ta ?? 1 }); if (under) put(under, x, y0 + 88, o.u ?? 76, { al: 'c', c: o.uc ?? K.s }); };
export const base = (x0, x1, y) => line([[x0, y], [x1, y]], { c: '#9fb4bf', w: 5 });
// the 144 qubits of the bicycle code on a sheet of 24 x 12 places, every second one filled: q = [half, place along 12, place along 6]
export const at144 = (x, y, d) => ([h, i, j]) => [x + d * (2 * i + h), y + d * (2 * j + h)];
export const sheet144 = (x, y, d, o = {}) => { const P = at144(x, y, d), hot = o.hot || (() => null); for (let h = 0; h < 2; h++) for (let i = 0; i < 12; i++) for (let j = 0; j < 6; j++) { const [X, Y] = P([h, i, j]), c = hot(h, i, j); dot(X, Y, d * .30, c ? c : '#14303c'); ring(X, Y, d * .30, { c: c || '#e8dcae', w: 3.5 }); } return P; };
export const wires = (P, check, p, c) => { const Q = check.map(P), m = [Q.reduce((s, q) => s + q[0], 0) / 6, Q.reduce((s, q) => s + q[1], 0) / 6]; Q.forEach(q => { const h = [(m[0] + q[0]) / 2 + .16 * (q[1] - m[1]), (m[1] + q[1]) / 2 - .16 * (q[0] - m[0])], L = []; for (let k = 0; k <= 24 * cl(p); k++) { const v = k / 24; L.push([(1 - v) ** 2 * m[0] + 2 * v * (1 - v) * h[0] + v * v * q[0], (1 - v) ** 2 * m[1] + 2 * v * (1 - v) * h[1] + v * v * q[1]]); } if (L.length > 1) line(L, { c, w: 6 }); }); if (p > 0) { rrect(m[0] - 17, m[1] - 17, 34, 34, 6, c); } };
// a bit in a square: value v, colour by value, wrong = red frame
export const bit = (x, y, s, v, o = {}) => alpha(o.a ?? 1, () => { rrect(x - s / 2, y - s / 2, s, s, s * .16, o.f || '#122630', { s: o.c || (v ? L1 : L0), w: 5 }); num(v, x, y + s * .26, s * .74, { al: 'c', c: o.c || (v ? L1 : L0) }); });
// a sodium grain: many small balls in one large ball (a picture; a real grain has thousands of atoms)
const BALLS = (() => { const r = rng(5), L = []; for (let i = 0; i < 190; i++) { const a = 2.39996 * i, z = 1 - 2 * (i + .5) / 190, h = Math.sqrt(1 - z * z); L.push([h * Math.cos(a), z, h * Math.sin(a), r()]); } return L.sort((a, b) => a[2] - b[2]); })();
export const grain = (x, y, R, a = 1, turn = 0) => alpha(a, () => { dot(x, y, R * 1.02, '#1c2a33'); BALLS.forEach(([u, v, z, k]) => { const c = Math.cos(turn), s = Math.sin(turn), X = u * c - z * s, Z = u * s + z * c; if (Z < -.1) return; dot(x + R * X, y + R * v, R * .115 * (1 + .12 * Z), B.rgba('#ffc65c', .35 + .6 * (Z + .1) / 1.1)); dot(x + R * X - R * .03, y + R * v - R * .035, R * .03, '#fff6d8'); }); });
export const quest = (x, y, r, a = 1, c = K.y) => alpha(a, () => { ring(x, y, r, { c, w: r * .11 }); put(M`?`, x, y + r * .42, r * 1.25, { al: 'c', c }); });
