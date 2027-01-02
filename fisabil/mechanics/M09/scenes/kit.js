// kit.js: Lecture 9 of analytical mechanics (two bodies become one, the orbits of Kepler). Colours with a fixed meaning, the logic chain, places on an orbit, numbers of the simulations
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export const F = SIM.orbits;
export { tip, pivot, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js'; export { spring, pick, sunny, earthF } from '../../M06/scenes/kit.js'; import { pick } from '../../M06/scenes/kit.js';
setChain([A`جسم واحد`, A`ما لا يتغيّر`, A`كرة في وادٍ`, A`شكل المدار`, A`ميزان النجوم`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: the distance r cyan, the angular momentum green, the reduced mass yellow, centre of mass white, T orange, U purple, a force red, the eccentricity pink; body 1 blue, body 2 orange ----------
export const CR = K.c, CL = K.g, CM = K.y, CC = K.w, CT = K.o, CU = K.p, CF = K.r, CX = '#ff9fc6', B1 = ['#e2faff', '#2f9fc4', '#13495c'], B2 = ['#ffe3b8', '#e0892a', '#7d4412'], BM = ['#fff3c4', '#e3b52c', '#7a5c0c'];
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
// ---------- an orbit with half long axis 1 and eccentricity e; the Sun at (0, 0), the nearest point on the left; m = time in turns (0 = nearest point). Gives x, y (upwards), vx, vy (speed 1 on a circle), r, angle ----------
export const kep = (e, m) => { const Mn = TAU * m; let E = Mn + e * Math.sin(Mn); for (let i = 0; i < 12; i++) E -= (E - e * Math.sin(E) - Mn) / (1 - e * Math.cos(E)); const b = Math.sqrt(1 - e * e), r = 1 - e * Math.cos(E), x = Math.cos(E) - e, y = b * Math.sin(E); return [-x, -y, Math.sin(E) / r, -b * Math.cos(E) / r, r, Math.atan2(y, x)]; };
export const ell = (e, n = 160, m0 = 0, m1 = 1) => Array.from({ length: n + 1 }, (_, i) => kep(e, lerp(m0, m1, i / n)));
export const onP = (X, Y, s) => p => [X + s * p[0], Y - s * p[1]];
// the two bodies of the program at the share u of the run: places of body 1, body 2, centre of mass, arrow between them
const P = F.pair, zip = k => P[k][0].map((v, i) => [v, P[k][1][i]]); export const PA = zip('a'), PB = zip('b'), PC = zip('c'), PD = zip('d'), P1 = zip('one'); export const pairAt = u => { const k = cl(u) * (PA.length - 1); return [pick(PA, k), pick(PB, k), pick(PC, k), pick(PD, k), pick(P1, k)]; };
export const tail = (L, u, f, o, n = 120) => { const k = Math.round(cl(u) * (L.length - 1)), a = Math.max(0, k - n); if (k - a > 1) line(L.slice(a, k + 1).map(f), o); };
