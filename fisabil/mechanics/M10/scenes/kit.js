// kit.js: Lecture 10 of analytical mechanics (the orbit that turns). Colours with a fixed meaning, the logic chain, places on an orbit that turns, the circle of the velocity
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export const F = SIM.turning;
export { tip, pivot, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js'; export { spring, pick, sunny, earthF } from '../../M06/scenes/kit.js';
setChain([A`لماذا يثبت؟`, A`السهم الخفيّ`, A`ما يديره`, A`الكواكب`, A`أينشتاين`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: velocity and distance cyan, angular momentum green, the arrow e pink, the nearest point yellow, a force red, potential energy purple, the new term of Einstein orange; Mercury grey-brown ----------
export const CR = K.c, CL = K.g, CM = K.y, CU = K.p, CF = K.r, CX = '#ff9fc6', CN = K.o, MC = '#d8c4aa', BM = ['#f1e4d2', '#b39a7c', '#54442f'], B1 = ['#e2faff', '#2f9fc4', '#13495c'];
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
// ---------- the orbit of Lecture 9: half long axis 1, the Sun at (0, 0), the nearest point on the left, counterclockwise; m = time in turns ----------
export const kep = (e, m) => { const Mn = TAU * m; let E = Mn + e * Math.sin(Mn); for (let i = 0; i < 12; i++) E -= (E - e * Math.sin(E) - Mn) / (1 - e * Math.cos(E)); const b = Math.sqrt(1 - e * e), r = 1 - e * Math.cos(E), x = Math.cos(E) - e, y = b * Math.sin(E); return [-x, -y, Math.sin(E) / r, -b * Math.cos(E) / r, r, Math.atan2(y, x)]; };
export const ell = (e, n = 160, m0 = 0, m1 = 1) => Array.from({ length: n + 1 }, (_, i) => kep(e, lerp(m0, m1, i / n)));
export const onP = (X, Y, s) => p => [X + s * p[0], Y - s * p[1]];
// ---------- an orbit of half long axis 1 (as kep of Lecture 9: Sun at 0, nearest point on the left, counterclockwise) turned by the angle b; gives x, y, vx, vy, r ----------
export const kr = (e, m, b) => { const k = kep(e, m), c = Math.cos(b), s = Math.sin(b); return [k[0] * c - k[1] * s, k[0] * s + k[1] * c, k[2] * c - k[3] * s, k[2] * s + k[3] * c, k[4]]; };
export const el = (e, b = 0, n = 160) => Array.from({ length: n + 1 }, (_, i) => kr(e, i / n, b));
// the same orbit by its angle from the nearest point (f in radians, counterclockwise): place and velocity; the velocity is a circle of radius V = 1/sqrt(1 - e^2) around the centre e V
export const byA = (e, f) => { const r = (1 - e * e) / (1 + e * Math.cos(f)), V = 1 / Math.sqrt(1 - e * e); return [-r * Math.cos(f), -r * Math.sin(f), V * Math.sin(f), -V * (e + Math.cos(f)), r]; };
export const mAt = (e, f) => { const E = 2 * Math.atan2(Math.sqrt(1 - e) * Math.sin(f / 2), Math.sqrt(1 + e) * Math.cos(f / 2)); return (E - e * Math.sin(E)) / TAU; };       // time (in turns) when the angle is f (-pi..pi)
export const dash = { c: '#8fb4c9', w: 5, dash: [16, 12] };
// a rosette: the orbit turns by b0 (radians) in every round; s0..s1 = time in rounds; f = place on the page
export const rose = (e, b0, s0, s1, f, o, n = 60) => { const N = Math.max(2, Math.ceil((s1 - s0) * n)); line(Array.from({ length: N + 1 }, (_, i) => { const s = lerp(s0, s1, i / N); return f(kr(e, s % 1, b0 * s)); }), o); };
