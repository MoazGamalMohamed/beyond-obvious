// s1.js: lines 101-114, problem 1: neighbours give the width of the band, hopping gives the mass
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect } from 'board';
import { pg, wr, pop, fade, term, tick, think, answer, row, plotBox, view, ball, rowOf, push, linT, w, TC, AC, EC, FC } from './kit.js';
const G = A`نريد: عرض النطاق، والكتلة قرب القاع`, D = SIM.band;
const BALL = (x, y, r) => ball(x, y, r, '#dcecf2', '#5d7f92'), EL = (x, y, r) => ball(x, y, r, '#fff3c4', '#d9a01e');
// a square net of n x m atoms round X, Y and an electron on its way
const net = (X, Y, d, n, m, r, o = {}) => { const px = i => X + (i - (n - 1) / 2) * d, py = j => Y + (j - (m - 1) / 2) * d; for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { if (i + 1 < n) line([[px(i), py(j)], [px(i + 1), py(j)]], { c: TC, w: 9, a: .85 }); if (j + 1 < m) line([[px(i), py(j)], [px(i), py(j + 1)]], { c: TC, w: 9, a: .85 }); } for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) BALL(px(i), py(j), r); if (o.way) { const s = B.T * .8 % (o.way.length - 1), k = Math.floor(s), f = io(cl((s - k) * 1.6)), a = o.way[k], b = o.way[k + 1]; EL(lerp(px(a[0]), px(b[0]), f), lerp(py(a[1]), py(b[1]), f) - 26 * Math.sin(PI * f), r * .8); } };
const cube = (X, Y, s, n, r, o = {}) => { const V = view(X, Y, s, .45 + .12 * Math.sin(B.T * .4), .32), h = (n - 1) / 2, L = [], add = (a, b) => L.push([(V.p(a)[2] + V.p(b)[2]) / 2 - .01, () => line([V.p(a).slice(0, 2), V.p(b).slice(0, 2)], { c: TC, w: 7, a: .8 })]); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) for (let k = 0; k < n; k++) { const p = [i - h, j - h, k - h]; if (i + 1 < n) add(p, [i + 1 - h, j - h, k - h]); if (j + 1 < n) add(p, [i - h, j + 1 - h, k - h]); if (k + 1 < n) add(p, [i - h, j - h, k + 1 - h]); const v = V.p(p); L.push([v[2], () => BALL(v[0], v[1], r * (1 + .12 * v[2]))]); } if (o.way) { const u = B.T * .8 % (o.way.length - 1), k = Math.floor(u), f = io(cl((u - k) * 1.6)), a = o.way[k], b = o.way[k + 1], v = V.p([0, 1, 2].map(i => lerp(a[i], b[i], f) - h)); L.push([v[2] + .05, () => EL(v[0], v[1], r * .85)]); } L.sort((a, b) => a[0] - b[0]).forEach(p => p[1]()); };
// ---- 101: two crystals ----
const ask = () => {
  pg(1, 1, G); alpha(fade('101', 'w4'), () => net(1420, 440, 118, 5, 4, 26, { way: [[0, 3], [1, 3], [1, 2], [2, 2], [3, 2], [3, 1], [4, 1], [4, 0]] })); alpha(fade('101', 'w10'), () => cube(480, 440, 145, 3, 24, { way: [[0, 0, 0], [1, 0, 0], [1, 0, 1], [1, 1, 1], [2, 1, 1], [2, 1, 2], [2, 2, 2]] })); wr(A`شبيكة مربّعة`, 1420, 735, 76, '101', 'w4', { al: 'c', c: K.s }); wr(A`شبيكة مكعّبة`, 480, 735, 76, '101', 'w10', { al: 'c', c: K.s });
  wr(A`عرض النطاق؟`, 1850, 890, 100, '101', 'w11', { c: EC }); wr(A`كتلة الإلكترون قرب القاع؟`, 1850, 1020, 100, '101', 'w17', { c: K.y });
};
// ---- 102-103: what one row gives ----
const know = () => {
  const s3 = on('103', -.02), t = B.T; pg(0, 1, G); const x0 = 260, d = 280; rowOf(x0, d, 6, 430, 46); put(M`\Gr{t}`, x0 + 2.5 * d, 380, 92, { al: 'c', p: q('102', 'w5', .4) });
  if (!s3) { wr(A`الجسر {m|\Gr{t}}: سعة القفز إلى الجارة`, 1850, 690, 92, '102', 'w5', { c: TC }); const p = fade('102', 'w15'), X = x0 + 3 * d; alpha(p, () => { for (let i = 0; i < 6; i++) { const a = PI / 2 - i * .5, X = x0 + i * d; arrow(X, 300, X + 62 * Math.cos(a), 300 - 62 * Math.sin(a), { c: AC, w: 9, h: 26 }); } }); wr(A`زاوية الخطوة {m|\Cy{ka}}: فرق الطور بينهما`, 1850, 860, 92, '102', 'w15', { c: AC }); return; }
  const X = x0 + 2 * d, p = q('103', 'w1', .6); for (const s of [-1, 1]) arrow(X + s * 60, 560, X + s * (d - 10), 560, { c: K.y, w: 11, h: 36, p }); ring(X, 430, 66, { c: K.y, w: 7, p }); wr(A`جاران متقابلان: حدّ واحد`, 1850, 730, 92, '103', 'w1', { c: K.s }); wr(M`\Or{E}=-2\Gr{t}\cos(\Cy{ka})`, 960, 940, 150, '103', 'w9', { al: 'c' });
};
// ---- 104: the question ----
const count = () => {
  pg(1, 1, G); const n = Math.floor(B.T * 1.4) % 3; { const X = 1420, Y = 430, d = 170; for (const [a, b, k] of [[1, 0, 0], [-1, 0, 0], [0, 1, 1], [0, -1, 1]]) { line([[X, Y], [X + a * d, Y + b * d]], { c: K.d, w: 10 }); BALL(X + a * d, Y + b * d, 32); } EL(X, Y, 40); }
  { const V = view(480, 430, 170, .5, .35), L = [[0, () => EL(480, 430, 40)]]; for (const [v] of [[[1, 0, 0]], [[-1, 0, 0]], [[0, 1, 0]], [[0, -1, 0]], [[0, 0, 1]], [[0, 0, -1]]]) { const p = V.p(v); L.push([p[2] / 2, () => line([[480, 430], [p[0], p[1]]], { c: K.d, w: 10 })]); L.push([p[2], () => BALL(p[0], p[1], 32)]); } L.sort((a, b) => a[0] - b[0]).forEach(x => x[1]()); }
  wr(A`المربّعة`, 1420, 720, 76, '104', 'w4', { al: 'c', c: K.s }); wr(A`المكعّبة`, 480, 720, 76, '104', 'w7', { al: 'c', c: K.s }); wr(A`كم حدًّا؟`, 1850, 870, 110, '104', 'w2', { c: K.y }); wr(A`وما عرض النطاق؟`, 1850, 1010, 110, '104', 'w9', { c: EC }); think('104', 170, 960);
};
// ---- 105-106: terms and width ----
const width = () => {
  const s6 = on('106', -.02); pg(2, 1, A`نريد: عرض النطاق`); wr(A`المربّعة`, 1850, 300, 80, '105', 'w1', { c: K.s }); wr(M`-2\Gr{t}\,(\cos \Cy{k_xa}+\cos \Cy{k_ya})`, 110, 300, 84, '105', 'w1'); wr(A`المكعّبة`, 1850, 440, 80, '105', 'w4', { c: K.s }); wr(M`-2\Gr{t}\,(\cos \Cy{k_xa}+\cos \Cy{k_ya}+\cos \Cy{k_za})`, 110, 440, 84, '105', 'w4');
  if (!s6) { wr(A`كلّ حدّ يتغيّر بين`, 1850, 680, 92, '105', 'w7'); wr(M`-2\Gr{t}\ \ldots\ {+}2\Gr{t}`, 110, 680, 120, '105', 'w10'); return; }
  const Y = 790, u = 19.5; for (const [x, n, cue, m, nm] of [[330, 1, 'w1', M`4\Gr{t}`, A`صفّ`], [820, 2, 'w1', M`8\Gr{t}`, A`مربّعة`], [1310, 3, 'w8', M`12\Gr{t}`, A`مكعّبة`]]) { const p = pop('106', cue, .7), h = 2 * n * u * 2 * p; if (p <= 0) continue; rrect(x - 90, Y - h, 180, 2 * h, 6, EC, { s: '#ffd9a8', w: 4 }); put(m, x + 110, Y + 26, 84, { p: 1 }); put(nm, x - 110, Y + 20, 62, { c: K.s, al: 'r' }); } wr(A`جيران أكثر`, 1850, 780, 80, '106', 'w12', { c: K.y }); wr(A`نطاق أوسع`, 1850, 900, 80, '106', 'w15', { c: EC });
};
// ---- 107-109: near the bottom ----
const bottom = () => {
  const s8 = on('108', -.02), s9 = on('109', -.02); pg(2, 1, A`نريد: الكتلة قرب القاع`); const b = plotBox(140, 250, 620, 560, [-PI, PI], [-2.3, 2.3]); b.frame({}); const N = 80, C = Array.from({ length: N + 1 }, (_, i) => { const x = lerp(-PI, PI, i / N); return [b.x(x), b.y(-2 * Math.cos(x))]; }); line(C, { c: EC, w: 8 }); put(M`\Cy{ka}`, 450, 905, 80, { al: 'c' }); put(M`\Or{E}`, 450, 340, 84, { al: 'c' });
  const p = q('107', 'w7', 1), R = 2.05; line(Array.from({ length: 61 }, (_, i) => { const x = lerp(-R, R, i / 60); return [b.x(x), b.y(-2 + x * x)]; }), { c: K.y, w: 7, dash: [16, 11], p }); EL(b.x(.5 * Math.sin(B.T * 1.3)), b.y(-2 * Math.cos(.5 * Math.sin(B.T * 1.3))) - 26, 24);
  const z = { x: 850, z: 92 }; wr(M`\cos \Cy{ka}\approx 1-\frac{(\Cy{ka})^2}{2}`, 850, 330, 82, '107', 'w7'); if (s8) wr(M`\Or{E}\approx -2\Gr{t}+\Gr{t}a^2\,\Cy{k}^2`, 850, 490, 82, '108', 'w1'); if (s8) { wr(M`\Or{E}=\frac{\hbar^2\Cy{k}^2}{2m}`, 850, 650, 82, '108', 'w7'); wr(A`جسيم حرّ`, 1850, 640, 72, '108', 'w8', { c: K.s }); }
  if (s9) { answer(M`\Y{m^*}=\frac{\hbar^2}{2\Gr{t}a^2}`, 850, 900, 110, '109', 'w3', { c: K.w, u: .95 }); wr(A`الكتلة الفعّالة`, 1850, 860, 72, '109', 'w17', { c: K.y }); wr(M`\text{effective mass}`, 1850, 970, 60, '9109', 0, { al: 'r', c: K.c }); } else if (s8) wr(A`لكن بكتلة أخرى`, 850, 880, 88, '108', 'w11', { c: K.y, al: 'l' });
};
// ---- 110-111: the meaning, and numbers ----
const mean = () => {
  const s = on('111', -.02), t = B.T; pg(s ? 2 : 3, 1, s ? A`نريد: عددًا` : A`نريد: معنى الكتلة الفعّالة`);
  if (!s) { [[370, 20, 1, 'w1', A`قفز أقوى: كتلة أصغر`, K.g], [690, 6, .33, 'w7', A`قفز أضعف: كتلة أكبر`, K.r]].forEach(([y, wd, a, cue, m, c]) => alpha(fade('110', cue), () => { rowOf(150, 180, 10, y, 30, { w: wd }); const u = ((t - at('110', cue)) % 3.1), X = Math.min(1760, 170 + 175 * a * u * u); EL(X, y - 68, 27); arrow(X + 34, y - 68, X + 134, y - 68, { c: FC, w: 11, h: 34 }); put(m, 1850, y + 140, 88, { c }); })); wr(A`البلّورة تحدّد كيف يستجيب الإلكترون للقوّة`, 960, 1010, 92, '110', 'w12', { al: 'c', c: K.y }); return; }
  wr(M`\Gr{t}=1\ \mathrm{eV},\qquad a=0.25\ \mathrm{nm}`, 110, 380, 108, '111', 'w3'); wr(M`\Y{m^*}=\frac{\hbar^2}{2\Gr{t}a^2}=6\times10^{-31}\ \mathrm{kg}`, 110, 610, 108, '111', 'w10'); answer(M`\Y{m^*}=0.6\,m_e`, 110, 860, 150, '111', 'w11', { c: K.w, u: .3 }); wr(A`{m|m_e}: كتلة الإلكترون الحرّ`, 1850, 850, 76, '111', 'w13', { c: K.s });
};
// ---- 112: finite crystals ----
const finite = () => {
  pg(3, 1, A`نشكّ: مستويات شبيكة صغيرة`); const lg = Math.log10, b = plotBox(200, 260, 1030, 640, [.5, 2.7], [0, 14]); b.frame({ yt: [0, 4, 8, 12], z: 60 }); for (const [v, m] of [[1, M`10`], [2, M`100`]]) { put(m, b.x(v), 965, 60, { al: 'c', c: K.s }); line([[b.x(v), 900], [b.x(v), 880]], { c: '#9fb4bf', w: 3 }); } put(A`عدد الذرّات في كلّ ضلع`, 715, 1045, 68, { al: 'c', c: K.s }); put(M`\text{width}/\Gr{t}`, 225, 330, 62, { c: K.s });
  const C = { 1: K.c, 2: K.g, 3: K.o }, NM = { 1: A`صفّ`, 2: A`مربّعة`, 3: A`مكعّبة` }; for (const d of [1, 2, 3]) { line([[b.x(.5), b.y(4 * d)], [b.x(2.7), b.y(4 * d)]], { c: C[d], w: 5, dash: [16, 12], a: .8 }); put(NM[d], b.x(2.36), b.y(4 * d) - 16, 58, { c: C[d] }); } D.size.forEach(([d, L, v], i) => { const p = pop('112', 'w4', .4 + (i % 3) * .5); if (p > 0) dot(b.x(lg(L)), b.y(v), 17 * p, C[d]); });
  wr(A`الخطوط: حسابنا`, 1850, 420, 76, '112', 'w3', { c: K.s }); wr(A`النقاط: الحاسوب`, 1850, 550, 76, '112', 'w7'); wr(A`العرض أقلّ`, 1850, 730, 92, '112', 'w10', { c: K.y }); wr(A`ويقترب كلّما كبرت`, 1850, 860, 76, '112', 'w14', { c: K.g });
};
// ---- 113-114: a packet that is pushed ----
const pushed = () => {
  const s4 = on('114', -.02), u = lin(w('113', 6), at('114', 'w5'), B.T), n = u * 30, i = Math.min(29, Math.floor(n)), f = n - i; pg(3, 1, A`نشكّ: رزمة موجيّة وقوّة ثابتة`); const X = j => 110 + (j - 200) / 1300 * 1740, S = D.snap[i], S2 = D.snap[i + 1], y0 = 470, T = n * 20, free = 400 + D.F * T * T;
  line([[110, y0], [1850, y0]], { c: K.d, w: 5 }); poly([[110, y0], ...S.map((v, k) => [X(200 + (k + .5) * 10), y0 - 2.1 * lerp(v, S2[k], f)]), [1850, y0]], K.c, .85); const xm = 400 + lerp(D.tr[i][1], D.tr[i + 1][1], f); if (free < 1440) EL(X(free), y0 + 52, 26); arrow(X(xm), 235, X(xm) + 130, 235, { c: FC, w: 12, h: 38 }); put(M`\Pu{F}`, X(xm) - 60, 262, 80);
  const b = plotBox(200, 610, 900, 330, [0, 600], [0, 1100]); b.frame({}); put(A`الزمن`, 650, 1020, 66, { al: 'c', c: K.s }); put(A`المسافة`, 225, 680, 60, { c: K.s, al: 'l' }); const L = D.tr.slice(0, i + 1).concat([[T, xm - 400]]); line(L.map(p => [b.x(p[0]), b.y(p[1])]), { c: K.c, w: 8 }); line(Array.from({ length: 41 }, (_, k) => { const s = Math.min(T, 600) * k / 40; return [b.x(s), b.y(D.F * s * s)]; }), { c: K.y, w: 6, dash: [16, 11] });
  wr(A`الأصفر: جسيم حرّ كتلته {m|\Y{m^*}}`, 1850, 690, 66, '113', 'w10', { c: K.y }); wr(A`الأزرق: الرزمة`, 1850, 800, 66, '113', 'w3', { c: K.c }); if (s4) wr(A`{m|\Cy{ka}} كبيرة: لا يصلح التقريب`, 1850, 950, 70, '114', 'w6', { c: K.r });
};
export const s1 = [{ n: 'ask1', from: '101', f: ask }, { n: 'know1', from: '102', f: know }, { n: 'count1', from: '104', f: count }, { n: 'width1', from: '105', f: width }, { n: 'bottom1', from: '107', f: bottom }, { n: 'mean1', from: '110', f: mean }, { n: 'finite1', from: '112', f: finite }, { n: 'pushed1', from: '113', f: pushed }];
