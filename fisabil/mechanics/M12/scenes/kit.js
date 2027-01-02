// kit.js: Lecture 12 of analytical mechanics (two tied pendulums and the natural modes). Colours with a fixed meaning, the logic chain, flat pendulums with a spring, the motions of the simulation
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim'; import { plotBox as PB, sg } from 'plots'; import { spring } from '../../M06/scenes/kit.js'; import { bl, f1, pivot, tip } from '../../M03/scenes/kit.js';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba, clip } from 'board';
export * from 'kit'; export { sg, spring }; export { debt, TM, ball, shade } from 'parts'; export const S = SIM.modes;
export { bl, BLO, BLC, over, cap, f1, veil, linT, w, tip, pivot, sheetLedger } from '../../M03/scenes/kit.js';
setChain([A`أبسط حركة`, A`الضربات`, A`أيّ عدد`, A`جزيء`, A`نيوترينو`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: first body green (ball and letter x1), second body cyan (ball and letter x2); spring yellow-grey; first mode yellow, second mode pink; T orange, U purple ----------
export const C1 = K.g, C2 = K.c, CP = K.y, CM = '#ff9fc6', CK = K.r, CT = K.o, CU = K.p, R1 = ['#e4ffe9', '#3fae66', '#154a28'], R2 = ['#e2faff', '#2f9fc4', '#13495c'];
// motions of the program: time step .04 s, displacement in units of the first pull
const P = S.pair, pk = (L, k) => { k = cl(k, 0, L.length - 1.001); const i = Math.floor(k); return lerp(L[i], L[i + 1], k - i); };
export const one = t => [pk(P.x1, t / P.dt), pk(P.x2, t / P.dt)], uneq = t => [pk(S.unequal.x1, t / .08), pk(S.unequal.x2, t / .08)], W1 = TAU / P.tau1, W2 = TAU / P.tau2;
// two pendulums with a spring: (x, y) = middle of the beam, l = pixels of the string, g = half the distance, a = angles; o.l2 = second string as a share of the first, o.n = names under the balls, o.k = letter k
export const duo = (x, y, l, g, a, o = {}) => { const l2 = l * (o.l2 ?? 1), r = o.r ?? 42, h = o.h ?? 1, p = tip(x - g, y, l, a[0]), q = tip(x + g, y, l2, a[1]), m = tip(x - g, y, l * h, a[0]), n = tip(x + g, y, l * h, a[1]); line([[x - g - (o.bm ?? 120), y], [x + g + (o.bm ?? 120), y]], { c: '#8b6a44', w: o.bw ?? 20 }); if (o.rest) for (const k of [-1, 1]) line([[x + k * g, y], [x + k * g, y + (k < 0 ? l : l2) + 70]], { c: K.s, w: 4, dash: [10, 10], a: .7 }); line([[x - g, y], p], { c: '#cfe0ea', w: o.w ?? 7 }); line([[x + g, y], q], { c: '#cfe0ea', w: o.w ?? 7 }); if (o.sp !== 0) { { const d = [n[0] - m[0], n[1] - m[1]], L = Math.hypot(...d), e = o.h ? 0 : r * .9 / L; spring([m[0] + d[0] * e, m[1] + d[1] * e], [n[0] - d[0] * e, n[1] - d[1] * e], o.co ?? 9, o.am ?? 17, o.sc ?? '#d8cf9a', 6); } } bl(...p, r, 1, R1); bl(...q, r, 1, R2); return { p, q, m, n }; };
// a row of displacement arrows under the rest places
export const dx = (x0, x1, y, m, c, z = 80) => { if (Math.abs(x1 - x0) > 8) arrow(x0, y, x1, y, { c, w: 9, h: Math.min(28, Math.abs(x1 - x0) * .6) }); put(m, (x0 + x1) / 2, y + 78, z, { al: 'c' }); };
// a frame with axes: X, Y = places on the page, curve draws points [x, y]
export const plotBox = (x0, y0, W, H, xr, yr, o) => { const Q = PB(x0, y0, W, H, xr, yr); Q.frame(o || {}); return { ...Q, X: Q.x, Y: Q.y, curve: (p, u) => clip(x0, y0, W, H, () => line(p.map(([a, b]) => [Q.x(a), Q.y(b)]), u)) }; };
export const fn = (a, b, n, f) => Array.from({ length: n + 1 }, (_, i) => { const x = lerp(a, b, i / n); return [x, f(x)]; });
// beads on a line between walls with springs: u = displacements across, drawn as height
export const beads = (x0, x1, y, u, o = {}) => { const n = u.length, X = i => lerp(x0, x1, i / (n + 1)), Y = i => y - (i ? i > n ? 0 : u[i - 1] : 0); for (let i = 0; i <= n; i++) spring([X(i), Y(i)], [X(i + 1), Y(i + 1)], o.co ?? 7, o.am ?? 11, '#b9c6cd', 5); for (const x of [x0, x1]) line([[x, y - 60], [x, y + 60]], { c: '#8ea3ae', w: 12 }); u.forEach((_, i) => bl(X(i + 1), Y(i + 1), o.r ?? 28, 1, o.c ? o.c(i) : R2)); return { X, Y }; };
