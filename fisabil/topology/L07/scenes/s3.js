// s3.js: lines 301-306, one rule for all references, why it must fail, the whirl of the first rule, the three whirls of the second, the date line
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rng, n1, rrect, clip } from 'board'; import { land2, land3 } from 'world';
import { wr, pop, fade, page, under, tick, view, ball3, curve3, sph, clock, deg, pageK, grid, dk, lower, ruled, RA, RB, cr, cm, ca, handAt, FC, NC, KX, KY, HA, HB, XC } from './kit.js';
export const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), U0 = -PI / 2, ART = (x, y) => dk(x, y, -.2, .18, .1);       // the page shows momenta from -pi/2 to 3 pi/2; the knob of the crystal of the article
export const place = (P, x, y) => { const f = v => { const s = (v - (P.U ?? U0)) / TAU; return P.wrap ? (s % 1 + 1) % 1 : s; }; return P.p(f(x), f(y)); }, node = (i, n) => U0 + (i + .5) * TAU / n;
export const field = (P, n, v, hand, c, o = {}) => { const L = P.s / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const x = node(i, n), y = node(j, n); if (o.in && !o.in(x, y)) continue; const r = ruled(lower(ART(x, y)), v), p = place(P, x, y); handAt(p[0], p[1], r[hand], L * .92, c, { w: o.w ?? 4.5, h: 15, a: o.a }); } };
export const mark = (P, x, y, a, c = NC, R = 62) => {      // a ring that closes round a place of the page
  if (a <= 0) return; const p = place(P, x, y); ring(p[0], p[1], R * (2 - Math.min(1, a)), { c, w: 9, a: Math.min(1, a) }); };

// ---- 301: one rule for all clocks ----
const CITY = [[-74, 40], [-46, -23], [0, 51], [36, -1], [77, 28], [139, 35], [151, -33]];
const cities = () => {
  const t = B.T, P = pageK(480, 620, 720), n = 5, set = io(linT(w('301', 9), w('301', 16))), go = io(linT(w('301', 21), w('301', 25))); page(2, A`نريد: أن نرى الدورات الكاملة`, { goalAt: ['301', 'w4'] }); P.back(); grid(P, n, { a: .35 }); P.rim(); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const c = P.p((i + .5) / n, (j + .5) / n), f = 2.6 * n1(i * 1.7 + 3, j * 2.3 + 1) * PI + .6 * Math.sin(t * .8 + i * 2 + j); clock(c[0], c[1], 52, 1, lerp(f, 0, cl(set * 1.6 - (i + j) * .07)), K.w, { a: fade('301', .1, .5) }); }
  const a = fade('301', 'w16', .6), F = (lo, la) => [1420 + lo * 2.42, 640 - la * 2.42]; if (a > 0) alpha(a, () => { rrect(985, 420, 870, 390, 0, '#173f52'); clip(985, 420, 870, 390, () => land2(F, { c: '#5f8f5a' })); rrect(985, 420, 870, 390, 0, null, { s: '#cfe3ea', w: 5 }); CITY.forEach(([lo, la], i) => { const p = F(lo, la); clock(p[0], p[1], 46, 1, lerp(2.2 * Math.sin(i * 2.3 + 1), 0, cl(go * 1.6 - i * .09)), K.w); }); });
  wr(A`قاعدة واحدة لكلّ المراجع`, 1850, 330, 88, '301', 'w15', { c: K.y }); wr(A`المراجع كساعات المدن`, 1420, 925, 72, '301', 'w23', { al: 'c', c: K.s });
};

// ---- 302: a rule that works everywhere ----
const ifGood = () => {
  const t = B.T, P = pageK(480, 620, 720), n = 7, bad = on('302', 'w17'), f = fade('302', 'w26', .5); page(2, A`نريد: ماذا لو نجحنا؟`); P.back(); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const c = P.p((i + .5) / n, (j + .5) / n), X = (i + .5) / n, Y = (j + .5) / n, g = .7 * Math.sin(TAU * X + .5 * t) + .6 * Math.cos(TAU * Y), dx = X - .5, dy = Y - .5, r = Math.hypot(dx, dy), h = lerp(g, -Math.atan2(dy, dx) + PI / 2, f * ss(.62, .1, r)); handAt(c[0], c[1], cr(f > 0 ? lerp(1, cl(r * 5), f) : 1, h), 76, K.w, { w: 6, h: 22 }); } grid(P, n, { a: .22 }); P.rim(); if (f > 0) { const c = P.p(.5, .5); ring(c[0], c[1], 76, { c: K.r, w: 10, a: f }); }
  const wl = on('302', 'w9') && !bad; if (wl) { const k = Math.floor((t - w('302', 9)) * 3), i = 1 + (k * 3) % 5, j = 1 + (k * 5) % 5, u = ((t - w('302', 9)) * 3) % 1, p = P.p(i / n, (j + .5) / n); line([[p[0], p[1] - 48], [p[0], p[1] + 48]], { c: K.w, w: 8 }); arrow(p[0] - 22, p[1] + 44, p[0] - 22, p[1] - 44, { c: K.y, w: 9, h: 30, a: 1 - u * .5 }); arrow(p[0] + 22, p[1] - 44, p[0] + 22, p[1] + 44, { c: K.r, w: 9, h: 30, a: 1 - u * .5 }); }
  wr(A`قاعدة تنجح في كلّ مكان`, 1850, 370, 88, '302', 'w2', {}); arrow(1430, 420, 1430, 500, { c: K.s, w: 9, h: 34, p: q('302', 'w6', .4) }); put(M`\Y{C}\;=\;0`, 1430, 600, 130, { al: 'c', p: q('302', 'w7', .7) }); line([[1040, 690], [1820, 690]], { c: K.s, w: 4, a: .6 * fade('302', 'w17') }); put(M`\Y{C}\;\neq\;0`, 1430, 810, 130, { al: 'c', p: q('302', 'w18', .8) }); arrow(1430, 850, 1430, 930, { c: K.s, w: 9, h: 34, p: q('302', 'w23', .4) }); wr(A`لا بدّ أن تفشل القاعدة`, 1850, 1020, 88, '302', 'w24', { c: K.r });
};

// ---- 303, 304: first hand up ----
const two = (x, y, a, b, L, al = 1) => { const f = (h, c, W) => { const r = Math.hypot(...h); if (r < .03) return; const k = ca(h); arrow(x, y, x - Math.sin(k) * L * r, y - Math.cos(k) * L * r, { c, w: W, h: 18, a: al }); }; f(b, HB, 6); f(a, HA, 6); };
const PG = () => pageK(500, 615, 790);
const rule1 = () => {
  const t = B.T, P = PG(), n1x = 8, n2 = 16, zero = on('304', -.02), set = io(linT(w('303', 9), w('303', 16))), den = fade('303', 'w18', .8); page(2, zero ? A`نريد: أين تفشل القاعدة؟` : A`نريد: قاعدة للمراجع`); P.back(); P.rim();
  if (den < 1) for (let i = 0; i < n1x; i++) for (let j = 0; j < n1x; j++) { const x = node(i, n1x), y = node(j, n1x), l = lower(ART(x, y)), f = (1 - set) * (PI * 2.4 * n1(i * 1.3 + 7, j * 1.9 + 2) + .5 * Math.sin(t + i + 2 * j)), p = place(P, x, y), e = cr(1, f); two(p[0], p[1], cm(l[0], e), cm(l[1], e), 50, fade('303', .02 + .01 * (i + j), .3) * (1 - den)); }
  if (den > 0) field(P, n2, RA, 'b', HB, { a: den });
  const X = 1440, Y = 545, R = 205, z = io(linT(w('304', 1), w('304', 3))), rad = .55, u = linT(w('304', 14), w('304', 18) + .3), dir = on('304', 'w14') ? u * TAU : 0, kx = zero ? lerp(lerp(1.9, 0, z), rad * Math.cos(dir), ss(w('304', 10), w('304', 13), t)) : 1.9, ky = zero ? lerp(lerp(1.0, 0, z), rad * Math.sin(dir), ss(w('304', 10), w('304', 13), t)) : 1.0, L = lower(ART(kx, ky)), tw = zero ? 0 : (1 - set) * (2.2 + .5 * Math.sin(t)), e = cr(1, tw), ha = cm(L[0], e), hb = cm(L[1], e), p0 = place(P, kx, ky);
  const big = fade('303', 'w7', .5); if (big > 0) { ring(p0[0], p0[1], 34, { c: K.y, w: 6, a: big }); clock(X, Y, R, 0, 0, K.w, { a: big }); alpha(big, () => { for (const [h, c] of [[hb, HB], [ha, HA]]) { const r = Math.hypot(...h); if (r < .04) continue; const k = ca(h), l = R * .9 * r; arrow(X, Y, X - Math.sin(k) * l, Y - Math.cos(k) * l, { c, w: 16, h: Math.min(50, l * .6) }); } dot(X, Y, 14, K.w); if (dir) arc(X, Y, R * .5, PI / 2 + ca(lower(ART(rad, 0))[1]), PI / 2 + ca(lower(ART(rad, 0))[1]) - dir, { c: K.y, w: 12 }); }); }
  if (on('3041', -.02)) [[PI, PI], [PI, 0], [0, PI]].forEach(([x, y], i) => { const a = ss(0, .35, t - w('3041', 2) - .2 * i), c = place(P, x, y); if (a > 0) { ring(c[0], c[1], 58, { c: K.s, w: 6, a }); tick(c[0] + 62, c[1] - 52, 44, ss(0, .4, t - w('3041', 6) - .15 * i)); } });
  if (!zero) { wr(A`السعة الأولى إلى أعلى`, X, 890, 76, '303', 'w12', { al: 'c' }); wr(A`ثم نرسم الثانية`, X, 1010, 84, '303', 'w17', { al: 'c', c: HB }); } else { const c = place(P, 0, 0); if (on('304', 'w10')) ring(c[0], c[1], rad / TAU * P.s, { c: K.y, w: 6, a: .8 * fade('304', 'w10') }); wr(A`الأولى: {m|0}`, X, 890, 92, '304', 'w3', { al: 'c', c: K.r }); wr(A`دوّامة!`, X, 1025, 130, '304', 'w19', { al: 'c', c: K.y, d: .4 }); }
};

// ---- 305: second hand up ----
const rule2 = () => {
  const t = B.T, P = PG(), m = fade('305', 'w3', 1.2), v = [[1540, 330]]; page(2, A`نريد: قاعدة أخرى`); P.back(); P.rim(); if (m < 1) field(P, 16, RA, 'b', HB, { a: 1 - m }); if (m > 0) field(P, 16, RB, 'a', HA, { a: m }); mark(P, 0, 0, 1 - fade('305', 'w9', .7), NC); [[PI, PI], [PI, 0], [0, PI]].forEach(([x, y], i) => mark(P, x, y, ss(0, .4, t - w('305', 14) - .22 * i), NC));
  const X = 1440, Y = 480, R = 175, L = lower(ART(1.9, 1)), f = io(linT(w('305', 3), w('305', 8))), e = cr(1, -ca(L[1]) * f), h = [cm(L[0], e), cm(L[1], e)]; clock(X, Y, R, 0, 0, K.w); [[h[1], HB], [h[0], HA]].forEach(([g, c]) => { const r = Math.hypot(...g), k = ca(g), l = R * .9 * r; arrow(X, Y, X - Math.sin(k) * l, Y - Math.cos(k) * l, { c, w: 14, h: Math.min(46, l * .6) }); }); dot(X, Y, 13, K.w); wr(A`السعة الثانية إلى أعلى`, X, 790, 76, '305', 'w4', { al: 'c', c: HB }); num('3', 1640, 985, 170, { al: 'c', c: K.y, p: q('305', 'w14', .4) }); wr(A`دوّامات`, 1560, 975, 104, '305', 'w15', { c: K.y });
};

// ---- 306: the date line ----
const dateLine = () => {
  const t = B.T, V = view(560, 610, 340, .5 + .16 * (t - at('306')), .30), lo = 3.1 + 1.6 * Math.sin(Math.max(0, t - w('306', 3)) * 1.1) - .16 * (t - at('306')); page(2, A`نريد: ما الذي لا يتغيّر؟`); ball3(V, [0, 0, 0], 1, { solid: 1, grid: 0 }); land3(V, 1, .2); for (const c of ['#0c1418', K.y]) curve3(V, Array.from({ length: 61 }, (_, i) => sph(i / 60 * PI, lo - .5, 1.005)), { col: c, w: c === K.y ? 13 : 20, back: .25 }); for (const s of [0, PI]) { const p = V.p(sph(s, 0, 1.0)); if (p[2] > -.2) dot(p[0], p[1], 17, K.r); } wr(A`خطّ التاريخ`, 1850, 400, 124, '306', 'w1', { c: K.y }); wr(A`ننقله`, 1850, 580, 104, '306', 'w3', { c: K.g }); wr(A`ولا نمحوه`, 1850, 745, 104, '306', 'w4', { c: K.r }); wr(A`فما الذي يبقى؟`, 1850, 965, 124, '306', 'w6', {});
};
export const s3 = [{ n: 'cities', from: '301', f: cities }, { n: 'ifGood', from: '302', f: ifGood }, { n: 'rule1', from: '303', f: rule1 }, { n: 'rule2', from: '305', f: rule2 }, { n: 'dateLine', from: '306', f: dateLine }];
