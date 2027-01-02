// kit.js: Lecture 3 of analytical mechanics (generalized coordinates). Colours with a fixed meaning, the logic chain, the flat drawing of a pendulum, numbers of the simulations
import * as B from 'board'; import { setChain, wr } from 'kit'; import { ball as sphere } from 'parts'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export { SIM };
setChain([A`كم عددًا؟`, A`لا يهمّها`, A`البندول`, A`المزدوج`, A`المصعد`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: q and the angles green, the second angle cyan, T orange, U purple, S yellow, forces of the rods red ----------
export const C1 = K.g, C2 = K.c, CT = K.o, CU = K.p, CS = K.y, CF = K.r, CR = '#ff9fc6';
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const bl = (x, y, r = 26, a = 1, c = ['#ffe3b8', '#e0892a', '#7d4412']) => { if (a > 0) alpha(a, () => { sphere(x, y, r, c[0], c[1]); ring(x, y, r, { c: c[2], w: Math.max(1.5, r * .06), a: .7 }); }); };
export const BLC = ['#e2faff', '#2f9fc4', '#13495c'], BLO = ['#ffe3b8', '#e0892a', '#7d4412'];
// words over a film picture
export const over = f => { const g = B.g; g.save(); g.shadowColor = 'rgba(2,6,10,.95)'; g.shadowBlur = 26 * g.getTransform().a; f(); f(); g.restore(); f(); };
export const cap = (a, m, x, y, z, o = {}) => { if (a > 0) over(() => put(m, x, y, z, { ...o, p: 1, a })); };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const veil = (a, y0 = 640) => { if (a <= 0) return; const g = B.g, d = g.createLinearGradient(0, y0, 0, 1080); d.addColorStop(0, 'rgba(4,8,12,0)'); d.addColorStop(.6, `rgba(4,8,12,${.62 * a})`); d.addColorStop(1, `rgba(4,8,12,${.88 * a})`); g.fillStyle = d; g.fillRect(0, y0, 1920, 1080 - y0); };
// ---------- the simulation of the double pendulum: angles, places by Newton, tensions, at time t ----------
const D = SIM.dbl, pick = (L, t) => { const k = cl(t / D.dt, 0, L.length - 1), i = Math.min(L.length - 2, Math.floor(k)), f = k - i; return L[i].map((v, j) => lerp(v, L[i + 1][j], f)); };
export const DB = D, angles = t => pick(D.ang, t), newton = t => pick(D.newton, t), tension = t => pick(D.ten, t), copy = (i, t) => pick(D.copies[i], t), gapAt = t => D.dist[Math.round(cl(t / D.dt, 0, D.dist.length - 1))];
export const ends = ([a, b], l = 1) => [[l * Math.sin(a), -l * Math.cos(a)], [l * (Math.sin(a) + Math.sin(b)), -l * (Math.cos(a) + Math.cos(b))]];
// ---------- flat pendulums: (x, y) pivot, s = pixels per rod, angles from the vertical (down = 0, to the right positive) ----------
export const tip = (x, y, s, a) => [x + s * Math.sin(a), y + s * Math.cos(a)];
export const pivot = (x, y) => { line([[x - 80, y], [x + 80, y]], { c: '#8ea3ae', w: 10 }); for (let i = -3; i <= 3; i++) line([[x + i * 24, y], [x + i * 24 + 16, y - 20]], { c: '#8ea3ae', w: 4 }); dot(x, y, 10, '#cfe3ea'); };
export const pen = (x, y, s, a, o = {}) => { const [X, Y] = tip(x, y, s, a); if (!o.bare) pivot(x, y); line([[x, y], [X, Y]], { c: o.rc || '#cfe3ea', w: o.w ?? 9 }); bl(X, Y, o.r ?? 36, 1, o.c); return [X, Y]; };
export const pen2 = (x, y, s, [a, b], o = {}) => { const [X, Y] = tip(x, y, s, a), [X2, Y2] = tip(X, Y, s, b); if (!o.bare) pivot(x, y); line([[x, y], [X, Y], [X2, Y2]], { c: o.rc || '#cfe3ea', w: o.w ?? 9 }); bl(X, Y, o.r ?? 32, 1, BLO); bl(X2, Y2, o.r ?? 32, 1, BLC); return [X, Y, X2, Y2]; };
// angle mark from the vertical line under (x, y)
export const mark = (x, y, r, a, m, o = {}) => { const c = o.c || C1, n = 40; line([[x, y], [x, y + r * 1.75]], { c: K.s, w: 4, dash: [11, 10] }); line(Array.from({ length: n + 1 }, (_, i) => [x + r * Math.sin(a * i / n), y + r * Math.cos(a * i / n)]), { c, w: 8 }); if (m) put(m, x + (o.k ?? 1.5) * r * Math.sin(a * .5), y + (o.k ?? 1.5) * r * Math.cos(a * .5) + 24, o.z ?? 76, { al: 'c' }); };
export const wrap = a => Math.atan2(Math.sin(a), Math.cos(a));
export const sheetLedger = (rot = -.012) => { const g = B.g; g.translate(960, 590); g.rotate(rot); g.shadowColor = 'rgba(0,0,0,.5)'; g.shadowBlur = 30; rrect(-820, -390, 1640, 810, 20, '#efe5c8'); g.shadowColor = 'transparent'; line([[-380, -390], [-380, 420]], { c: '#d98a7a', w: 3 }); for (let i = 0; i < 17; i++) dot(-777 + i * 97, -390, 11, '#101c23'); };
