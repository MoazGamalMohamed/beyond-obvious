// kit.js: problem session 4. The closed ball of pentagons and hexagons, the ant on its globe, the momentum page with the curvature, the row of two kinds of atoms, and the small pictures of the seven problems
import * as B from 'board'; import { K, M, A, put, line, dot, ring, arc, arrow, num, rrect, lin, cl, ss, lerp, alpha, group, poly, TAU, PI } from 'board'; import { use, INK } from 'session'; import { view, sph, cloth3, curve3, ball3, arrow3 } from 'space'; import { ball, shade, blend } from 'parts'; import { atom, bridge, IN, OUT } from 'chain';
import { solid3, curv } from '../../L07/scenes/kit.js';
export * from 'kit'; export * from 'plots'; export * from 'space'; export * from 'session'; export { ball, shade, blend } from 'parts'; export { atom, bridge, IN, OUT } from 'chain'; export { solid3, football, FOOT, curv, pageK } from '../../L07/scenes/kit.js';
export const FC = K.g, C5 = '#2b3338', C6 = '#e9ecec', C7 = '#c0392b';                               // colours: curvature; faces with five, six and seven edges
const W = (f, a, b, n) => Array.from({ length: n + 1 }, (_, i) => f(lerp(a, b, i / n)));
// a small ant at x, y that looks to the angle f (picture angle), s = scale
export const ant = (x, y, s, f = 0, walk = 0) => { const g = B.g; g.save(); g.translate(x, y); g.rotate(f); g.scale(s, s); for (const k of [-1, 0, 1]) for (const sd of [-1, 1]) { const w = 5 * Math.sin(walk * 14 + k * 2 + (sd > 0 ? PI : 0)); line([[k * 7, 0], [k * 11 + w * .5, sd * 13], [k * 15 + w, sd * 24]], { c: '#1c1210', w: 3.4 }); } for (const sd of [-1, 1]) line([[28, sd * 4], [38, sd * 9], [46, sd * 7]], { c: '#1c1210', w: 2.8 }); for (const [a, b, c] of [[-20, 15, 11], [1, 9, 7], [20, 10, 9]]) { g.fillStyle = '#1c1210'; g.beginPath(); g.ellipse(a, 0, b + 2.5, c + 2.5, 0, 0, TAU); g.fill(); g.fillStyle = '#a4432a'; g.beginPath(); g.ellipse(a, 0, b, c, 0, 0, TAU); g.fill(); } for (const sd of [-1, 1]) dot(25, sd * 5, 2.6, '#fff'); g.restore(); };
// the momentum page as a map of the curvature, n x n squares, x to the right, y up; the page from -pi to pi
export const curvMap = (X, Y, s, del, o = {}) => { const n = 36, h = s / n, m = o.max ?? 1; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const v = -curv((i + .5) / n * TAU - PI, (j + .5) / n * TAU - PI, 2 * del) / m; rrect(X - s / 2 + i * h, Y + s / 2 - (j + 1) * h, h + .7, h + .7, 0, v >= 0 ? blend('#12303d', '#3fe08a', Math.min(1, v) ** .7) : blend('#12303d', '#ff6b6b', Math.min(1, -v) ** .7)); } rrect(X - s / 2, Y - s / 2, s, s, 0, null, { s: K.s, w: 5 }); };
// a row of first (white) and second (rose) atoms; t = strengths of the bridges between neighbours (inner, outer, ...), returns the places
export const row2 = (x0, d, n, y, r, t, o = {}) => { const X = Array.from({ length: n }, (_, i) => x0 + i * d); for (let i = 0; i + 1 < n; i++) bridge(X[i], y, X[i + 1], y, t(i), i % 2 ? OUT : IN, { w: o.w ?? 46, a: o.ta }); X.forEach((x, i) => atom(x, y, r, i % 2)); return X; };
// bars of the chance on each atom
export const bars = (X, y, P, h, w, c = K.y) => X.forEach((x, i) => { if (P[i] * h > 2) rrect(x - w / 2, y - P[i] * h, w, P[i] * h, 5, c); });
use({
  titles: [A`جلسة المسائل الرابعة`, A`كم مخمّسًا في الكرة؟`, A`نملة تقيس الانحناء`, A`إزاحة إلى الجانب`, A`سقف الفجوة`, A`ذرّة زائدة`, A`جسر ثالث`, A`طور يتغيّر`, A`ثلاث عادات`],
  icons: [
    () => { const V = view(0, 0, 100, .3, .3); solid3(V, ICON, i => ICON.F[i].length === 5 ? C5 : C6, { edge: '#0c1216', ew: 4, soft: 1 }); },
    () => { dot(0, 0, 98, '#6fb4c9'); { const g = B.g; g.save(); g.translate(0, -44); g.scale(1, .32); ring(0, 0, 82, { c: '#c4470f', w: 10 }); g.restore(); } ant(10, -76, 1.25, -.1); },
    () => { arrow(-110, 50, 110, 50, { c: '#1d6b45', w: 13, h: 38 }); arrow(-20, 50, -20, -92, { c: '#c4470f', w: 13, h: 38 }); dot(-20, 50, 24, '#d9a01e'); },
    () => { rrect(-130, 40, 260, 42, 4, '#1f7fa3'); rrect(-130, -44, 260, 34, 4, '#8fb9c9'); line([[-150, -84], [150, -84]], { c: '#c0392b', w: 10 }); arrow(0, 34, 0, -4, { c: INK, w: 7, h: 20 }); },
    () => { const X = [0, 1, 2, 3, 4].map(i => -136 + 68 * i); for (let i = 0; i < 4; i++) line([[X[i], 20], [X[i + 1], 20]], { c: i % 2 ? '#7b4bc0' : '#1d8a68', w: i % 2 ? 15 : 7 }); X.forEach((x, i) => { dot(x, 20, 24, INK); dot(x, 20, 19, i % 2 ? '#e77fae' : '#ffffff'); }); arc(136, 20, 44, 0, TAU, { c: '#c0392b', w: 7 }); },
    () => { const X = [-138, -70, 0, 68, 138]; X.forEach((x, i) => { if (i < 4) line([[x, 50], [X[i + 1], 50]], { c: i % 2 ? '#7b4bc0' : '#1d8a68', w: 11 }); }); line(W(u => [lerp(-70, 138, u) , 50 - 120 * Math.sin(PI * u)], 0, 1, 30), { c: '#b07a10', w: 12 }); X.forEach((x, i) => { dot(x, 50, 24, INK); dot(x, 50, 19, i % 2 ? '#e77fae' : '#ffffff'); }); },
    () => { arc(0, 0, 90, 0, TAU * .86, { c: '#7b4bc0', w: 13 }); arrow(90 * Math.cos(TAU * .84), 90 * Math.sin(TAU * .84), 90 * Math.cos(TAU * .93), 90 * Math.sin(TAU * .93), { c: '#7b4bc0', w: 13, h: 40 }); for (const s of [-1, 1]) line([[-20 * s, -20], [20 * s, 20]], { c: '#c0392b', w: 11 }); }],
});
import { FOOT as ICON } from '../../L07/scenes/kit.js';
export const KETS = [M`|{\uparrow}\rangle`, M`|{\downarrow}\rangle`];
