// kit.js: problem session 3. The row of atoms, the cat that bends its back, the paper cone that is cut and laid flat, and the small pictures of the seven problems
import * as B from 'board'; import { K, M, A, put, line, dot, ring, arc, arrow, num, rrect, lin, cl, ss, lerp, alpha, group, poly, TAU, PI } from 'board'; import { use, INK } from 'session'; import { view, cloth3, paint, curve3, ball3, arrow3 } from 'space'; import { ball, shade, blend } from 'parts';
export * from 'kit'; export * from 'plots'; export * from 'space'; export * from 'session'; export { ball, shade, blend } from 'parts';
export { valleys, vy, caes, copper, push, cloud, spring } from '../../L05/scenes/kit.js'; export { bloch } from '../../L04/scenes/kit.js';
export const TC = K.g, AC = K.c, EC = K.o, FC = K.p;                                                // colours: hopping t, step angle ka, energy, force
export const FR = '#f2b066', BK = '#9fb6c6';                                                        // the front and the back half of the cat
// a row of atoms joined by bridges; o.c(i) colour of the atom i, o.odd = the different atom
export const rowOf = (x0, d, n, y, r, o = {}) => { for (let i = 0; i + 1 < n; i++) line([[x0 + i * d + r, y], [x0 + (i + 1) * d - r, y]], { c: o.t || TC, w: o.w ?? 10, a: o.ta ?? .9 }); for (let i = 0; i < n; i++) { const odd = i === o.odd; ball(x0 + i * d, y - (odd ? o.up ?? 0 : 0), r * (odd ? 1.12 : 1), odd ? '#ffd2c8' : '#dcecf2', odd ? '#c0392b' : '#5d7f92'); } };
// ---- 3 x 3 matrices ----
const rx = f => { const c = Math.cos(f), s = Math.sin(f); return [[1, 0, 0], [0, c, -s], [0, s, c]]; }, rz = f => { const c = Math.cos(f), s = Math.sin(f); return [[c, -s, 0], [s, c, 0], [0, 0, 1]]; };
const mm = (P, Q) => P.map(r => [0, 1, 2].map(j => r[0] * Q[0][j] + r[1] * Q[1][j] + r[2] * Q[2][j])), mv = (R, v) => R.map(r => r[0] * v[0] + r[1] * v[1] + r[2] * v[2]);
// turn of the frame of the bend for a round of the bend by ch (angular momentum zero): kap = ratio of the two moments of inertia of a half
export const frame = (beta, kap) => Math.cos(beta) / (Math.cos(beta) ** 2 + kap * Math.sin(beta) ** 2);
// the cat of two halves with a bend (towards the belly at ch = 0): beta = tilt of each half, ch = how far the bend went round the body, f0 = where the belly stands at the beginning (0 = down)
export function bentCat(V, beta, ch, o = {}) {
  const Phi = ch * (o.fr ?? frame(o.beta0 ?? beta, o.kap ?? 1.5)), F = rx(Phi + (o.f0 ?? 0) - PI / 2), L = [], c1 = o.front || FR, c2 = o.back || BK, LINE = '#1b130c', g = B.g, s = V.s;
  const Ms = [1, -1].map(k => mm(mm(F, rz(k * beta)), rx(-ch + PI / 2))), P = (k, v) => mv(Ms[k > 0 ? 0 : 1], v), rad = u => (.33 + .07 * Math.sin(PI * u)) * Math.sqrt(Math.max(0, 1 - Math.max(0, (u - .72) / .28) ** 2));
  const stroke = (Q, w, c) => { g.save(); g.lineCap = g.lineJoin = 'round'; g.strokeStyle = c; g.lineWidth = w; g.beginPath(); Q.forEach((q, i) => i ? g.lineTo(q[0], q[1]) : g.moveTo(q[0], q[1])); g.stroke(); g.restore(); };
  for (const k of [1, -1]) { const c = k > 0 ? c1 : c2, mid = V.p(P(k, [k * .62, 0, 0]));
    L.push([mid[2], () => cloth3(V, (u, v) => P(k, [k * 1.22 * u, rad(u) * Math.sin(TAU * v), -rad(u) * Math.cos(TAU * v)]), 14, 22, (u, v) => { const b = Math.min(v, 1 - v); return b < .11 ? '#fbf6ea' : Math.abs(v - .5) < .27 && Math.floor(u * 7) % 2 ? shade(c, .62) : c; }, { amb: .25 })]);
    for (const sd of [-1, 1]) { const h = P(k, [k * .82, sd * .18, -.24]), kn = P(k, [k * .90, sd * .22, -.60]), ft = P(k, [k * (k > 0 ? 1.02 : .92), sd * .20, -.95]), Q = [h, kn, ft].map(V.p); L.push([(Q[0][2] + Q[2][2]) / 2, () => { const dk = Q[2][2] < mid[2] ? .74 : 1; stroke(Q, .235 * s, LINE); stroke(Q, .19 * s, shade(c, dk)); dot(Q[2][0], Q[2][1], .135 * s, LINE); dot(Q[2][0], Q[2][1], .112 * s, shade('#fbf6ea', dk)); }]); } }
  { const Q = Array.from({ length: 12 }, (_, i) => { const u = i / 11; return V.p(P(-1, [-1.15 - .55 * Math.sin(u * 1.3), 0, .08 + .75 * u * u])); }); L.push([Q[6][2], () => { stroke(Q, .17 * s, LINE); stroke(Q, .13 * s, c2); }]); }
  { const H = [1.42, 0, .16], R = .34, h = V.p(P(1, H)); L.push([h[2] + .05, () => {                                                        // head
    const ear = sd => { const q = [[1.36, sd * .10, .44], [1.36, sd * .33, .30], [1.34, sd * .30, .66]].map(v => V.p(P(1, v))); poly(q, LINE); const m = [0, 1].map(i => (q[0][i] + q[1][i] + q[2][i]) / 3); poly(q.map(z => [m[0] + (z[0] - m[0]) * .72, m[1] + (z[1] - m[1]) * .72]), c1); }; const sn = V.d(P(1, [0, 1, 0]))[2], up = V.d(P(1, [0, 0, 1]))[2]; if (up < 0) { ear(1); ear(-1); } else ear(sn > 0 ? -1 : 1);
    dot(h[0], h[1], (R + .025) * s, LINE); ball(h[0], h[1], R * s, blend(c1, '#ffffff', .5), shade(c1, .78));
    const see = v => V.d(P(1, v))[2]; const mz = V.p(P(1, [1.68, 0, .06])); if (see([1, 0, -.3]) > -.25) { dot(mz[0], mz[1], .15 * s, '#fbf6ea'); const n = V.p(P(1, [1.80, 0, .10])); dot(n[0], n[1], .045 * s, '#d0606c'); }
    for (const sd of [-1, 1]) { const d = [.80, sd * .42, .32], l = Math.hypot(...d); if (see(d) < .05) continue; const e = V.p(P(1, H.map((v, i) => v + d[i] / l * R * .96))); dot(e[0], e[1], .085 * s, LINE); dot(e[0], e[1], .070 * s, '#dff3c8'); dot(e[0], e[1], .038 * s, '#10181c'); }
    if (up >= 0) ear(sn > 0 ? 1 : -1); }]); }
  L.sort((a, b) => a[0] - b[0]).forEach(p => p[1]());
}
// where the belly points, seen from the front: angle after the round (for the dial)
export const turned = (beta, kap, ch) => ch * (frame(beta, kap) - 1);
// ---- the paper cone that touches the ball at the latitude lam; u = 0 cone on the ball, 1 = flat sheet. s = distance from the tip, psi = angle on the flat sheet
export const cone = lam => { const S = Math.sin(lam), tip = 1 / S, Psi = TAU * S, R = 1 / Math.tan(lam); return { S, R, Psi, tip, at: (s, psi, u = 0) => { const al = lerp(Math.asin(S), PI / 2, u), az = psi / Math.sin(al), z0 = lerp(tip, 0, u); return [s * Math.sin(al) * Math.cos(az), s * Math.sin(al) * Math.sin(az), z0 - s * Math.cos(al)]; } }; };
const W = (f, a, b, n) => Array.from({ length: n + 1 }, (_, i) => f(lerp(a, b, i / n)));
use({
  titles: [A`جلسة المسائل الثالثة`, A`كتلة من القفز`, A`ذرّة مختلفة`, A`ميزان من ذرّات`, A`طريق آخر`, A`القطّة تثني ظهرها`, A`فوكو بالورق والمقصّ`, A`الطور بلا تقريب`, A`ثلاث عادات`],
  icons: [
    () => { for (let i = -2; i <= 2; i++) for (let j = -1; j <= 1; j++) { const x = i * 58, y = j * 58; if (i < 2) line([[x, y], [x + 58, y]], { c: '#1d6b45', w: 7 }); if (j < 1) line([[x, y], [x, y + 58]], { c: '#1d6b45', w: 7 }); } for (let i = -2; i <= 2; i++) for (let j = -1; j <= 1; j++) dot(i * 58, j * 58, 15, '#5d7f92'); dot(0, -20, 15, '#c0392b'); },
    () => { line([[-150, 30], [150, 30]], { c: '#1d6b45', w: 7 }); for (let i = -2; i <= 2; i++) dot(i * 66, 30, i ? 20 : 27, i ? '#5d7f92' : '#c0392b'); line(W(x => [x, -48 - 24 * Math.sin(x / 9)], -150, -40, 40), { c: '#1f7fa3', w: 7 }); arrow(-34, -48, 26, -48, { c: '#1f7fa3', w: 7, h: 24 }); line(W(x => [x, -48 - 11 * Math.sin(x / 9)], 40, 150, 40), { c: '#1f7fa3', w: 7 }); },
    () => { line(W(y => [-46 + 34 * Math.cos(y / 28 * TAU / 1.6), y], -96, 96, 80), { c: '#1f7fa3', w: 8 }); for (let i = -2; i <= 2; i++) dot(-80, i * 44.8, 14, '#c0392b'); arrow(70, -70, 70, 80, { c: '#7b4bc0', w: 13, h: 40 }); },
    () => { dot(-110, 40, 24, '#1f7fa3'); dot(110, 40, 24, '#1f7fa3'); line([[-86, 40], [86, 40]], { c: '#c0392b', w: 7, dash: [16, 12] }); arc(0, 40, 110, 0, PI, { c: '#1d6b45', w: 11 }); for (const s of [-1, 1]) line([[-22 * s, 18], [22 * s, 62]], { c: '#c0392b', w: 10 }); },
    () => bentCat(view(0, 8, 62, -.35, .2), .28, 0, { f0: 0 }),
    () => { const r = 104, a0 = -.62; poly([[0, 0], ...W(a => [r * Math.cos(a), -20 + r * Math.sin(a)], a0, a0 + TAU * .75, 50)].map((p, i) => i ? p : [0, -20]), '#ffffff'); line([[0, -20], ...W(a => [r * Math.cos(a), -20 + r * Math.sin(a)], a0, a0 + TAU * .75, 50), [0, -20]], { c: INK, w: 6 }); for (let i = 0; i < 4; i++) { const a = a0 + .5 + i * 1.25; arrow(66 * Math.cos(a) - 24, -20 + 66 * Math.sin(a), 66 * Math.cos(a) + 24, -20 + 66 * Math.sin(a), { c: '#c0392b', w: 7, h: 20 }); } },
    () => { const g = B.g; g.save(); g.translate(0, -58); g.scale(1, .3); ring(0, 0, 88, { c: '#b07a10', w: 11 }); g.restore(); line([[-88, -54], [0, 86], [88, -54]], { c: '#8a979c', w: 5 }); arrow(0, 86, 70, -36, { c: '#c4470f', w: 13, h: 38 }); }],
});
export const KETS = [M`|{\uparrow}\rangle`, M`|{\downarrow}\rangle`];                                    // the two names that the Bloch ball of Lecture 4 writes at its poles
