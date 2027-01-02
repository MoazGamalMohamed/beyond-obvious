// kit.js: Lecture 6 of analytical mechanics (symmetry and conservation, Noether's theorem). Colours with a fixed meaning, the logic chain, numbers of the simulations
import * as B from 'board'; import { setChain } from 'kit'; import SIM from 'sim';
import { K, M, A, put, line, arrow, dot, ring, arc, poly, alpha, lerp, cl, ss, io, lin, at, TAU, PI, rrect, group, num, rgba } from 'board';
export * from 'kit'; export { plotBox, sg } from 'plots'; export { debt, TM, ball, shade } from 'parts'; export const F = SIM.noether;
export { tip, pivot, over, cap, veil, bl, BLO, BLC, sheetLedger } from '../../M03/scenes/kit.js';
setChain([A`الإحداثيّ الغائب`, A`التناظر`, A`المبرهنة`, A`نجرّبها`, A`الأرض والقمر`]);        // the five steps; page(n) lights the step we are on
// ---------- colours: coordinates green, momentum cyan, the shift K pink, what stays the same yellow, T orange, U purple, force red ----------
export const C1 = K.g, CP = K.c, CK = '#ff9fc6', CO = K.y, CT = K.o, CU = K.p, CF = K.r, P1C = '#ffa23d', P2C = '#3fa9d8';
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), EN = { al: 'r', c: K.c };
export const f1 = (id, n, d = .6) => ss(0, d, B.T - (n === 'e' ? at(id, 'e') : n === 0 ? at(id) : w(id, n)));
export const ar = (p, d, l, o) => arrow(p[0], p[1], p[0] + d[0] * l, p[1] + d[1] * l, { w: 11, h: 34, ...o });
export const spring = (a, b, n, amp, c = '#b9c6cd', wd = 7) => { const d = [b[0] - a[0], b[1] - a[1]], l = Math.hypot(...d) || 1, e = [d[0] / l, d[1] / l]; line(Array.from({ length: n * 8 + 1 }, (_, i) => { const s = i / (n * 8), z = amp * Math.sin(TAU * n * s); return [a[0] + d[0] * s - e[1] * z, a[1] + d[1] * s + e[0] * z]; }), { c, w: wd }); };
export const pick = (L, k) => { k = cl(k, 0, L.length - 1.001); const i = Math.floor(k), f = k - i, a = L[i], b = L[i + 1]; return Array.isArray(a) ? a.map((v, j) => lerp(v, b[j], f)) : lerp(a, b, f); };
// the pucks of the simulation at time s (s): x1, x2, p1, p2, sum, energy
export const puck = s => { const P = F.pucks, k = s / .04; return [pick(P.x1, k), pick(P.x2, k), pick(P.p1, k), pick(P.p2, k), pick(P.p, k), pick(P.E, k)]; };
// the planet: place at time s of the simulation (one turn needs about 8.4)
export const planet = s => { const P = F.planet, k = (s / .025) % P.x.length; return [pick(P.x, k), pick(P.y, k), pick(P.vx, k), pick(P.vy, k)]; };
export const sunny = (x, y, r = 46) => { const g = B.g, q = g.createRadialGradient(x, y, 4, x, y, r * 2.1); q.addColorStop(0, '#fff6d0'); q.addColorStop(.42, '#ffcf4a'); q.addColorStop(.5, 'rgba(255,190,60,.35)'); q.addColorStop(1, 'rgba(255,190,60,0)'); g.fillStyle = q; g.beginPath(); g.arc(x, y, r * 2.1, 0, TAU); g.fill(); };
export const earthF = (x, y, r, a) => { dot(x, y, r, '#2375a3'); const g = B.g; g.save(); g.beginPath(); g.arc(x, y, r, 0, TAU); g.clip(); g.translate(x, y); g.rotate(-a); g.fillStyle = '#6f9a5c'; for (const [u, v, p, q, t] of [[.45, .2, .42, .24, .5], [-.35, .42, .3, .2, -.6], [-.42, -.3, .36, .26, .3], [.3, -.5, .24, .18, 1]]) { g.beginPath(); g.ellipse(u * r, v * r, p * r, q * r, t, 0, TAU); g.fill(); } g.restore(); ring(x, y, r, { c: '#bfe3f4', w: Math.max(3, r * .04) }); };
