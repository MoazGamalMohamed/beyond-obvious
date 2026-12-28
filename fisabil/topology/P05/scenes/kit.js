// kit.js: problem session 5. A row of two kinds of atoms with its state at the end, a border between two orders, the vector d, the diagram with the closing point, a wave over atoms, and the small pictures of the seven problems
import * as B from 'board'; import { K, M, A, put, line, dot, ring, arc, arrow, num, rrect, lin, cl, ss, lerp, alpha, group, poly, TAU, PI } from 'board'; import { use, INK } from 'session'; import { atom, bridge, glow, spring, IN, OUT } from 'chain';
export * from 'kit'; export * from 'plots'; export * from 'session'; export { ball, shade, blend } from 'parts'; export { atom, bridge, glow, spring, IN, OUT } from 'chain';
export const AC = K.w, BC = '#ff9fc6', C3 = K.o, DC = K.o, QC = K.y;                                  // colours: first atoms, second atoms, third bridge, vector d, charge
// a row of first (white) and second (rose) atoms; t = strengths of the bridges between neighbours (inner, outer, ...); returns the places
export const row2 = (x0, d, n, y, r, t, o = {}) => { const X = Array.from({ length: n }, (_, i) => x0 + i * d); for (let i = 0; i + 1 < n; i++) { const s = t(i); if (s > .03) bridge(X[i], y, X[i + 1], y, s, i % 2 ? OUT : IN, { w: o.w ?? 46, a: o.ta }); } X.forEach((x, i) => atom(x, y, r, i % 2)); return X; };
// frames of the cells: two atoms each
export const cellsOf = (X, y, h, o = {}) => { const d = X[1] - X[0]; for (let j = 0; 2 * j + 1 < X.length; j++) rrect(X[2 * j] - d * .43, y - h / 2, d * 1.86, h, 20, null, { s: o.c || K.d, w: 5 }); };
// bars of the probability on each place, upward from y
export const bars = (X, y, P, h, w, c = K.y) => X.forEach((x, i) => { if (P[i] * h > 2) rrect(x - w / 2, y - P[i] * h, w, P[i] * h, 5, c); });
// the diagram: t1 - t2 to the right, m upward, the closing point in the middle; S = pixels for the unit
export const plane = (X, Y, S, o = {}) => { const L = o.L ?? 1.35, U = o.U ?? 1.2; arrow(X - L * S, Y, X + L * S, Y, { c: K.s, w: 6, h: 26 }); arrow(X, Y + U * S, X, Y - U * S, { c: K.s, w: 6, h: 26 }); if (!o.bare) { put(M`t_1-t_2`, X + L * S + 14, Y + 18, 60); put(M`\Or{m}`, X + 30, Y - U * S + 40, 84); } for (const s of [-1, 1]) line([[X - 21 * s, Y - 21], [X + 21 * s, Y + 21]], { c: K.r, w: 11 }); };
// a closed way f(s), s from 0 to 1, drawn to the part p, with a head at the end
export const way = (X, Y, S, f, p, c, o = {}) => { const P = u => { const [a, b] = f(u); return [X + S * a, Y - S * b]; }; line(Array.from({ length: 161 }, (_, i) => P(i / 160)), { c, w: 4, a: .45 }); if (p > 0) { line(Array.from({ length: 121 }, (_, i) => P(p * i / 120)), { c, w: o.w ?? 11 }); const e = P(p); dot(e[0], e[1], o.r ?? 19, K.y); } };
// wave of the potential over atoms: height of the wave of length L (in atoms) moved by v (in atoms)
export const pot = (x, L, v) => -Math.cos(TAU * (x - v) / L);
use({
  titles: [A`جلسة المسائل الخامسة`, A`إلى أين تمتدّ؟`, A`من طرف إلى طرف`, A`حالتان عند طرف`, A`شحنة ثلث`, A`أيّ الطرق يضخّ؟`, A`إلى اليسار`, A`نصف دورة`, A`ثلاث عادات`],
  icons: [
    () => { const X = [0, 1, 2, 3, 4].map(i => -136 + 68 * i); [112, 0, 42, 0, 14].forEach((h, i) => { if (h) rrect(X[i] - 17, 30 - h, 34, h, 4, '#d9a01e'); }); for (let i = 0; i < 4; i++) line([[X[i], 62], [X[i + 1], 62]], { c: i % 2 ? '#7b4bc0' : '#1d8a68', w: i % 2 ? 15 : 6 }); X.forEach((x, i) => { dot(x, 62, 24, INK); dot(x, 62, 19, i % 2 ? '#e77fae' : '#ffffff'); }); },
    () => { for (const s of [-1, 1]) { line([[s * 95, -100], [s * 95, 60]], { c: '#8a6a4c', w: 8 }); } spring(-95, 0, 95, 0, { c: '#1f7fa3', w: 7, h: 15 }); dot(-95, 62, 32, '#c4470f'); dot(95, 62, 32, '#c4470f'); line([[-140, -100], [140, -100]], { c: INK, w: 12 }); },
    () => { const X = [-138, -70, 0, 68, 138]; X.forEach((x, i) => { if (i < 4 && i % 2 === 0) line([[x, 50], [X[i + 1], 50]], { c: '#1d8a68', w: 11 }); }); line(Array.from({ length: 31 }, (_, i) => { const u = i / 30; return [lerp(-70, 138, u), 50 - 125 * Math.sin(PI * u)]; }), { c: '#c4470f', w: 12 }); X.forEach((x, i) => { dot(x, 50, 24, INK); dot(x, 50, 19, i % 2 ? '#e77fae' : '#ffffff'); }); },
    () => { dot(0, -6, 92, '#d9a01e'); const g = B.g; g.fillStyle = '#efe5c8'; g.beginPath(); g.moveTo(0, -6); g.arc(0, -6, 96, -PI / 2 + TAU / 3, 1.5 * PI); g.closePath(); g.fill(); arc(0, -6, 92, 0, TAU, { c: INK, w: 7 }); },
    () => { ring(-62, 0, 62, { c: '#1f7fa3', w: 12 }); ring(62, 0, 62, { c: '#1f7fa3', w: 12 }); for (const s of [-1, 1]) line([[62 - 20 * s, -20], [62 + 20 * s, 20]], { c: '#c0392b', w: 11 }); },
    () => { line(Array.from({ length: 61 }, (_, i) => [-150 + i * 5, -30 + 34 * Math.sin(i * .42)]), { c: '#1d8a68', w: 11 }); arrow(-60, -92, 60, -92, { c: '#1d8a68', w: 11, h: 32 }); dot(60, 66, 26, '#d9a01e'); arrow(20, 66, -90, 66, { c: '#c4470f', w: 12, h: 36 }); },
    () => { arc(0, 28, 96, 0, PI, { c: '#7b4bc0', w: 14 }); arrow(-95, 12, -95, 52, { c: '#7b4bc0', w: 14, h: 42 }); dot(96, 28, 15, '#7b4bc0'); for (const s of [-1, 1]) line([[-19 * s, 9], [19 * s, 47]], { c: '#c0392b', w: 11 }); }],
});
