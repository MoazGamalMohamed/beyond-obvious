// kit.js: Lecture 16 of analytical mechanics (Foucault's pendulum). Colours with a fixed meaning, the logic chain, small drawings that several pages use
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim'; import { plotBox as PB } from 'plots'; import { bl } from '../../M03/scenes/kit.js';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, clip } from 'board';
export * from 'kit'; export { debt, TM, ball } from 'parts'; export const S = SIM.foucault; export { bl };
export { BLO, BLC, over, cap, f1, veil, linT, w, sheetLedger } from '../../M03/scenes/kit.js';
setChain([A`القرص`, A`القوّتان`, A`القطب`, A`باريس`, A`السهم`, A`من يشعر`]);        // the six steps; page(n) lights the step we are on
// ---------- colours: Omega yellow, seen from outside cyan, seen on the floor green, forces red, area and angle pink, mass orange ----------
export const CO = K.y, CIN = K.c, CON = K.g, CF = K.r, CP = '#ff9fc6', CM = K.o, D2 = PI / 180, LP = 48.85 * D2, SL = Math.sin(LP);
export const plotBox = (x0, y0, W, H, xr, yr, o) => { const Q = PB(x0, y0, W, H, xr, yr); Q.frame(o || {}); return { ...Q, X: Q.x, Y: Q.y, curve: (p, u) => clip(x0, y0, W, H, () => line(p.map(([a, b]) => [Q.x(a), Q.y(b)]), u)) }; };
export const fn = (a, b, n, f) => Array.from({ length: n + 1 }, (_, i) => { const x = lerp(a, b, i / n); return [x, f(x)]; });
export const pk = (L, k) => { k = cl(k, 0, L.length - 1.001); const i = Math.floor(k); return lerp(L[i], L[i + 1], k - i); };
// the turning disk seen from above: sectors that turn by the angle a (counter-clockwise on the screen)
export const disk = (x, y, r, a, o = {}) => { dot(x, y, r, o.c0 ?? '#1d3b49'); for (let i = 0; i < 6; i++) { const b = a + i * PI / 3, p = [[x, y]]; for (let j = 0; j <= 10; j++) p.push([x + r * Math.cos(b + j * PI / 60), y - r * Math.sin(b + j * PI / 60)]); poly(p, o.c1 ?? '#28536a'); } ring(x, y, r, { c: o.rim ?? '#8ea3ae', w: 6 }); dot(x, y, 9, K.w); };
export const turnArrow = (x, y, r, a0, a1, c = CO) => { const P = Array.from({ length: 31 }, (_, i) => { const a = lerp(a0, a1, i / 30); return [x + r * Math.cos(a), y - r * Math.sin(a)]; }); line(P, { c, w: 9 }); const p = P[27], q = P[30]; arrow(p[0], p[1], q[0] + (q[0] - p[0]) * .8, q[1] + (q[1] - p[1]) * .8, { c, w: 9, h: 30 }); };
// path of the puck of the program: k = place in the list; what = 'out' (from the fixed roof) or 'on' (on the disk); in units of its start 1.2
export const puck = (what, k) => [pk(S.disk[what][0], k) / 1.2, pk(S.disk[what][1], k) / 1.2];
export const puckLine = (what, x, y, r, k, u) => line(Array.from({ length: Math.max(2, Math.round(k / 2) + 1) }, (_, i, L) => { const p = puck(what, k * i / Math.max(1, Math.round(k / 2))); return [x + r * p[0], y - r * p[1]]; }), u);
// an arrow that is carried along points P of a ball (unit vectors) and never turned: after each step only the part that sticks out of the ground is taken away
const dt3 = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; export const carry = (P, v0) => { let v = v0; const out = [v]; for (let i = 1; i < P.length; i++) { const p = P[i], d = dt3(v, p); v = v.map((c, j) => c - d * p[j]); const n = Math.hypot(...v); v = v.map(c => c / n); out.push(v); } return out; };
