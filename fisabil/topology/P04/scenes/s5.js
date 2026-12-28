// s5.js: lines 501-510, problem 5: a row with one atom more
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, alpha, TAU, PI, num, rrect } from 'board';
import { pg, wr, pop, fade, think, answer, plotBox, row2, atom, bridge, bars, IN, OUT, linT, w } from './kit.js';
const G = A`نريد: مستوى عند الصفر بالضبط`, D = SIM.odd, T0 = [.7, .45, .95, .6, .4, .85, .75, .35, .9, .5], AC = K.w, BC = '#ff9fc6';
const three = (y, o = {}) => { const X = [330, 960, 1590]; bridge(X[0], y, X[1], y, .75, IN, { w: 60 }); bridge(X[1], y, X[2], y, .95, OUT, { w: 60 }); X.forEach((x, i) => atom(x, y, 62, i % 2)); put(M`\Gr{t_1}`, 645, y - 60, 90, { al: 'c' }); put(M`\Pu{t_2}`, 1275, y - 60, 90, { al: 'c' }); put(M`a_n`, X[0], y + 150, 90, { al: 'c', c: AC }); put(M`b_n`, X[1], y + 150, 90, { al: 'c', c: BC }); put(M`a_{n+1}`, X[2], y + 150, 90, { al: 'c', c: AC }); };
// ---- 501-502 ----
const ask = () => {
  const s = on('502', -.02), t = B.T; pg(1, 5, G); const wob = i => T0[i] + .13 * Math.sin(t * 1.3 + i * 2) * ss(0, 1, t - at('501', 'w18')); const X = row2(160, 160, 11, 400, 44, wob); if (on('501', 'w12')) ring(X[10], 400, 66, { c: K.y, w: 9 });
  if (!s) { put(A`أولى`, X[0], 520, 72, { al: 'c', c: AC }); put(A`ثانية`, X[1], 520, 72, { al: 'c', c: BC }); wr(A`ذرّة أولى زائدة، بلا شريك`, 1850, 690, 108, '501', 'w12', { c: K.y }); wr(A`والجسور كلّها مختلفة`, 1850, 870, 108, '501', 'w18'); return; }
  const Y = 780; line([[160, Y], [900, Y]], { c: K.y, w: 8, dash: [22, 14] }); put(M`E=0`, 930, Y + 26, 100, { c: K.y }); [-150, -95, -50, 60, 105, 160].forEach(y => line([[240, Y + y * 1.2], [800, Y + y * 1.2]], { c: K.d, w: 7 })); wr(A`الصفر: طاقة الذرّة الواحدة`, 1850, 640, 92, '502', 'w1', { c: K.c }); wr(A`هل يوجد مستوى`, 1850, 850, 104, '502', 'w11'); wr(A`عند الصفر بالضبط؟`, 1850, 1000, 104, '502', 'w14', { c: K.y });
};
// ---- 503-506: count the unknowns ----
const count = () => {
  const s4 = on('504', -.02), s5 = on('505', -.02), s6 = on('506', -.02); pg(s5 ? 2 : s4 ? 1 : 0, 5, G);
  if (!s5) { three(370); wr(M`E\,b_n=\Gr{t_1}\,a_n+\Pu{t_2}\,a_{n+1}`, 110, 720, 120, '503', 'w10'); wr(A`معادلة الذرّة الثانية`, 1850, 710, 88, '503', 'w9', { c: BC }); if (s4) { wr(M`b_n=0`, 110, 890, 108, '504', 'w1', { c: BC }); wr(A`كم معادلة؟ وكم مجهولًا؟`, 1850, 890, 108, '504', 'w7', { c: K.y }); think('504', 190, 1000); } return; }
  const X = row2(160, 160, 11, 330, 44, i => T0[i]); const p1 = fade('505', 'w10'), p2 = fade('505', 'w14'); [1, 3, 5, 7, 9].forEach((i, k) => alpha(p1, () => num(k + 1, X[i], 460, 80, { al: 'c', c: BC }))); [0, 2, 4, 6, 8, 10].forEach((i, k) => alpha(p2, () => num(k + 1, X[i], 250, 80, { al: 'c', c: AC })));
  wr(A`معادلات الذرّات الأولى: {m|0=0}`, 1850, 590, 88, '505', 'w1', { c: K.s }); wr(A`المعادلات: {m|N}`, 1850, 730, 108, '505', 'w9', { c: BC }); wr(A`المجاهيل: {m|N+1}`, 900, 730, 108, '505', 'w15', { c: AC }); if (s6) { wr(A`المجاهيل أكثر، فلا بدّ من حلّ غير الصفر`, 960, 890, 104, '506', 'w1', { al: 'c', c: K.y }); wr(A`مهما كانت الجسور`, 960, 1030, 92, '506', 'w12', { al: 'c' }); }
};
// ---- 507-508: the shape of the state ----
const shape = () => {
  const s8 = on('508', -.02); pg(2, 5, A`نريد: شكل هذه الحالة`); if (!s8) { three(370); wr(M`0=\Gr{t_1}\,a_n+\Pu{t_2}\,a_{n+1}`, 110, 690, 104, '507', 'w4'); wr(A`وضعنا {m|E=0}`, 1850, 690, 84, '507', 'w4', { c: K.s }); answer(M`\frac{a_{n+1}}{a_n}=-\frac{\Gr{t_1}}{\Pu{t_2}}`, 110, 915, 112, '507', 'w10', { u: .95 }); return; }
  wr(M`\left|\frac{a_{N+1}}{a_1}\right|=\prod_{n=1}^{N}\frac{\Gr{t_{1,n}}}{\Pu{t_{2,n}}}`, 960, 340, 92, '508', 'w1', { al: 'c' }); const P = D[0].p, Q = D[1].p;
  { const p = fade('508', 'w8'); alpha(p, () => { const X = Array.from({ length: 11 }, (_, i) => 130 + i * 75); bars(X, 740, P.slice(0, 11), 230, 34); row2(130, 75, 11, 775, 25, i => i % 2 ? .95 : .4, { w: 26 }); put(A`{m|\Pu{t_2}} أكبر: الطرف الأيسر`, 505, 900, 78, { al: 'c' }); }); }
  { const p = fade('508', 'w16'); alpha(p, () => { const X = Array.from({ length: 11 }, (_, i) => 1050 + i * 75); bars(X, 740, Q.slice(-11), 230, 34); row2(1050, 75, 11, 775, 25, i => i % 2 ? .4 : .95, { w: 26 }); put(A`{m|\Gr{t_1}} أكبر: الطرف الأيمن`, 1425, 900, 78, { al: 'c' }); }); }
  wr(A`حالة الطاقة الصفر`, 1850, 1030, 96, '508', 'w21', { c: K.y }); wr(M`\text{zero mode}`, 110, 1030, 96, '9508', 0, { c: K.c });
};
// ---- 509: move the state ----
const state = u => { const a = [1], t1 = lerp(.45, 1, u), t2 = lerp(1, .45, u); for (let i = 1; i < 6; i++) a.push(-a[i - 1] * t1 / t2); const S = a.reduce((s, x) => s + x * x, 0); return { t1, t2, p: a.map(x => x * x / S) }; };
const move = () => { pg(3, 5, A`نريد: معنى الجواب`); const u = .5 - .5 * Math.cos((B.T - at('509', 'w4')) * 1.1) * ss(-.5, .5, B.T - at('509', 'w4')) - .5 * (1 - ss(-.5, .5, B.T - at('509', 'w4'))), z = state(cl(u)), X = Array.from({ length: 11 }, (_, i) => 160 + i * 160); bars(X, 520, Array.from({ length: 11 }, (_, i) => i % 2 ? 0 : z.p[i / 2]), 300, 64); row2(160, 160, 11, 575, 44, i => i % 2 ? z.t2 : z.t1); wr(A`ذرّة واحدة لا تجد شريكًا`, 1850, 760, 108, '509', 'w1', { c: K.c }); wr(A`مكان الحالة يتغيّر`, 1850, 920, 104, '509', 'w8'); wr(A`وطاقتها لا تتغيّر`, 850, 920, 104, '509', 'w14', { c: K.y }); };
// ---- 510: random bridges ----
const test = () => { const t = B.T; pg(3, 5, A`نشكّ: 300 صفّ، بالأعداد العشوائيّة`); [2, 3].forEach((k, j) => { const y = 470 + j * 330, o = D[k], p = fade('510', j ? 'w9' : 'w4'); alpha(p, () => { const X = Array.from({ length: 19 }, (_, i) => 130 + i * 60); bars(X, y, o.p, 260, 30); row2(130, 60, 19, y + 34, 21, i => .25 + o.t[i] * .42, { w: 26 }); const lx = 1290; o.w.forEach(e => line([[lx, y - 60 - e * 48], [lx + 170, y - 60 - e * 48]], { c: Math.abs(e) < .01 ? K.y : K.c, w: Math.abs(e) < .01 ? 9 : 4 })); }); }); put(A`المستويات`, 1375, 1000, 72, { al: 'c', c: K.c, a: fade('510', 'w9') }); put(A`احتمال المستوى الأوسط`, 670, 1000, 72, { al: 'c', c: K.y, a: fade('510', 'w9') }); wr(M`|E|<10^{-14}`, 1850, 420, 66, '510', 'w12', { al: 'r', c: K.y }); wr(A`في كلّ صفّ`, 1850, 560, 76, '510', 'w9'); };
export const s5 = [{ n: 'ask5', from: '501', f: ask }, { n: 'count5', from: '503', f: count }, { n: 'shape5', from: '507', f: shape }, { n: 'move5', from: '509', f: move }, { n: 'test5', from: '510', f: test }];
