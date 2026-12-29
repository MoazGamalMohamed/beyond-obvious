// s3.js: lines 301-314, problem 3: the numbers of Paris, and a balance for gravity
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect } from 'board';
import { pg, wr, pop, fade, term, tick, think, answer, row, plotBox, valleys, vy, caes, push, linT, w, AC, EC, FC, TC } from './kit.js';
const G = A`نريد: زمن الدورة، والمسافة`, D = SIM.paris;
// the place of the atom in Paris (micrometre) at the share s of a round, from the program
const place = (s, k = 0) => { const [T, X] = D.rows[k], P = k ? 4.14 : 8.28, t = (s % 1) * P; let i = 0; while (i < T.length - 2 && T[i + 1] < t) i++; return lerp(X[i], X[i + 1], cl((t - T[i]) / (T[i + 1] - T[i]))); };
const light = (y, s, o = {}) => { const a = 150, x0 = 260; valleys(110, 1810, x0, y, -48, a, { w: 7 }); const X = x0 + place(s) / .426 * a; caes(X, vy(X, x0, y, -48, a) - 32, 32, { look: [.7, .1] }); push(X + 46, vy(X, x0, y, -48, a) - 32, 130); put(M`\Pu{F}`, X + 110, vy(X, x0, y, -48, a) - 100, 80, { al: 'c' }); return X; };
// ---- 301-302 ----
const ask = () => {
  const s2 = on('302', -.02), t = B.T; pg(s2 ? 0 : 1, 3, G); light(410, Math.max(0, (t - at('301', 'w10')) / 6)); if (!s2) { wr(A`زمن الدورة؟`, 1850, 720, 116, '301', 'w14', { c: K.y }); wr(A`وأبعد مسافة؟`, 1850, 890, 116, '301', 'w16', { c: K.g }); return; }
  const R = [[M`M=2.21\times10^{-25}\ \mathrm{kg}`, A`كتلة الذرّة`, 'w4'], [M`a=426\ \mathrm{nm}`, A`المسافة بين حفرتين`, 'w6'], [M`0.85\ \mathrm{m/s^2}`, A`التسارع`, 'w9'], [M`\Or{W}=0.55\times h\times 2.07\ \mathrm{kHz}`, A`عرض النطاق`, 'w10']]; R.forEach(([m, a, c], i) => { wr(m, 110, 610 + i * 135, 88, '302', c); wr(a, 1850, 600 + i * 135, 82, '302', c, { c: K.s }); });
};
// ---- 303-305: the time ----
const time = () => {
  const s4 = on('304', -.02), s5 = on('305', -.02), t = B.T; pg(s5 ? 2 : s4 ? 1 : 0, 3, G); const X = 400, Y = 400, R = 180, a = ((t - at('303', 'w4')) * .9) % TAU; ring(X, Y, R, { c: K.d, w: 9 }); if (a > .05) arc(X, Y, R, PI / 2 - a, PI / 2, { c: AC, w: 15 }); const f = PI / 2 - Math.max(0, a); arrow(X, Y, X + R * .86 * Math.cos(f), Y - R * .86 * Math.sin(f), { c: AC, w: 13, h: 42 }); put(M`\Cy{ka}`, X, Y + R + 84, 84, { al: 'c' });
  wr(M`\hbar\,\frac{\mathrm{d}\Cy{k}}{\mathrm{d}t}=\Pu{F}`, 800, 360, 104, '303', 'w5'); wr(A`تزيد بانتظام`, 1850, 350, 80, '303', 'w7', { c: AC }); wr(M`\Pu{F}\,a\,T_B=2\pi\hbar=h`, 800, 570, 96, '303', 'w12'); wr(A`دورة كاملة`, 1850, 560, 80, '303', 'w14', { c: AC });
  if (s4 && !s5) { wr(A`ما زمن الدورة {m|T_B}؟`, 1850, 900, 116, '304', 'w2', { c: K.y }); think('304', 170, 985); } if (s5) { wr(M`\Pu{F}=M\times0.85\ \mathrm{m/s^2}=1.9\times10^{-25}\ \mathrm{N}`, 110, 755, 78, '305', 'w1'); answer(M`T_B=\frac{h}{\Pu{F}a}=8.3\ \mathrm{ms}`, 110, 945, 106, '305', 'w8', { c: K.w, u: .95 }); }
};
// ---- 306-308: the way ----
const path = () => {
  const s8 = on('308', -.02), s7 = on('307', -.02), t = B.T; pg(s8 ? 3 : 2, 3, s8 ? A`نشكّ: قوّة مضاعفة` : A`نريد: أبعد مسافة`);
  if (!s8) { light(390, Math.max(0, (t - at('306', 'w1')) / 6)); wr(A`حفظ الطاقة`, 1850, 620, 92, '306', 'w8', { c: K.y }); wr(M`\Pu{F}\,\Gr{x}=\Or{E(k)-E(0)}`, 110, 630, 112, '306', 'w11'); if (s7) { wr(A`أكبر زيادة: {m|\Or{W}}`, 1850, 790, 92, '307', 'w1', { c: EC }); answer(M`\Gr{x_{\max}}=\frac{\Or{W}}{\Pu{F}}=4\ \mu\mathrm{m}`, 110, 860, 120, '307', 'w5', { c: K.w, u: .95 }); wr(A`أكثر من تسع حفر`, 1850, 990, 84, '307', 'w12', { c: K.g }); } return; }
  const b = plotBox(200, 280, 900, 600, [0, 10], [0, 5]); b.frame({ xt: [0, 5, 10], yt: [0, 2, 4], z: 60 }); put(A`الزمن (ميلي ثانية)`, 650, 1045, 66, { al: 'c', c: K.s }); put(A`المسافة (ميكرومتر)`, 225, 345, 58, { al: 'l', c: K.s }); D.rows.forEach(([T, X], k) => line(T.map((v, i) => [b.x(v), b.y(X[i])]).filter(p => p[0] <= 1100), { c: k ? K.o : K.g, w: 8, p: q('308', k ? 'w3' : 'w1', 1.4) })); wr(M`\Pu{F}`, b.x(3.9), b.y(4) - 22, 76, '308', 'w1', { al: 'c' }); wr(M`2\Pu{F}`, b.x(2.05), b.y(2) - 22, 76, '308', 'w3', { al: 'c' });
  wr(A`نصف الزمن`, 1850, 470, 100, '308', 'w4', { c: K.o }); wr(A`نصف المسافة`, 1850, 640, 100, '308', 'w7', { c: K.o }); wr(A`وأكبر سرعة لا تتغيّر`, 1850, 830, 80, '308', 'w10', { c: K.y });
};
// ---- 309-313: the row stands upright ----
const upright = (X, y0, y1, s, o = {}) => { const a = (y1 - y0) / 9, P = Array.from({ length: 121 }, (_, i) => { const y = lerp(y0, y1, i / 120); return [X + 44 * Math.cos(TAU * (y - y0) / a), y]; }); line(P, { c: K.r, w: 7 }); const u = .5 - .5 * Math.cos(TAU * s), k = 3, y = y0 + (k + .5) * a + u * 1.4 * a; caes(X, y, 31, { look: [0, .6] }); return y; };
const stand = () => {
  const s0 = on('310', -.02), s1 = on('311', -.02), s2 = on('312', -.02), s3 = on('313', -.02), t = B.T; pg(s2 ? 3 : s1 ? 2 : s0 ? 1 : 0, 3, s2 ? A`نريد: ماذا نقيس بهذا الصفّ؟` : A`نريد: عدد الدورات في الثانية`); const y = upright(330, 210, 1010, t * .55); arrow(330, y + 40, 330, y + 190, { c: FC, w: 12, h: 38, p: q('309', 'w5', .5) });
  if (!s1) { wr(M`\Pu{F}=M\Y{g}`, 620, 470, 150, '309', 'w5'); wr(A`وزن الذرّة`, 1850, 450, 100, '309', 'w6', { c: FC }); if (s0) { wr(A`كم دورة في الثانية؟`, 1850, 750, 120, '310', 'w2', { c: K.y }); think('310', 700, 960); } return; }
  if (!s3) wr(M`\frac{1}{T_B}=\frac{M\Y{g}\,a}{h}`, 620, 400, 120, '311', 'w1'); if (!s2) { answer(M`=1.4\times10^{3}\ \mathrm{s^{-1}}`, 620, 680, 130, '311', 'w9', { c: K.w }); wr(A`دورة في الثانية`, 1850, 850, 96, '311', 'w13', { c: K.s }); return; }
  if (!s3) { wr(A`{m|M}: معروفة بدقّة`, 1850, 590, 88, '312', 'w5'); wr(A`{m|a}: نصف طول موجة الليزر`, 1850, 720, 88, '312', 'w8'); answer(M`\Y{g}=\frac{h}{M a\,T_B}`, 620, 910, 124, '312', 'w13', { c: K.w, u: .95 }); return; } 
  wr(M`\Y{g}=\frac{h}{M a\,T_B}`, 1850, 420, 130, '312', 0, { al: 'r' }); wr(A`فلورنسا، {m|2006}`, 1850, 680, 108, '313', 'w4', { c: K.c }); wr(A`ذرّات السترونشيوم`, 1850, 820, 92, '313', 'w10'); wr(M`\text{G. Ferrari, N. Poli, F. Sorrentino, G. M. Tino,}`, 620, 930, 50, '313', 'w4', { c: K.s }); wr(M`\text{Phys. Rev. Lett. 97, 060402 (2006)}`, 620, 1000, 50, '313', 'w4', { c: K.s });
};
// ---- 314 ----
const comp = () => {
  const t = B.T, u = lin(w('314', 4), at('314', 'e') - .3, t); pg(3, 3, A`نشكّ: صفّ وقوّة ومعادلة شرودنغر`); const b = plotBox(200, 270, 980, 620, [0, 10], [0, 5]); b.frame({ xt: [0, 5, 10], yt: [0, 2, 4], z: 60 }); put(A`الزمن (ميلي ثانية)`, 690, 1050, 66, { al: 'c', c: K.s }); put(A`المسافة (ميكرومتر)`, 225, 335, 58, { al: 'l', c: K.s });
  D.rows.forEach(([T, X], k) => { const m = T.length - 1, e = u * 10, L = T.map((v, i) => [v, X[i]]).filter(p => p[0] <= e); if (L.length > 1) line(L.map(p => [b.x(p[0]), b.y(p[1])]), { c: k ? K.o : K.g, w: 9 }); }); const p = q('314', 'w11', .6); for (const [x, y, c] of [[8.28, 4.02, K.g], [4.14, 2.02, K.o]]) { line([[b.x(x), b.y(0)], [b.x(x), b.y(y)]], { c, w: 4, dash: [12, 10], p }); line([[b.x(0), b.y(y)], [b.x(x / 2), b.y(y)]], { c, w: 4, dash: [12, 10], p }); } put(M`\Pu{F}`, b.x(4.14), b.y(4.02) - 24, 76, { al: 'c', p }); put(M`2\Pu{F}`, b.x(2.3), b.y(2.02) - 24, 76, { al: 'c', p });
  wr(A`لم نذكر له نطاقًا`, 1850, 430, 80, '314', 'w8', { c: K.s }); wr(A`الزمنان كما حسبنا`, 1850, 620, 84, '314', 'w12', { c: K.y }); wr(A`والمسافتان كذلك`, 1850, 780, 84, '314', 'w15', { c: K.y });
};
export const s3 = [{ n: 'ask3', from: '301', f: ask }, { n: 'time3', from: '303', f: time }, { n: 'path3', from: '306', f: path }, { n: 'stand3', from: '309', f: stand }, { n: 'comp3', from: '314', f: comp }];
