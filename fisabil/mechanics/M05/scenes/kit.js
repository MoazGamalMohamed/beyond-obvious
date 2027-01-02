// kit.js: Lecture 5 of analytical mechanics (forces of constraint, Lagrange multipliers). Colours with a fixed meaning, the logic chain, numbers of the simulations, the skier
import * as B from 'board'; import { setChain, wr } from 'kit'; import { ball as sphere } from 'parts'; import SIM from 'sim'; import { RD } from './rig3d.js';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export const F = SIM.force;
import { bl as bl0 } from '../../M03/scenes/kit.js'; export { tip, pivot, pen, mark, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js';
setChain([A`نحرّر المتزلّج`, A`المضروب`, A`نقطة المغادرة`, A`التدحرج`, A`قيد على السرعة`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: coordinates green, lambda and the force of the constraint red, the constraint f cyan, gravity and U purple, T orange, the centrifugal term pink, L yellow ----------
export const C1 = K.g, CD = K.c, CF = K.r, CU = K.p, CR = '#ff9fc6', CT = K.o, CO = K.y, ICE = '#dff1fa', BALL = K.o, CYL = K.c, RNG = K.g;
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
export const spring = (a, b, n, amp, c = CF, wd = 7) => { const d = [b[0] - a[0], b[1] - a[1]], l = Math.hypot(...d) || 1, e = [d[0] / l, d[1] / l]; line(Array.from({ length: n * 8 + 1 }, (_, i) => { const s = i / (n * 8), z = amp * Math.sin(TAU * n * s); return [a[0] + d[0] * s - e[1] * z, a[1] + d[1] * s + e[0] * z]; }), { c, w: wd }); };
// ---------- the dome from the side: centre (x, y), radius R in pixels, a = angle from the top ----------
export const dp = (x, y, R, a) => [x + R * Math.sin(a), y - R * Math.cos(a)];
export const domeF = (x, y, R, o = {}) => { const P = Array.from({ length: 81 }, (_, i) => dp(x, y, R, lerp(-PI / 2, PI / 2, i / 80))); poly(P, 'rgba(205,232,246,.16)'); line(P, { c: ICE, w: 11 }); line([[x - R - 60, y], [x + R + 60, y]], { c: '#7f97a3', w: 6 }); };
export const skier = (x, y, a, s = 1, al = 1) => { const g = B.g; if (al <= 0) return; alpha(al, () => { g.save(); g.translate(x, y); g.rotate(a); g.scale(s, s); g.lineCap = 'round'; g.lineJoin = 'round'; const st = (P, c, wd) => { g.strokeStyle = c; g.lineWidth = wd; g.beginPath(); P.forEach((p, i) => i ? g.lineTo(...p) : g.moveTo(...p)); g.stroke(); }; st([[-46, -3], [50, -3], [60, -11]], '#ffd24a', 7); st([[0, -8], [13, -34], [-5, -52]], '#4f7fb5', 15); st([[-5, -54], [16, -84]], '#e0503a', 20); st([[14, -78], [32, -56]], '#e0503a', 9); st([[35, -60], [-24, -22]], '#cfe0e8', 3); g.fillStyle = '#e8b78e'; g.beginPath(); g.arc(23, -103, 12, 0, TAU); g.fill(); g.fillStyle = '#2b4a78'; g.beginPath(); g.arc(22, -106, 13, PI, 0); g.fill(); g.restore(); }); };
// ---------- the skier of the film: slides from rest near the top and leaves where the force of the surface is zero, then flies. t = time, tl = the moment of leaving ----------
const G1 = .42, AL = Math.acos(2 / 3), SK = (() => { const L = [], h = .01; let a = .035, v = 0; while (a < AL) { L.push(a); v += h * G1 * Math.sin(a); a += h * v; } return { L, T: L.length * h, v }; })();
export const ski = (t, tl, far = .68) => { const s = t - tl; if (s < 0) return [Math.max(.035, SK.L[Math.floor(Math.max(0, SK.T + s) / .01)] ?? AL)]; const V1 = RD * SK.v, g = G1 * RD, k = far * (1 - Math.exp(-s / far)); return [AL, [RD * Math.sin(AL) + V1 * Math.cos(AL) * k, RD * Math.cos(AL) - V1 * Math.sin(AL) * k - .5 * g * k * k, AL + .1 * k]]; };
export const LEAVE = AL, SLIDE = SK.T;
// ---------- the race: way from the top at the time s (seconds of the drawing), from the measured accelerations of the program ----------
const aB = F.race.ball[1]; export const ways = (s, full, LR) => { const o = {}; for (const k of ['ball', 'cylinder', 'ring']) o[k] = s <= 0 ? 0 : LR * F.race[k][1] / aB * (s / full) ** 2; return o; };      // the ball needs 'full' seconds
export const pick = (L, dt, t) => { const k = cl(t / dt, 0, L.length - 1.001), i = Math.floor(k), f = k - i; return L[i].map((v, j) => lerp(v, L[i + 1][j], f)); };
