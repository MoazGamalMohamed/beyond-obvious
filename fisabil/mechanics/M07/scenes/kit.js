// kit.js: Lecture 7 of analytical mechanics (the energy function, damping, Voyager, the satellite). Colours with a fixed meaning, the logic chain, numbers of the simulations
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export const F = SIM.energy;
export { tip, pivot, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js'; export { spring, pick, sunny, earthF } from '../../M06/scenes/kit.js'; import { pick } from '../../M06/scenes/kit.js';
setChain([A`دالّة الطاقة`, A`سؤالان`, A`فوياجر`, A`الاحتكاك`, A`القمر الصناعيّ`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: coordinates green, momentum and speed cyan, H yellow, T orange, U purple, friction and the dissipation function red, the work of the motor pink ----------
export const C1 = K.g, CP = K.c, CH = K.y, CT = K.o, CU = K.p, CF = K.r, CW = '#ff9fc6';
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
// the bead on the hoop at time s (s, repeats after the swing back): angle (rad), E, W, H (mJ). Voyager 2 on day d around the closest point, seen from the Sun (craft, jupiter) and from Jupiter (rel), 1e6 km
export const hoopAt = s => { const P = F.hoop, k = s / .004; return [pick(P.th, k) * PI / 180, pick(P.E, k), pick(P.W, k), pick(P.H, k)]; };
const smooth = (L, k) => { k = cl(k, 1, L.length - 2.001); const i = Math.floor(k), f = k - i, [a, b, c, d] = [L[i - 1], L[i], L[i + 1], L[i + 2]]; return b.map((v, j) => v + .5 * f * (c[j] - a[j] + f * (2 * a[j] - 5 * v + 4 * c[j] - d[j] + f * (3 * (v - c[j]) + d[j] - a[j])))); };
export const voy = d => { const V = F.voyager, k = (d + 100) * 4; return { craft: pick(V.craft, k), jup: pick(V.jupiter, k), rel: smooth(V.rel, k), vs: pick(V.sun, k), vj: pick(V.jup, k) }; };
// the body (1 kg, spring 1 N/m) joined to N small oscillators, Newton's law only, as in sim/energy.py: places every 0.1 s
const BA = {}; export const bath = N => BA[N] || (BA[N] = (() => { const ga = .1, W = Array.from({ length: N }, (_, i) => (i + .5) * 3 / N), m = W.map(o => 2 * ga / PI * (3 / N) / (o * o)), k = m.map((v, i) => v * W[i] ** 2), y = new Float64Array(N).fill(1), u = new Float64Array(N), X = [], Y = [], h = .02; let x = 1, v = 0; const acc = () => { let f = -x; for (let i = 0; i < N; i++) f += k[i] * (y[i] - x); return f; }; for (let n = 0; n <= 4000; n++) { if (n % 5 === 0) { X.push(x); Y.push(Float32Array.from(y)); } v += h / 2 * acc(); for (let i = 0; i < N; i++) { u[i] -= h / 2 * W[i] ** 2 * (y[i] - x); y[i] += h * u[i]; } x += h * v; v += h / 2 * acc(); for (let i = 0; i < N; i++) u[i] -= h / 2 * W[i] ** 2 * (y[i] - x); } return { X, Y }; })());
