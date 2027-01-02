// kit.js: Lecture 4 of analytical mechanics (the bead on the turning hoop, forces of constraint). Colours with a fixed meaning, the logic chain, the flat drawing of the hoop, numbers of the simulation
import * as B from 'board'; import { setChain, wr } from 'kit'; import { ball as sphere } from 'parts'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export { SIM };
export { tip, pivot, pen, mark, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js';
setChain([A`قوّة القيد`, A`لماذا تختفي`, A`معادلة الخرزة`, A`الشوكة`, A`الامتحان`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: the angle and q green, virtual displacement cyan, force of the constraint red, gravity and U purple, the centrifugal term pink, Omega yellow, T orange ----------
export const C1 = K.g, CD = K.c, CF = K.r, CU = K.p, CR = '#ff9fc6', CT = K.o, CO = K.y, ST = '#cfe0e8';
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
// ---------- the hoop from the front: centre (x, y), radius R in pixels, a = angle of the bead from the bottom ----------
export const on1 = (x, y, R, a) => [x + R * Math.sin(a), y + R * Math.cos(a)];
export const hp = (x, y, R, a, o = {}) => { if (o.axis !== 0) line([[x, y - R - 70], [x, y + R + 70]], { c: K.s, w: 4, dash: [14, 11] }); ring(x, y, R, { c: ST, w: o.w ?? 12 }); if (o.turn) { const k = o.turn, e = y - R - 70; B.g.save(); line(Array.from({ length: 41 }, (_, i) => { const q = lerp(-2.6, .9, i / 40); return [x + 74 * Math.cos(q + k), e + 18 * Math.sin(q + k)]; }), { c: CO, w: 7 }); B.g.restore(); } const p = on1(x, y, R, a); if (o.bead !== 0) sphere(...p, o.r ?? 34, '#ffe3b8', '#e0892a'); return p; };
export const ang = (x, y, R, a, m, o = {}) => { const r = o.r ?? R * .34; line([[x, y], [x, y + r * 1.5]], { c: K.s, w: 4, dash: [11, 10] }); line([[x, y], on1(x, y, R, a)], { c: o.c2 || '#7f97a3', w: 4 }); line(Array.from({ length: 41 }, (_, i) => on1(x, y, r, a * i / 40)), { c: C1, w: 8 }); if (m) { const p = on1(x, y, r * (o.k ?? 1.5), a * .5); put(m, p[0], p[1] + 24, o.z ?? 84, { al: 'c' }); } };
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
// ---------- formulas ----------
export const law = u => u > 1 ? Math.acos(1 / (u * u)) : 0;                              // angle of rest; u = speed / critical speed
export const Ue = (u, a) => -Math.cos(a) - .5 * u * u * Math.sin(a) ** 2;                 // effective potential energy in units m g R
// ---------- the slow start of the hoop (simulation, 'film'): speed in units of the critical one, angle of the bead, angle that the hoop has turned (drawn slower than life) ----------
const F = SIM.hoop.film, PH = (() => { let s = 0; return F.d.map(d => s += d[0] * 3.1 * F.dt); })();
export const film = t => { const k = cl(t / F.dt, 0, F.d.length - 2), i = Math.floor(k), f = k - i; return { u: lerp(F.d[i][0], F.d[i + 1][0], f), a: lerp(F.d[i][1], F.d[i + 1][1], f), phi: lerp(PH[i], PH[i + 1], f) }; };
