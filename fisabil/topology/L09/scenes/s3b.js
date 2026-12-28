// s3b.js: lines 310-317: a ring knows what the scissors will show, a sharp cut, bridges that go back, 244 chains, a question
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip, wd, rng } from 'board';
import { paid, page, wr, pop, fade, term, tick, cross, hang, atom, bridge, street, wall, roof, clock, peg, rope, goat, plotBox, card, electron, glow, debt, TM, IN, OUT, HC, AA, BB, WOOD, RS, gapBox, handOf, mute, bars, scissors, linT, w, seq, src } from './kit.js'; import { G3, T3 } from './s3.js';
const X5 = (x0, a) => j => [x0 + (j + .28) * a, x0 + (j + .72) * a];
const bow = (x0, x1, y, h, c, p = 1, W = 12) => line(Array.from({ length: 41 }, (_, i) => { const u = i / 40; return [lerp(x0, x1, u), y - h * 4 * u * (1 - u)]; }), { c, w: W, p });
// a closed chain of n houses, centre X, Y, radius R; o = opening angle at the top
const loop = (X, Y, R, n, o, r) => { const m = 2 * n, f = i => PI / 2 + o + (TAU - 2 * o) * (i + .5) / m, P = Array.from({ length: m }, (_, i) => [X + R * Math.cos(f(i)), Y - R * Math.sin(f(i))]); for (let i = 0; i < m; i++) { if (i === m - 1 && o > .12) continue; const a = P[i], b = P[(i + 1) % m]; bridge(...a, ...b, i % 2 ? 1 : .42, i % 2 ? OUT : IN, { w: r * 1.2, a: i === m - 1 ? 1 - o / .12 : 1 }); } P.forEach((p, i) => atom(...p, r, i % 2)); return P; };
// ---- 310: a ring has no end ----
const ringP = () => {
  page(2, G3); const t = B.T, u = linT(w('310', 14), w('310', 18) + .2), X = 560, Y = 640, o = .55 * io(cl(u * 2 - 1)), P = loop(X, Y, 270, 9, o, 32); if (u > 0 && u < .75) scissors(X, Y - 300 + 110 * cl(u * 2.4), .8, 1 - .8 * cl(u * 2.4), PI); num('1', X, Y + 70, 220, { al: 'c', c: K.y, a: q('310', 'w4', .5) }); const k = q('310', 'w15', .6) * cl(u * 3 - 2); if (o > .3) for (const i of [0, 17]) { glow(...P[i], 90, 90, .85 * k, '255,120,100'); ring(...P[i], 50 + 3 * Math.sin(t * 5), { c: RS, w: 8, p: k }); }
  wr(A`حسبناه على حلقة`, 1850, 440, 108, '310', 'w3', { c: K.y }); wr(A`لا طرف لها`, 1850, 590, 100, '310', 'w7', {}); wr(A`ويخبرنا بما سيظهر!`, 1850, 850, 108, '310', 'w13', { c: RS });
};
// ---- 311: the sharp boundary: a debt of the first lecture ----
const sharp = () => {
  page(2, G3); const t = B.T, a = 330, x0 = 650, y = 780, n = 4, X = X5(x0, a); street(x0, a, n, y, { s1: .42, s2: 1, r: 38, w: 50, up: 90, dn: 96, rh: 88 }); glow(X(0)[0], y, 120, 140, .8, '255,120,100'); line([[x0 - 22, 480], [x0 - 22, 930]], { c: RS, w: 8, dash: [22, 16], p: q('311', 'w5', .6) }); put(A`فراغ`, 330, 810, 120, { al: 'c', c: K.s, p: q('311', 'w7', .5) }); put(A`بيت`, X(0)[0] + 72, 1000, 92, { al: 'c', p: q('311', 'w5', .4) });
  wr(A`القطع حادّ، بلا تدرّج`, 1850, 350, 104, '311', 'w1', {}); const d = fade('311', 'w12', .5); if (d > 0) { debt(480, 330, d, A`الحدّ الحادّ: المحاضرة الأولى`, 46); paid(480, 480, pop('311', 'w18', .5)); }
};
// ---- 312: bridges that go back ----
const backP = () => {
  page(2, G3); const a = 400, x0 = 130, y = 640, n = 4, X = X5(x0, a), p = q('312', 'w4', 1.2); street(x0, a, n, y, { s1: .45, s2: .95, r: 40, w: 52, up: 94, dn: 100, roofs: 0 }); for (let j = 1; j < n; j++) bow(X(j)[1], X(j - 1)[0], y + 40, -170, K.o, cl(p * 1.6 - j * .2)); const c = q('312', 'w11', .6); if (c > 0) { ring(X(0)[1], y, 62, { c: K.o, w: 8, p: c }); bow(X(0)[1], X(0)[1] - 330, y + 40, -170, K.o, c * .62); cross(X(0)[1] - 215, y + 172, 60, cl(c * 2 - 1)); }
  wr(A`جسور إلى الخلف`, 1850, 350, 108, '312', 'w4', { c: K.o }); wr(A`كلّ جسر: شرط عند الطرف`, 1100, 350, 84, '312', 'w8', {}); const M1 = (x, m, id, f, c) => { wr(m, x, 1000, 92, id, f, { c }); }; M1(1850, A`الحالات: ناقص واحد`, '312', 'w15', RS); M1(980, A`اللفّات: ناقص واحد`, '312', 'w18', K.y);
};
// ---- 313-314: the test ----
const test = () => {
  page(2, G3); const t = B.T, two = on('314', -.02), C = SIM.count, V = [-2, -1, 0, 1, 2, 3], P = plotBox(330, 300, 690, 620, [-2.6, 3.6], [-2.6, 3.6]), nn = two ? C.length : Math.round(C.length * linT(w('313', 11), at('313', 'e'))); P.frame({}); for (const v of V) { put(TX[v + 2], P.x(v), P.y0 + P.H + 66, 60, { al: 'c', c: K.y }); put(TX[v + 2], P.x0 - 24, P.y(v) + 20, 60, { al: 'r', c: RS }); } line([[P.x(-2.6), P.y(-2.6)], [P.x(3.6), P.y(3.6)]], { c: K.s, w: 4, dash: [14, 14], a: .7 }); const H = {}; for (let i = 0; i < nn; i++) { const k = C[i].join(); H[k] = (H[k] || 0) + 1; } for (const k in H) { const [x, y] = k.split(',').map(Number); dot(P.x(x), P.y(y), 9 + 3.4 * Math.sqrt(H[k]), K.g, { a: .55 }); if (H[k] > 5) num(String(H[k]), P.x(x), P.y(y) + 17, 48, { al: 'c', c: K.w }); }
  put(A`العنزة: عدد اللفّات`, P.x(.5), P.y0 + P.H + 146, 78, { al: 'c', c: K.y }); { B.g.save(); B.g.translate(P.x0 - 150, P.y(.5)); B.g.rotate(-PI / 2); put(A`الحاسوب: عدد الحالات`, 0, 0, 78, { al: 'c', c: RS }); B.g.restore(); } wr(A`{y|6} جسور لكلّ بيت`, 1850, 420, 96, '313', 'w3', {}); wr(A`كلّها عشوائيّة`, 1850, 550, 88, '313', 'w7', {}); wr(A`{y|244} سلسلة`, 1850, 760, 116, '314', 'w1', {}); wr(A`العددان متساويان!`, 1850, 920, 112, '314', 'w9', { c: K.g });
};
const TX = [M`-2`, M`-1`, M`0`, M`1`, M`2`, M`3`];
// ---- 315-316: a question ----
const quiz = () => {
  page(2, A`سؤال`); const t = B.T, an = on('316', -.02), X = 520, Y = 630, R = 170; line([[X - 330, Y], [X + 640, Y]], { c: K.s, w: 3 }); line([[X, Y - 300], [X, Y + 300]], { c: K.s, w: 3 }); ring(X, Y, R, { c: K.c, w: 8 }); const s1 = pop('315', 'w5', .4), s2 = pop('315', 'w6', .4); dot(X + R / 2, Y, 24 * s1, an ? RS : K.w, { glow: 1 }); dot(X + 3 * R, Y, 24 * s2, an && B.T > w('316', 7) ? K.s : K.w, { glow: 1 }); put(M`\tfrac12`, X + R / 2, Y - 66, 92, { al: 'c', p: cl(s1) }); put(M`3`, X + 3 * R, Y - 46, 92, { al: 'c', p: cl(s2) }); put(M`1`, X + R + 26, Y + 62, 62, { al: 'c', c: K.c });
  if (!an) { wr(A`حلّان: {m|\tfrac12} و{m|3}`, 1850, 420, 110, '315', 'w4', {}); wr(A`كم حالة عند الطرف؟`, 1850, 800, 84, '315', 'w7', { c: K.y }); const u = cl((t - at('315', 'e')) / 4); if (u > 0) arc(1720, 960, 76, PI / 2, PI / 2 - TAU * (1 - u), { c: K.y, w: 14 }); } else { num('1', 1700, 520, 280, { al: 'c', c: K.y, a: fade('316', .02) }); wr(A`النصف في الداخل: حالة`, 1850, 740, 88, '316', 'w3', { c: RS }); wr(A`الثلاثة في الخارج: تكبر`, 1850, 900, 88, '316', 'w7', { c: K.s }); }
};
// ---- 317: a boundary in the middle? ----
const ask = () => {
  page(2, G3); const t = B.T, m = io(linT(w('317', 12), w('317', 18) + .2)), a = 200, x0 = 110, y = 790, n = 8, xb = x0 + lerp(0, 4, m) * a; const X = X5(x0, a); for (let j = 0; j < n; j++) rrect(x0 + j * a, y - 66, a, 136, 0, j % 2 ? '#1d3641' : '#1a303a', { a: .85 }); for (let j = 0; j < n; j++) { const L = x0 + (j + .5) * a < xb; bridge(...[X(j)[0], y, X(j)[1], y], L ? 1 : .42, IN, { w: 40 }); if (j < n - 1) bridge(X(j)[1], y, X(j + 1)[0], y, L ? .42 : 1, OUT, { w: 40 }); } for (let j = 0; j <= n; j++) { wall(x0 + j * a, y - 66, y - 26); wall(x0 + j * a, y + 26, y + 70); } for (let j = 0; j < n; j++) { atom(X(j)[0], y, 28, 0); atom(X(j)[1], y, 28, 1); }
  line([[xb, 560], [xb, 920]], { c: RS, w: 9, dash: [22, 16] }); put(M`?`, xb + 60, 610, 140, { al: 'c', c: RS, a: fade('317', 'w12') }); wr(A`حالة الحافّة تظهر حيث يتغيّر العدد`, 1850, 370, 84, '317', 'w1', { c: K.y }); wr(A`وحدّ في وسط السلسلة؟`, 1850, 1030, 108, '317', 'w12', { c: RS });
};
export const s3b = [{ n: 'ring', from: '310', f: ringP }, { n: 'sharp', from: '311', f: sharp }, { n: 'back', from: '312', f: backP }, { n: 'test', from: '313', f: test }, { n: 'quiz3', from: '315', f: quiz }, { n: 'ask3', from: '317', f: ask }];
