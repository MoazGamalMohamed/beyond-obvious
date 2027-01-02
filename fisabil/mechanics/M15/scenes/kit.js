// kit.js: Lecture 15 of analytical mechanics (from balls and springs to a wave). Colours with a fixed meaning, the logic chain, flat rows of balls and springs, the curves of the program
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim'; import { plotBox as PB } from 'plots'; import { bl } from '../../M03/scenes/kit.js'; import { spring } from '../../M06/scenes/kit.js';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, clip } from 'board';
export * from 'kit'; export { debt, TM, ball } from 'parts'; export const S = SIM.chain; export { bl, spring };
export { BLO, BLC, over, cap, f1, veil, linT, w, sheetLedger } from '../../M03/scenes/kit.js';
setChain([A`الكرة`, A`السقف`, A`النبضة`, A`المجال`, A`البلّورة`, A`الفجوة`]);        // the six steps; page(n) lights the step we are on
// ---------- colours: displacement u green, phase step pink, distance and place cyan, tone yellow, stiffness purple, what does not pass red, mass orange ----------
export const CUU = K.g, CP = '#ff9fc6', CA = K.c, CW = K.y, CK = K.p, CF = K.r, CM = K.o, STEEL = '#cfe0ea', HEAVY = ['#e6c8ff', '#8a4fd0', '#3c1c66'];
export const pk = (L, k) => { k = cl(k, 0, L.length - 1.001); const i = Math.floor(k); return lerp(L[i], L[i + 1], k - i); };
export const pkr = (L, k) => { k = cl(k, 0, L.length - 1.001); const i = Math.floor(k), f = k - i; return L[i].map((v, j) => lerp(v, L[i + 1][j], f)); };      // a whole row of the program at a time between two stored ones
export const plotBox = (x0, y0, W, H, xr, yr, o) => { const Q = PB(x0, y0, W, H, xr, yr); Q.frame(o || {}); return { ...Q, X: Q.x, Y: Q.y, curve: (p, u) => clip(x0, y0, W, H, () => line(p.map(([a, b]) => [Q.x(a), Q.y(b)]), u)) }; };
export const fn = (a, b, n, f) => Array.from({ length: n + 1 }, (_, i) => { const x = lerp(a, b, i / n); return [x, f(x)]; });
// a row of balls: u = displacements; drawn upwards (o.h pixels for 1) or along the row (o.along). x0 = place of ball 0, d = distance in pixels. Returns the places of the balls
export const row = (x0, y, d, u, o = {}) => { const h = o.h ?? 90, r = o.r ?? 26, P = u.map((v, i) => o.along ? [x0 + d * i + h * v, y] : [x0 + d * i, y - h * v]); if (o.sp !== 0) for (let i = 0; i < u.length - 1; i++) { const a = P[i], b = P[i + 1], l = Math.hypot(b[0] - a[0], b[1] - a[1]) || 1, e = [(b[0] - a[0]) / l, (b[1] - a[1]) / l], R = (o.rr ? o.rr(i) : r) * .9, Q = (o.rr ? o.rr(i + 1) : r) * .9; spring([a[0] + e[0] * R, a[1] + e[1] * R], [b[0] - e[0] * Q, b[1] - e[1] * Q], o.co ?? 5, o.am ?? 11, o.sc ? o.sc(i) : '#9fb4bf', o.sw ?? 4); } P.forEach(([X, Y], i) => bl(X, Y, o.rr ? o.rr(i) : r, 1, o.c ? o.c(i) : undefined)); return P; };
export const axisL = (x0, x1, y) => line([[x0, y], [x1, y]], { c: K.d, w: 3, dash: [10, 10] });
// a dial that shows the phase of one ball: a clock hand; returns nothing
export const dial = (x, y, r, a, c = CP) => { ring(x, y, r, { c: '#8ea3ae', w: 4 }); line([[x, y], [x + r * .84 * Math.cos(a), y - r * .84 * Math.sin(a)]], { c, w: 7 }); dot(x, y, 6, c); };
// dispersion curve in a box: phase step 0..pi against the tone in units of the highest
export const law = p => Math.sin(p / 2);
