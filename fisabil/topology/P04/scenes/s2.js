// s2.js: lines 201-212, problem 2: an ant measures the curvature of its ball
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect } from 'board';
import { pg, wr, pop, fade, tick, think, answer, row, plotBox, view, ball3, curve3, sph, ant, curvMap, linT, w, FC } from './kit.js';
const G = A`نريد: الانحناء من داخل السطح`, SK = ['#9fd8e8', '#1f5f78'], C0 = [0, 0, 0], PC = K.y, LC = K.o, RC = K.r;
const way = (f, b, n = 30) => Array.from({ length: n + 1 }, (_, i) => sph(b * i / n, f)), circ = b => Array.from({ length: 91 }, (_, i) => sph(b, i / 90 * TAU));
const globe = (V, b, o = {}) => { ball3(V, C0, 1, { skin: SK }); const p = o.p ?? 1, n = 16; for (let i = 0; i < n; i++) curve3(V, way(i / n * TAU, b * p), { col: PC, w: 5, c0: C0 }); if ((o.c ?? 1) > 0) curve3(V, circ(b), { col: LC, w: 11, c0: C0, p: o.c ?? 1 }); const P = V.p(C0.map((_, i) => [0, 0, 1][i])); dot(P[0], P[1], 13, K.w); };
const antOn = (V, b, f, s) => { const p = V.p(sph(b, f)), r = V.p(sph(b, f + .05)); if (p[2] > -.05) ant(p[0], p[1], s, Math.atan2(r[1] - p[1], r[0] - p[0]), B.T * .7); };
// ---- 201-203 ----
const ask = () => {
  const s2 = on('202', -.02), s3 = on('203', -.02), t = B.T, V = view(500, 600, 370, 0, .85); pg(1, 2, G);
  if (!s2) { ball3(V, C0, 1, { skin: SK }); const f = -1.9 + .35 * Math.sin(t * .5), b = .55 + .2 * Math.sin(t * .37), p = V.p(sph(b, f)); ant(p[0], p[1], 1.7, .35 * Math.sin(t * .5) + (Math.cos(t * .5) > 0 ? 0 : PI), t); wr(A`لا تغادر السطح أبدًا`, 1850, 420, 112, '201', 'w9', { c: K.c }); wr(A`كيف تعرف أنّه منحنٍ؟`, 1850, 620, 112, '201', 'w12'); wr(A`وكيف تقيس انحناءه؟`, 1850, 810, 112, '201', 'w16', { c: K.y }); return; }
  const go = lin(at('202', 'w4'), at('202', 'w9'), t), c = lin(at('202', 'w13'), at('202', 'w16') + .4, t); globe(V, .75, { p: io(go) || .02, c }); antOn(V, .75 * Math.max(.05, io(go)), -1.2 - c * 1.6, 1.5);
  wr(A`{m|\Y{r}}: طول كلّ طريق`, 1850, 420, 112, '202', 'w7'); wr(A`{m|\Or{L}}: محيط الدائرة`, 1850, 600, 112, '202', 'w16'); if (s3) { wr(M`\Or{L}=2\pi\,\Y{r}\ ?`, 1850, 810, 140, '203', 'w5', { al: 'r' }); think('203', 1130, 980); }
};
// ---- 204-205: from the outside ----
const out = () => {
  const s5 = on('205', -.02); pg(2, 2, A`نريد: محيط الدائرة، ونحن ننظر من الخارج`); const X = 470, Y = 690, R = 400, b = .75; ring(X, Y, R, { c: K.c, w: 7 }); line([[X, Y + 40], [X, Y - R - 60]], { c: K.d, w: 5, dash: [18, 12] });
  const P = [X + R * Math.sin(b), Y - R * Math.cos(b)]; arc(X, Y, R, PI / 2, PI / 2 - b, { c: PC, w: 15, p: q('204', 'w4', .8) }); put(M`\Y{r}`, X + (R + 45) * Math.sin(b / 2), Y - (R + 45) * Math.cos(b / 2) + 14, 100, { al: 'c' }); if (on('204', 'w7')) { line([[X, P[1]], P], { c: RC, w: 12, p: q('204', 'w7', .6) }); put(M`\Rd{\rho}`, (X + P[0]) / 2 - 30, P[1] + 84, 100, { al: 'c' }); } dot(P[0], P[1], 18, K.o);
  if (s5) { line([[X, Y], P], { c: K.c, w: 7 }); line([[X, Y], [X, Y - R]], { c: K.c, w: 7 }); put(M`R`, X + 205, Y - 130, 90, { c: K.c, al: 'c' }); arc(X, Y, 95, PI / 2, PI / 2 - b, { c: K.p, w: 8, p: q('205', 'w10', .5) }); if (on('205', 'w10')) put(M`\Pu{\frac rR}`, X + 62, Y - 122, 60, { al: 'c' }); }
  if (!s5) { wr(A`{m|\Rd{\rho}}: من الدائرة إلى محورها`, 1850, 430, 92, '204', 'w7'); wr(A`{m|\Rd{\rho}} أقصر من {m|\Y{r}}`, 1850, 620, 120, '204', 'w10', { c: K.y }); return; }
  wr(M`\Rd{\rho}=R\,\sin\Pu{\frac{r}{R}}`, 1850, 390, 120, '205', 'w1', { al: 'r' }); wr(A`{m|\Pu{r/R}}: زاوية الطريق`, 1850, 590, 88, '205', 'w10'); answer(M`\Or{L}=2\pi R\,\sin\frac{r}{R}`, 1850, 850, 128, '205', 'w17', { al: 'r', u: .95 });
};
// ---- 206-207: small circles ----
const small = () => {
  const s7 = on('207', -.02); pg(2, 2, A`نريد: {m|R} من قياس النملة وحدها`); wr(M`\sin x\approx x-\frac{x^3}{6}`, 110, 290, 84, '206', 'w7'); wr(A`والدائرة صغيرة`, 1850, 290, 88, '206', 'w10', { c: K.s }); wr(M`\Or{L}\approx 2\pi\,\Y{r}-\frac{\pi\,\Y{r}^3}{3R^2}`, 110, 545, 104, '206', 'w13'); wr(A`محيطها على الورق، ناقص حدّ`, 1850, 550, 76, '206', 'w13', { c: K.s });
  if (!s7) { wr(M`\Or{L}=2\pi R\,\sin\frac{\Y{r}}{R}`, 110, 830, 104, '206', 'w1'); if (!on('206', 'w17')) wr(A`النملة لا تعرف {m|R}`, 1850, 800, 96, '206', 'w2'); wr(A`الحدّ يكبر مع {m|\Y{r}^3}`, 1850, 800, 104, '206', 'w17', { c: K.y }); return; }
  answer(M`\frac{3\,(2\pi\,\Y{r}-\Or{L})}{\pi\,\Y{r}^3}=\frac1{R^2}`, 110, 830, 104, '207', 'w1', { u: .95 }); wr(A`انحناء غاوس`, 1850, 760, 108, '207', 'w19', { c: K.y }); wr(M`\text{Gaussian curvature}`, 1850, 890, 84, '9207', 0, { al: 'r', c: K.c }); wr(A`كلّ ما في الطرف الأيسر تقيسه النملة`, 960, 1035, 76, '207', 'w4', { al: 'c' });
};
// ---- 208: the same on the momentum page ----
const same = () => {
  pg(3, 2, A`نريد: معنى الجواب`); const V = view(1440, 500, 230, 0, .85); globe(V, .6); wr(A`قاست، ولم تغادر السطح`, 1440, 850, 84, '208', 'w1', { al: 'c', c: K.c }); alpha(fade('208', 'w7'), () => { const X = 470, Y = 490, s = 460; curvMap(X, Y, s, -1, { max: .5 }); const h = s / 9; for (let i = 1; i < 9; i++) { line([[X - s / 2 + i * h, Y - s / 2], [X - s / 2 + i * h, Y + s / 2]], { c: K.s, w: 2, a: .6 }); line([[X - s / 2, Y - s / 2 + i * h], [X + s / 2, Y - s / 2 + i * h]], { c: K.s, w: 2, a: .6 }); } const p = pop('208', 'w10', .4); if (p > 0) { rrect(X + h * 1.5, Y - h * 2.5, h, h, 0, null, { s: K.y, w: 9 * p }); } put(A`صفحة الزخم`, X, 850, 84, { al: 'c', c: K.g }); });
  wr(A`طور البلاطة، مقسومًا على مساحتها، هو الانحناء`, 960, 1010, 92, '208', 'w10', { al: 'c', c: K.y });
};
// ---- 209-210: the Earth, the peel ----
const numbers = () => {
  const s = on('210', -.02), t = B.T; pg(3, 2, s ? A`نريد: لماذا تتمزّق القشرة؟` : A`نريد: أعداد الأرض`);
  if (!s) { const V = view(470, 600, 360, t * .08, .8); globe(V, .157 * 2.2); wr(M`\Y{r}=1000\ \mathrm{km}`, 1850, 340, 112, '209', 'w4', { al: 'r' }); wr(M`2\pi\,\Y{r}=6283\ \mathrm{km}`, 1850, 510, 112, '209', 'w13', { al: 'r' }); wr(M`\Or{L}=6257\ \mathrm{km}`, 1850, 680, 112, '209', 'w9', { al: 'r' }); answer(M`2\pi\,\Y{r}-\Or{L}=26\ \mathrm{km}`, 1850, 890, 124, '209', 'w16', { al: 'r' }); return; }
  const X = 480, Y = 590, n = 9, TH = 1.45, S = 255, u = io(lin(w('210', 4), w('210', 7) + 1, t)); if (u < .02) { dot(X, Y, 270, '#f08a24'); for (let i = 0; i < 40; i++) { const a = i * 2.4, r = 250 * Math.sqrt((i + .5) / 40); dot(X + r * Math.cos(a), Y + r * Math.sin(a), 4, '#c96a10'); } dot(X, Y, 16, '#5a7a2a'); }
  else for (let k = 0; k < n; k++) { const a = -PI / 2 + k * TAU / n, side = sd => Array.from({ length: 25 }, (_, i) => { const th = TH * i / 24, r = lerp(Math.sin(th), th, u) * S, h = PI / n * lerp(1, th ? Math.sin(th) / th : 1, u); return [X + r * Math.cos(a + sd * h), Y + r * Math.sin(a + sd * h)]; }); const P = [...side(-1), ...side(1).reverse()]; poly(P, '#f08a24'); line([...P, P[0]], { c: '#fbe3c0', w: 5 }); dot(X, Y, 16, '#5a7a2a'); }
  wr(A`قشرة نبسطها`, 1850, 420, 112, '210', 'w4', { c: K.o }); wr(A`محيط حافّتها أقصر`, 1850, 620, 112, '210', 'w7', { c: K.y }); wr(A`فتتمزّق`, 1850, 820, 120, '210', 'w1', { c: K.r });
};
// ---- 211-212: straight steps, pressed back on the ball ----
const test = () => {
  const s = on('212', -.02), t = B.T; pg(3, 2, A`نشكّ: طرق من خطوات مستقيمة`);
  if (!s) { const V = view(480, 600, 370, .2, .85), p = lin(w('211', 4), w('211', 16), t), b = .8, m = 14; ball3(V, C0, 1, { skin: SK }); for (let k = 0; k < 24; k++) { const f = k / 24 * TAU, j = Math.floor(p * m); if (j) curve3(V, Array.from({ length: j + 1 }, (_, i) => sph(b * i / m, f)), { col: PC, w: 4, c0: C0 }); for (let i = 0; i <= j; i++) { const z = V.p(sph(b * i / m, f)); if (z[2] > 0) dot(z[0], z[1], 6, K.w); } } if (on('211', 'w18')) curve3(V, circ(b), { col: LC, w: 11, c0: C0, p: q('211', 'w18', .8) }); wr(A`خطوات صغيرة مستقيمة`, 1850, 420, 108, '211', 'w7', { c: K.y }); wr(A`بعد كلّ خطوة: نعود إلى السطح`, 1850, 610, 84, '211', 'w12'); wr(A`ثمّ نقيس المحيط {m|\Or{L}}`, 1850, 790, 108, '211', 'w18'); return; }
  const b = plotBox(190, 270, 1000, 640, [0, 10], [.85, 1.02]); b.frame({ xt: [0, 5, 10], yt: [.9, 1], z: 60 }); put(M`\Y{r}\ (10^3\ \mathrm{km})`, 700, 1040, 72, { al: 'c' }); line([[b.x(0), b.y(1)], [b.x(10), b.y(1)]], { c: K.g, w: 6, dash: [18, 12] }); const R = 6.371, F = r => 3 * (TAU * r - TAU * R * Math.sin(r / R)) / PI / r ** 3 * R * R; line(Array.from({ length: 80 }, (_, i) => { const r = .1 + i / 79 * 9.9; return [b.x(r), b.y(F(r))]; }), { c: K.c, w: 7 }); SIM.ant.forEach(([r, , k], i) => { const p = lin(.15 * i, .15 * i + .3, t - at('212')); if (p > 0 && r < 10001) dot(b.x(r / 1000), b.y(k), 17 * p, K.y); });
  wr(A`النقاط: قياس النملة {m|\times R^2}`, 1850, 400, 72, '212', 'w1', { c: K.y }); wr(A`المنحنى: من {m|2\pi R\sin\frac rR}`, 1850, 560, 68, '212', 'w2', { c: K.c }); wr(A`كلّما صغرت الدائرة`, 1850, 740, 88, '212', 'w1'); wr(A`اقترب القياس من {m|1}`, 1850, 890, 88, '212', 'w5', { c: K.g });
};
export const s2 = [{ n: 'ask2', from: '201', f: ask }, { n: 'out2', from: '204', f: out }, { n: 'small2', from: '206', f: small }, { n: 'same2', from: '208', f: same }, { n: 'numbers2', from: '209', f: numbers }, { n: 'test2', from: '211', f: test }];
