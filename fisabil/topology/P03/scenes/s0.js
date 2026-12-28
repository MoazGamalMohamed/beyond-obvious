// s0.js: lines 001-005, the seven problems, the four steps of the method, rows and loops, how a pause is used
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, alpha, TAU, PI, rrect, num } from 'board';
import { pg, opening, steps, pausePage, wr, pop, fade, view, valleys, vy, caes, bentCat, frame, bloch, sph, linT, w, FR, KETS } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين الخامسة والسادسة، سطرًا سطرًا`, '001', 'w7');
const way = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
// ---- 003: a row that repeats, and two insulators ----
const rows = () => {
  const t = B.T; pg(4, 0, A`نريد: ما يجمع المسائل الأربع الأولى`); const a = 200, x0 = 200, y = 430; alpha(fade('003', 'w4'), () => { valleys(110, 1810, x0, y, -56, a, { w: 7 }); const u = (t * .55) % 7, i = Math.floor(u), f = io(cl((u - i) * 1.7)), X = x0 + (i + f) * a + 100 - 100; caes(X, vy(X, x0, y, -56, a) - 34, 34, { look: [.6, .1] }); }); wr(A`إلكترون أو ذرّة في صفّ يتكرّر`, 1850, 620, 88, '003', 'w4', { c: K.c });
  for (const [k, c] of [[0, 'w10'], [1, 'w10']]) { const p = pop('003', c, .5), X = k ? 330 : 860; if (p > 0) { rrect(X - 190 * p, 740, 380 * p, 190 * p, 22, k ? '#5b3b78' : '#1f5668', { s: k ? K.p : K.c, w: 6 }); if (on('003', 'w13')) num(1, X, 885, 140, { al: 'c', c: K.y, p: q('003', 'w13', .3) }); } } if (on('003', 'w13')) line([[525, 835], [665, 835]], { c: K.y, w: 9, p: q('003', 'w13', .5) }); wr(A`عازلان`, 1850, 800, 100, '003', 'w10'); wr(A`والعدد واحد`, 1850, 940, 100, '003', 'w13', { c: K.y });
};
// ---- 004: three loops that leave something behind ----
const loops = () => {
  const t = B.T; pg(4, 0, A`نريد: أثر الحلقة بعد أن تُغلق`); const s = t - at('004', 'w4'); 
  { const p = fade('004', 'w8'); alpha(p, () => { const u = io(cl(((s * .3) % 1.35) * 1.05)), ch = TAU * u, b = .87 * ss(0, .12, u) * (1 - ss(.88, 1, u)); bentCat(view(1500, 560, 128, -.42, .2), b, ch, { f0: PI, beta0: .87, fr: .5 }); put(A`قطّة`, 1500, 900, 100, { al: 'c', c: FR }); }); }
  { const p = fade('004', 'w11'), a = -(t * .35) % TAU, X = 930, Y = 560; alpha(p, () => { ring(X, Y, 180, { c: K.d, w: 7 }); arc(X, Y, 100, -PI / 2, -PI / 2 + a, { c: K.y, w: 13, a: .7 }); line([[X - 165 * Math.cos(a - PI / 2), Y - 165 * Math.sin(a - PI / 2)], [X + 165 * Math.cos(a - PI / 2), Y + 165 * Math.sin(a - PI / 2)]], { c: K.d, w: 5 }); const z = 165 * Math.sin(t * 4); dot(X + z * Math.cos(a - PI / 2), Y + z * Math.sin(a - PI / 2), 30, K.o, { glow: 1.2 }); put(A`بندول`, X, 900, 100, { al: 'c', c: K.y }); }); }
  { const p = fade('004', 'w13'), th = .85, f = t * 1.1, P = Array.from({ length: 70 }, (_, i) => sph(th, i / 69 * Math.min(TAU, Math.max(0, f)))); alpha(p, () => { bloch(view(400, 560, 190, .3, .35), { m: sph(th, f), path: P, poles: 0 }); put(A`حالة كمّيّة`, 400, 900, 100, { al: 'c', c: K.c }); }); }
  wr(A`الحلقة أُغلقت، وبقي أثر`, 960, 285, 100, '004', 'w4', { al: 'c' });
};
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: way }, { n: 'rows', from: '003', f: rows }, { n: 'loops', from: '004', f: loops }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w6']) }];
