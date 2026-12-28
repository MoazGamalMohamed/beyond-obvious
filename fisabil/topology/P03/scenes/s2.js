// s2.js: lines 201-214, problem 2: how much of a wave crosses one different atom
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect } from 'board';
import { pg, wr, pop, fade, term, tick, think, answer, row, plotBox, rowOf, ball, linT, w, TC, AC, EC } from './kit.js';
const G = A`نريد: كم يعبر من الموجة؟`, D = SIM.atom, IN = K.c, RE = K.r, OUT = K.g, n = 13, x0 = 120, d = 140, mid = x0 + 6 * d, Y = 480;
const crystal = (y = Y, up = 62, r = 30) => rowOf(x0, d, n, y, r, { odd: 6, up });
// a running wave of amplitude h between xa and xb, sgn = direction
const wave = (xa, xb, y, h, c, sgn, o = {}) => line(Array.from({ length: 161 }, (_, i) => { const x = lerp(xa, xb, i / 160); return [x, y - h * Math.sin((x - sgn * B.T * 190) / 44)]; }), { c, w: o.w ?? 7, a: o.a, p: o.p });
const tall = (y = Y) => { line([[mid + 62, y], [mid + 62, y - 62]], { c: K.r, w: 5 }); line([[mid + 46, y - 62], [mid + 78, y - 62]], { c: K.r, w: 5 }); line([[mid + 46, y], [mid + 78, y]], { c: K.r, w: 5 }); put(M`\Rd{u}`, mid + 92, y - 48, 84, { al: 'l' }); };
// ---- 201-203 ----
const waves = () => {
  const s2 = on('202', -.02), s3 = on('203', -.02); pg(s2 ? 0 : 1, 2, G); crystal(); if (on('201', 'w13')) alpha(fade('201', 'w13'), () => tall()); if (s2 || on('201', 'w17')) { wave(120, mid - 150, 330, 52, IN, 1, { p: s2 ? 1 : q('201', 'w17', .8) }); arrow(300, 240, 460, 240, { c: IN, w: 10, h: 32 }); }
  if (!s2) { wr(A`ذرّة طاقتها أكبر بمقدار {m|\Rd{u}}`, 1850, 780, 96, '201', 'w10', { c: K.r }); wr(A`كم يعبر؟`, 1850, 940, 120, '201', 'w21', { c: K.y }); return; }
  put(A`السعة {m|\Cy{1}}`, 500, 266, 70, { c: IN, al: 'l' }); alpha(fade('202', 'w12'), () => { wave(120, mid - 150, 640, 34, RE, -1); arrow(460, 745, 300, 745, { c: RE, w: 10, h: 32 }); put(A`السعة {m|\Rd{r}}`, 500, 768, 70, { c: RE, al: 'l' }); });
  if (!s3) { wr(M`\psi_j=\Cy{e^{ikaj}}+\Rd{r\,e^{-ikaj}}`, 120, 950, 104, '202', 'w4'); return; } put(M`\psi_j=\Cy{e^{ikaj}}+\Rd{r\,e^{-ikaj}}`, 120, 950, 88); alpha(fade('203', 'w1'), () => { wave(mid + 150, 1800, 330, 40, OUT, 1); arrow(1330, 240, 1490, 240, { c: OUT, w: 10, h: 32 }); put(A`السعة {m|\Gr{s}}`, 1530, 266, 70, { c: OUT, al: 'l' }); }); wr(M`\psi_j=\Gr{s\,e^{ikaj}}`, 1200, 950, 88, '203', 'w7'); wr(A`{m|\left|\Gr{s}\right|^2}: احتمال العبور`, 1850, 760, 96, '203', 'w10', { c: K.y });
};
// ---- 204 ----
const ask = () => { pg(1, 2, G); crystal(400); tall(400); wr(A`مجهولان: {m|\Rd{r}} و{m|\Gr{s}}`, 1850, 650, 104, '204', 'w7'); wr(A`كم معادلة نحتاج؟`, 1850, 830, 120, '204', 'w2', { c: K.y }); think('204', 170, 975); };
// ---- 205-207: two equations ----
const solve = () => {
  const s6 = on('206', -.02), s7 = on('207', -.02); pg(2, 2, A`نريد: {m|\Rd{r}} و{m|\Gr{s}}`); const y = 330; if (!s7) { rowOf(560, 400, 3, y, 44, { odd: 1, up: 0 }); put(M`\psi_{-1}`, 560, y - 70, 72, { al: 'c' }); put(M`\psi_{0}`, 960, y - 70, 72, { al: 'c' }); put(M`\psi_{1}`, 1360, y - 70, 72, { al: 'c' }); }
  const z = { x: 110, z: 100, tz: 72 }, o = s7 ? 210 : 0; row(560 - o, M`\Cy{1}+\Rd{r}=\Gr{s}`, A`سعة واحدة للذرّة المختلفة`, '205', 'w3', { ...z, f2: 'w3' }); if (s6) row(740 - o, M`E\,\psi_0=\Rd{u}\,\psi_0-t\,(\psi_{-1}+\psi_1)`, A`معادلة شرودنغر عندها`, '206', 'w2', { ...z, f2: 'w1' }); if (s6 && !s7) { wr(M`\psi_{-1}=\Cy{e^{-ika}}+\Rd{r\,e^{ika}},\qquad \psi_1=\Gr{s\,e^{ika}}`, 110, 930, 84, '206', 'w11'); }
  if (s7) { wr(M`2it\sin ka\;(\Gr{s}-1)=\Rd{u}\,\Gr{s}`, 110, 680, 96, '207', 'w1'); wr(A`نضع الأولى في الثانية`, 1850, 670, 72, '207', 'w1', { c: K.s }); answer(M`\Gr{s}=\frac{1}{1+\frac{i\,\Rd{u}}{2t\sin ka}}`, 110, 880, 100, '207', 'w6', { c: K.w, u: 1.35 }); }
};
// ---- 208-209: the probability and its meaning ----
const EQ = M`\left|\Gr{s}\right|^2=\frac{1}{1+\left(\frac{\Rd{u}}{2t\sin ka}\right)^2}`;
const mean = () => {
  const s9 = on('209', -.02); pg(s9 ? 3 : 2, 2, s9 ? A`نريد: معنى الجواب` : A`نريد: احتمال العبور`); wr(EQ, 960, 370, 124, '208', 'w1', { al: 'c' }); if (!s9) { wr(A`{m|\Rd{u}}: الفرق في طاقة الذرّة`, 1850, 800, 92, '208', 'w12', { c: K.r }); wr(A`{m|2t\sin ka}: ما معناه؟`, 1850, 960, 92, '208', 'w15', { c: K.c }); return; }
  wr(M`2t\sin ka=\frac{\hbar v}{a}`, 110, 780, 112, '209', 'w4'); wr(A`سرعة الموجة، بوحدة الطاقة`, 1850, 770, 84, '209', 'w4', { c: K.c }); wr(A`نقارن الفرق {m|\Rd{u}} بالسرعة {m|v}`, 960, 1000, 104, '209', 'w9', { al: 'c', c: K.y });
};
// ---- 210-211: two cases that we know ----
const limits = () => {
  const s1 = on('211', -.02), t = B.T; pg(3, 2, A`نشكّ: حالتان نعرفهما`);
  if (!s1) { rowOf(x0, d, n, 520, 30); wave(120, 1800, 350, 52, IN, 1); arrow(840, 235, 1010, 235, { c: IN, w: 10, h: 32 }); wr(M`\Rd{u}=0\ \Rightarrow\ \left|\Gr{s}\right|^2=1`, 110, 740, 116, '210', 'w4'); wr(A`تعبر كلّها`, 1850, 730, 96, '210', 'w8', { c: K.g }); wr(A`ما يعترض الموجة هو الاختلاف، لا الذرّة`, 960, 950, 100, '210', 'w11', { al: 'c', c: K.y }); return; }
  const b = plotBox(170, 260, 900, 560, [0, 1], [0, 1.08]); b.frame({ xt: [0, .5, 1], yt: [0, .5, 1], z: 58 }); put(M`ka/\pi`, 620, 985, 74, { al: 'c' }); put(M`\left|\Gr{s}\right|^2`, 200, 345, 74); const p = q('211', 'w1', 1.6), F = u => Array.from({ length: 101 }, (_, i) => { const S = Math.sin(PI * (.0005 + .999 * i / 100)); return [b.x(i / 100), b.y(1 / (1 + (u / 2 / S) ** 2))]; }); line(F(.3), { c: K.y, w: 8, p }); put(M`\Rd{u}=0.3\,t`, 620, 440, 72, { al: 'c' });
  wr(A`عند الطرفين: السرعة صفر`, 1850, 450, 84, '211', 'w1', { c: K.c }); wr(A`فترتدّ الموجة كلّها`, 1850, 620, 96, '211', 'w8', { c: K.r }); wr(A`مهما صغر {m|\Rd{u}}`, 1850, 780, 96, '211', 'w11');
};
// ---- 212-213: packets ----
const film = () => {
  const s = on('213', -.02), t = B.T; pg(3, 2, A`نشكّ: رزمة موجيّة نحو الذرّة`);
  if (!s) { const F = D.film, u = lin(w('212', 2), at('212', 'e') + 2.6, t) * 60, i = Math.min(59, Math.floor(u)), f = u - i, X = k => 110 + k / 199 * 1740, y = 800; const P = F[i].map((v, k) => [X(k), y - 2.9 * lerp(v, F[i + 1][k], f)]), cut = 100; poly([[X(0), y], ...P.slice(0, cut + 1), [X(cut), y]], i > 34 ? K.r : K.c, .8); poly([[X(cut), y], ...P.slice(cut), [X(199), y]], K.g, .8); line([[110, y], [1850, y]], { c: K.d, w: 5 }); dot(X(cut), y, 22, K.r); put(M`\Rd{u}=2t`, X(cut), y + 100, 76, { al: 'c' }); wr(A`جزء يرتدّ`, 480, 960, 104, '212', 'w14', { al: 'c', c: K.r }); wr(A`وجزء يعبر`, 1440, 960, 104, '212', 'w12', { al: 'c', c: K.g }); return; }
  const b = plotBox(170, 260, 1000, 620, [0, 1], [0, 1.08]); b.frame({ xt: [0, .5, 1], yt: [0, .5, 1], z: 58 }); put(M`ka/\pi`, 670, 1040, 74, { al: 'c' }); put(M`\left|\Gr{s}\right|^2`, 200, 345, 74); const C = { 1: K.y, 2: K.o, 4: K.p }, NM = { 1: M`\Rd{u}=t`, 2: M`\Rd{u}=2t`, 4: M`\Rd{u}=4t` }; for (const u of [1, 2, 4]) { line(Array.from({ length: 101 }, (_, i) => { const S = Math.sin(PI * (.0005 + .999 * i / 100)); return [b.x(i / 100), b.y(1 / (1 + (u / 2 / S) ** 2))]; }), { c: C[u], w: 7, p: q('213', 'w8', 1) }); put(NM[u], 670, b.y(1 / (1 + (u / 2) ** 2)) - 26, 66, { al: 'c', p: q('213', 'w8', 1) }); } D.tr.forEach(([u, k, v], i) => { if (u) { const p = pop('213', 'w12', .25); if (p > 0) dot(b.x(k), b.y(v), 16 * p, C[u]); } });
  wr(A`الخطوط: الجواب`, 1850, 450, 88, '213', 'w8', { c: K.s }); wr(A`النقاط: ما عبر من الرزمة`, 1850, 620, 72, '213', 'w12'); { const p = lin(w('213', 14), w('213', 14) + .6, t); tick(1560, 800, 150, p); }
};
// ---- 214: many impurities ----
const wire = () => {
  const t = B.T; pg(4, 2, A`من ذرّة واحدة إلى سلك`); rrect(110, 250, 1740, 230, 24, '#2a3d46', { s: K.d, w: 5 }); const Z = [[300, 330], [520, 420], [760, 310], [980, 410], [1200, 330], [1450, 415], [1660, 320]]; Z.forEach(([x, y], i) => { const p = pop('214', 'w4', .3 + i * .08); if (p > 0) dot(x, y, 20 * p, K.r); }); for (let i = 0; i < 5; i++) { const u = (t * .16 + i / 5) % 1, k = Math.floor(u * 7), f = u * 7 - k, a = k ? Z[k - 1] : [120, 380], b = k < 7 ? (Z[k] || [1840, 380]) : [1840, 380], off = 30 * Math.sin(i * 2.4); ball(lerp(a[0], b[0], f), lerp(a[1], b[1], f) + off * Math.sin(PI * f), 15, '#fff3c4', '#d9a01e'); }
  const b = plotBox(200, 590, 760, 350, [0, 1], [0, 1]); b.frame({}); const F = x => .22 + .7 * (x ** 3 / (x ** 2 + .06)) * .95; line(Array.from({ length: 81 }, (_, i) => [b.x(i / 80), b.y(F(i / 80))]), { c: K.o, w: 9, p: q('214', 'w11', 1.2) }); if (on('214', 'w11')) line([[b.x(0), b.y(.22)], [b.x(1), b.y(.22)]], { c: K.y, w: 5, dash: [16, 12] }); put(A`درجة الحرارة`, 580, 1030, 68, { al: 'c', c: K.s }); put(A`المقاومة`, 230, 660, 68, { al: 'l', c: K.o });
  wr(A`شوائب كثيرة`, 1850, 620, 92, '214', 'w4', { c: K.r }); wr(A`مقاومة تبقى حين يبرد السلك`, 1850, 760, 72, '214', 'w12'); wr(A`المقاومة المتبقّية`, 1850, 900, 100, '214', 'w18', { c: K.y }); wr(M`\text{residual resistance}`, 1850, 1020, 72, '9214', 0, { al: 'r', c: K.c });
};
export const s2 = [{ n: 'waves2', from: '201', f: waves }, { n: 'ask2', from: '204', f: ask }, { n: 'solve2', from: '205', f: solve }, { n: 'mean2', from: '208', f: mean }, { n: 'limits2', from: '210', f: limits }, { n: 'film2', from: '212', f: film }, { n: 'wire2', from: '214', f: wire }];
