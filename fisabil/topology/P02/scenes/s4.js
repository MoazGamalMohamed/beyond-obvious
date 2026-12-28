// s4.js: lines 401-417, problem 4: a screw of moments in a field is a pendulum; the field in which the screw disappears
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect, clip } from 'board';
import { pg, wr, pop, fade, term, tick, think, answer, row, plotBox, pend, view, arrow3, paint, tint, linT, w } from './kit.js';
const G = A`نريد: المجال الذي يختفي عنده اللولب`, PR = SIM.screw.prof, col = a => tint(Math.cos(a));
// angle of the moment at the place u (periods, any number) in the field k, from the program
const beta = (k, u) => { const P = PR[k], n = Math.floor(u), f = (u - n) * 120, i = Math.min(119, Math.floor(f)); return lerp(P[i], P[i + 1], f - i) + TAU * n; };
const moment = (x, y, a, l, o = {}) => arrow(x - l * Math.sin(a), y + l * Math.cos(a), x + l * Math.sin(a), y - l * Math.cos(a), { c: o.c || col(a), w: o.w ?? 9, h: o.h ?? 28 });
const Barrow = (x, y, p) => { arrow(x, y + 90, x, y - 90, { c: K.p, w: 12, h: 40, p }); put(M`\Pu{B}`, x + 30, y + 20, 84, { p }); };
// ---- 401-402 ----
const ask = () => {
  const s2 = on('402', -.02), t = B.T; pg(s2 ? 0 : 1, 4, G); const V = view(900, 560, 190, 0, .28), L = [], h = s2 ? .5 : io(linT(w('401', 13), w('401', 21))) * .58, k = h < .1 ? '0.0' : h < .25 ? '0.2' : h < .35 ? '0.3' : h < .45 ? '0.4' : h < .53 ? '0.5' : '0.55'; line([V.p([-4.1, 0, 0]).slice(0, 2), V.p([4.3, 0, 0]).slice(0, 2)], { c: K.d, w: 6 });
  for (let i = 0; i <= 34; i++) { const x = -4 + i * 8 / 34, a = beta(k, (i / 34 * 2 + .5)), m = [0, -Math.sin(a), Math.cos(a)]; L.push([0, () => arrow3(V, [x, 0, 0], m, .62, { foot: 1, w: .55, n: 10, c: col(a) })]); } paint(L); if (on('401', 'w14')) Barrow(1690, 520, q('401', 'w14', .6)); 
  if (!s2) { wr(A`العزوم تلتفّ كاللولب`, 960, 830, 100, '401', 'w10', { al: 'c', c: K.c }); wr(A`مجال عموديّ على المحور`, 960, 1000, 88, '401', 'w14', { al: 'c', c: K.p }); return; }
  const X = 420, Y = 900; moment(X, Y, .9, 92, { c: K.c, w: 13, h: 40 }); arrow(X, Y + 90, X, Y - 120, { c: K.p, w: 7, h: 28 }); arc(X, Y, 74, PI / 2, PI / 2 - .9, { c: K.y, w: 8, p: q('402', 'w1', .8) }); put(M`\Y{\beta}`, X + 40, Y - 96, 84, { p: q('402', 'w2', .4) }); wr(A`{m|\Y{\beta}}: الزاوية بين العزم والمجال`, 1850, 860, 82, '402', 'w2'); wr(A`{m|\Y{\beta}(x)} على امتداد المحور {m|x}`, 1850, 1010, 82, '402', 'w8', { c: K.s });
};
// ---- 403-405: energy and equation ----
const EL = M`J\,\Y{\beta''}=\Pu{b}\,\sin\Y{\beta}`;
const eq = () => {
  const s5 = on('405', -.02), s4 = on('404', -.02); pg(s5 ? 2 : s4 ? 1 : 0, 4, A`نريد: معادلة الزاوية {m|\Y{\beta}(x)}`); const o = { x: 110, z: 104 }; row(370, M`\Cy{\frac{J}{2}\,\Y{\beta'}^2}`, A`الصلابة: مربّع المشتقّة`, '403', 'w5', { ...o, c: K.c }); row(560, M`\Pu{b\,(1-\cos\Y{\beta})}`, A`المجال: يزيد الطاقة إذا مال العزم`, '403', 'w9', { ...o, tz: 72, c: K.p }); row(740, M`-\Or{\frac{2\pi D}{L}}`, A`التفاعل: مقدار ثابت لكلّ لفّة`, '403', 'w16', { ...o, tz: 72, c: K.o }); if (!s5) wr(A`{m|L}: طول الدورة`, 760, 740, 66, '403', 'w19', { c: K.s });
  if (s4 && !s5) { wr(A`ما معادلة {m|\Y{\beta}}؟`, 1850, 950, 110, '404', 'w2', { c: K.y }); think('404', 170, 985); } if (s5) { answer(EL, 110, 970, 140, '405', 'w9', { c: K.w }); wr(A`الطاقة لا تتغيّر إذا تغيّرت {m|\Y{\beta}} قليلًا`, 1850, 910, 62, '405', 'w1', { c: K.s }); }
};
// ---- 406-407: the pendulum ----
const pendulum = () => {
  const s7 = on('407', -.02), t = B.T; pg(2, 4, A`نريد: أين رأينا هذه المعادلة؟`); const u = .5 + Math.max(0, t - at('406', 'w4')) * .30, a = beta('0.58', u); const X = 430, Y = s7 ? 760 : 640, l = s7 ? 190 : 280; line([[X, Y], [X, Y - l - 40]], { c: K.d, w: 4, dash: [10, 10] }); pend(X, Y, l, a, { w: 11, r: 32 }); arc(X, Y, 84, PI / 2, PI / 2 - ((a % TAU) + TAU) % TAU, { c: K.y, w: 7 });
  if (!s7) { wr(M`\ell\,\Y{\ddot\beta}=\Pu{g}\,\sin\Y{\beta}`, 860, 380, 120, '406', 'w4'); wr(A`البندول`, 1850, 370, 92, '406', 'w5', { c: K.o }); wr(EL, 860, 560, 120, '406', 'w1'); wr(A`اللولب`, 1850, 550, 92, '406', 'w1', { c: K.c }); wr(A`الزمن {m|t} مكان {m|x}`, 1850, 760, 84, '406', 'w7'); wr(A`الجاذبيّة {m|\Pu{g}} مكان المجال {m|\Pu{b}}`, 1850, 880, 84, '406', 'w11'); wr(A`والزاوية من الأعلى`, 1850, 1000, 84, '406', 'w14', { c: K.y }); return; }
  const n = 26, x0 = 130, d = 1660 / n, s = (t - at('407', 'w1')) * 6, m = Math.min(n, Math.floor(s)); for (let i = 0; i <= m; i++) moment(x0 + i * d, 350, beta('0.58', .5 + i / n * 1.9), 42, { w: 8, h: 24 }); wr(A`صور متتالية للبندول`, 1850, 520, 80, '407', 'w6', { c: K.s }); wr(A`يبطئ في الأعلى`, 1850, 690, 100, '407', 'w14', { c: K.g }); wr(A`ويسرع في الأسفل`, 1850, 850, 100, '407', 'w17', { c: K.r });
};
// ---- 408: the lattice of solitons ----
const lattice = () => {
  const t = B.T; pg(2, 4, A`نريد: شكل العزوم في المجال`); const n = 46, x0 = 160, W = 1600, P = 2.5; for (let i = 0; i <= n; i++) { const u = .5 + i / n * P; moment(x0 + W * i / n, 340, beta('0.6', u), 38, { w: 6, h: 20 }); } const b = plotBox(x0, 440, W, 400, [0, P], [PI, TAU * (P + .55)]); b.frame({}); put(M`\Y{\beta}`, x0 - 84, 520, 84, {}); put(M`x`, x0 + W + 24, 850, 78, {}); line(Array.from({ length: 401 }, (_, i) => { const u = i / 400 * P; return [b.x(u), b.y(beta('0.6', .5 + u) + 0)]; }), { c: K.y, w: 9, p: q('408', 'w1', 2.4) });
  wr(A`مع المجال`, 560, 560, 66, '408', 'w5', { al: 'c', c: K.g }); wr(A`لفّة كاملة في مسافة قصيرة`, 1330, 805, 62, '408', 'w11', { al: 'c', c: K.r }); term(A`شبيكة السوليتونات الكيراليّة`, M`\text{chiral soliton lattice}`, 1850, 1000, 82, '408', 'w18', { id2: '9408', f2: 0 });
};
// ---- 409-414: first integral, the best length, the end ----
const FI = M`\frac{J}{2}\,\Y{\beta'}^2=\Pu{b}\,(1-\cos\Y{\beta})+\Gr{C}`, bd = .5;
const phase = (o) => { const b = plotBox(130, 330, 690, 560, [0, TAU], [0, 3]); b.frame({}); [[0, M`0`], [PI, M`\pi`], [TAU, M`2\pi`]].forEach(([v, m]) => put(m, b.x(v), 958, 58, { al: 'c', c: K.s })); put(M`\Y{\beta}`, 640, 1015, 74, {}); put(M`\Y{\beta'}`, 150, 310, 66, {}); const f = v => Math.sqrt(2 * (.95 * (1 - Math.cos(v)) + o.C)), P = Array.from({ length: 121 }, (_, i) => [b.x(i / 120 * TAU), b.y(f(i / 120 * TAU))]); if (o.fill > 0) alpha(o.fill, () => poly([...P, [b.x(TAU), b.y(0)], [b.x(0), b.y(0)]], K.g)); line(P, { c: K.g, w: 9 }); if (o.u != null) { const v = o.u; dot(b.x(v), b.y(f(v)), 17, K.o); } return b; };
const integral = () => {
  const s0 = on('410', -.02), s1 = on('411', -.02), s2 = on('412', -.02), s3 = on('413', -.02), t = B.T; pg(s1 && !s2 ? 1 : 2, 4, s0 ? A`نريد: الثابت {m|\Gr{C}}، ثمّ نهاية اللولب` : A`نريد: أن نحلّ المعادلة مرّة واحدة`);
  const C = s2 ? lerp(.7, 0, io(linT(w('412', 1), w('412', 6)))) : .7, u = (t * .16) % 1; phase({ C, fill: .3 * fade('410', 'w13'), u: s2 ? TAU * io(linT(w('412', 1), at('412', 'e'))) * .97 : beta('0.4', u + .0) - PI > 0 ? ((beta('0.4', .5 + u) % TAU) + TAU) % TAU : 0 });
  if (!s2) { wr(EL, 900, 340, 84, '409', -.03, { c: K.s }); wr(A`نضرب في {m|\Y{\beta'}}، ونكامل`, 1850, 480, 76, '409', 'w4', { c: K.s }); wr(FI, 900, 640, 88, '409', 'w10', { d: 1.8 }); }
  if (s0 && !s2) { wr(M`J\int_0^{2\pi}\Y{\beta'}\,\dd\Y{\beta}=2\pi\,\Or{D}`, 900, 850, 92, '410', 'w13', { d: 1.8 }); if (!s1) wr(A`من أفضل طول للدورة`, 1850, 1010, 72, '410', 'w4', { c: K.g }); } if (s1 && !s2) { wr(M`\Gr{C}\to0:\;\,?`, 1850, 1020, 100, '411', 'w7', { al: 'r' }); }
  if (s1 && !s2) think('411', 150, 700); if (s2 && !s3) { const X = 1280, Y = 700, a = TAU * io(linT(w('412', 1) - 1, w('412', 7))) * .5 + PI; line([[X, Y], [X, Y - 280]], { c: K.d, w: 4, dash: [10, 10] }); pend(X, Y, 240, a, { w: 11, r: 32 }); wr(A`يصعد`, 1850, 420, 100, '412', 'w1', { c: K.o }); wr(A`زمن بلا نهاية`, 1850, 560, 88, '412', 'w6', { c: K.y }); wr(M`\Gr{C}=0,\quad L\to\infty`, 1850, 1010, 104, '412', 'w10', { al: 'r' }); }
  if (s3) { wr(M`\Y{\beta'}=2\sqrt{\frac{\Pu{b}}{J}}\;\sin\frac{\Y{\beta}}{2}`, 900, 370, 88, '413', 'w4', { d: 1.6 }); wr(M`J\int_0^{2\pi}\Y{\beta'}\,\dd\Y{\beta}=8\sqrt{\Pu{b}\,J}=2\pi\,\Or{D}`, 900, 590, 72, '413', 'w13', { d: 1.8 }); answer(M`\Pu{b}=\frac{\pi^2}{16}\cdot\Cy{\frac{D^2}{J}}`, 900, 810, 96, '414', 'w1', { c: K.w, u: 1.0 }); wr(M`\frac{B}{B_D}=0.62`, 1850, 830, 72, '414', 'w14', { al: 'r', c: K.y }); }
};
// ---- 415-416: the computer ----
const comp = () => {
  pg(3, 4, A`نشكّ: ماذا يقول الحاسوب؟`); const R = SIM.screw.rows, u = linT(w('415', 7), at('416', 'e')), k = Math.min(R.length - 1, Math.floor(u * R.length)), key = Object.keys(PR).find(v => +v === R[k][0]), L = R[k][1]; const n = 60, px = 330; clip(70, 250, 1780, 130, () => { for (let i = 0; i < n; i++) moment(110 + i * 30, 312, beta(key, .5 + i * 30 / (px * L)), 40, { w: 6, h: 20 }); });
  const b = plotBox(900, 420, 900, 500, [0, .7], [.9, 2.3]); b.frame({ xt: [0, .2, .4, .6], yt: [1, 1.5, 2], z: 50 }); put(M`B/B_D`, 1350, 1035, 62, { al: 'c', c: K.s }); put(M`L/L_0`, 925, 480, 66, {}); const xc = PI * PI / 16; line([[b.x(xc), 920], [b.x(xc), 420]], { c: K.r, w: 5, dash: [12, 10], a: fade('416', 'w7') }); line(SIM.screw.line.filter(p => p[1] < 2.3).map(p => [b.x(p[0]), b.y(p[1])]), { c: K.y, w: 7, p: q('416', 'w1', 1.6) }); R.slice(0, k + 1).forEach(p => dot(b.x(p[0]), b.y(p[1]), 13, K.w)); wr(M`\frac{\pi^2}{16}`, b.x(xc) + 20, 560, 62, '416', 'w10', { c: K.r });
  wr(A`النقاط: العزوم في الحاسوب`, 830, 560, 66, '415', 'w3'); wr(A`الخطّ: البندول`, 830, 680, 66, '416', 'w1', { c: K.y }); wr(A`{m|L_0}: الطول بلا مجال`, 830, 800, 62, '415', 'w12', { c: K.s }); 
};
// ---- 417: measured ----
const seen = () => {
  pg(4, 4, A`شبيكة السوليتونات في المختبر`); const h = '0.58', n = 40; for (let j = 0; j < 6; j++) clip(90, 290 + j * 100, 680, 96, () => { for (let i = 0; i < n; i++) moment(110 + i * 26, 338 + j * 100, beta(h, .5 + i * 26 / 330), 34, { w: 6, h: 18 }); }); rrect(80, 280, 700, 610, 10, null, { s: K.s, w: 4 }); wr(A`{m|2012}: بالمجهر الإلكترونيّ`, 1850, 420, 84, '417', 'w3'); wr(M`\mathrm{CrNb_3S_6}`, 1850, 560, 104, '417', 'w13', { al: 'r', c: K.c }); wr(A`طول الدورة المقيس يتبع المنحنى`, 1850, 710, 66, '417', 'w18', { c: K.g });
  wr(M`\text{Chiral Magnetic Soliton Lattice on a Chiral Helimagnet}`, 1850, 850, 39, '417', 'w9', { al: 'r', c: K.y, d: 1.6 }); wr(M`\text{Y. Togawa et al., Phys. Rev. Lett. 108, 107202 (2012)}`, 1850, 935, 40, '417', 'w12', { al: 'r', c: K.s, d: 1.4 });
};
export const s4 = [{ n: 'ask4', from: '401', f: ask }, { n: 'eq', from: '403', f: eq }, { n: 'pendulum', from: '406', f: pendulum }, { n: 'lattice', from: '408', f: lattice }, { n: 'integral', from: '409', f: integral }, { n: 'comp4', from: '415', f: comp }, { n: 'seen4', from: '417', f: seen }];
