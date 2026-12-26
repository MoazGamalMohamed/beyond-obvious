// s3.js: lines 301-319, problem 3: the height of the flux step in a cylinder whose wall is thinner than the penetration depth
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip } from 'board';
import { pg, wr, pop, fade, term, tick, cross, hang, strikeG, think, answer, row, curl, plotBox, screen, linT, w } from './kit.js';
// ---- a hollow cylinder of superconductor: radius R, height H, wall d in pixels; f = drawn in its hole ----
export const tube = (X, Y, R, H, d, o = {}) => { const g = B.g, k = .27, T = Y - H / 2, U = Y + H / 2, E = (y, r, a, b, c) => { g.beginPath(); g.ellipse(X, y, r, r * k, 0, a, b); if (c) { g.fillStyle = c; g.fill(); } }; g.save(); if (o.a != null) g.globalAlpha *= o.a;
  const G = g.createLinearGradient(X - R, 0, X + R, 0); [[0, '#2f5265'], [.22, '#8fb8c8'], [.42, '#d6e8ee'], [.7, '#5f8b9d'], [1, '#26475a']].forEach(([u, c]) => G.addColorStop(u, c)); g.fillStyle = G; g.beginPath(); g.moveTo(X - R, T); g.lineTo(X - R, U); g.ellipse(X, U, R, R * k, 0, PI, 0, true); g.lineTo(X + R, T); g.ellipse(X, T, R, R * k, 0, 0, PI); g.fill(); E(T, R, 0, TAU, '#c5dce5'); E(T, R - d, 0, TAU, '#0c222c'); g.restore();
  if (o.flux > 0) for (const x of [-.45, 0, .45]) { const x0 = X + x * (R - d), y0 = T + (R - d) * k * .5; arrow(x0, y0, x0, y0 - (o.len ?? 210), { c: K.p, w: 9, h: 34, p: o.flux }); }
  if (o.cur != null) for (let i = 0; i < 5; i++) { const u = ((i / 5 + (o.cur * .07) % 1) % 1) * PI, x = X - R * Math.cos(u), y = U - H * .5 + R * k * Math.sin(u), dx = R * Math.sin(u), dy = R * k * Math.cos(u), l = Math.hypot(dx, dy), a = ss(.25, .6, Math.sin(u)), e = 36 * Math.sin(u); if (a > .05) arrow(x - dx / l * e, y - dy / l * e, x + dx / l * e, y + dy / l * e, { c: '#1d6b45', w: 9, h: 28, a }); } };
// the wall from above: hole radius R, wall d; o.cur = where the current flows, 'all' or 'edge'
const wall = (X, Y, R, d, o = {}) => { ring(X, Y, R + d / 2, { c: '#8fb8c8', w: d }); ring(X, Y, R, { c: '#d6e8ee', w: 3 }); ring(X, Y, R + d, { c: '#d6e8ee', w: 3 }); if (o.r != null) for (let i = 0; i < 10; i++) { const a = i / 10 * TAU + B.T * .25, r = o.r, e = 15 / r * 1.2; arrow(X + r * Math.cos(a - e), Y - r * Math.sin(a - e), X + r * Math.cos(a + e), Y - r * Math.sin(a + e), { c: '#1d6b45', w: 7, h: 20 }); } };
const G3 = A`نريد: ارتفاع الدرجة حين يرقّ الجدار`;
// ---- 301-303: the question ----
const stair = (b, h, o) => { const n = 3, P = [[b.x(0), b.y(0)]]; for (let i = 0; i < n; i++) { P.push([b.x(i + .5), b.y(i * h)], [b.x(i + .5), b.y((i + 1) * h)]); } P.push([b.x(3.3), b.y(3 * h)]); line(P, o); };
const ask = () => {
  const s2 = on('302', -.02); pg(s2 ? 1 : 0, 3, G3); const t = B.T, f = fade('301', 'w3'); alpha(f, () => tube(400, 640, 215, 380, lerp(60, 14, io(linT(w('301', 8), w('301', 12)))), { cur: t, flux: q('301', 'w13', .9), len: 235 })); wr(A`الجدار أرقّ من {m|\Cy{\lambda}}`, 400, 1010, 78, '301', 'w8', { al: 'c', c: K.c });
  const b = plotBox(960, 300, 850, 560, [0, 3.3], [0, 3.4]), p = fade('301', 'w13'); alpha(p, () => { b.frame({ xt: [], yt: [], xl: null }); put(A`المجال الذي بردت فيه`, 1810, 930, 62, { c: K.s }); put(M`\Pu{\Phi}`, 985, 375, 88, {}); }); stair(b, 1, { c: K.s, w: 8, p: q('301', 'w14', 1.6) });
  const h = q('302', 'w4', .6); if (h > 0) { const x = b.x(.95); arrow(x, b.y(0) - 4, x, b.y(1) + 4, { c: K.y, w: 6, h: 24, p: h }); put(M`\Y{\Phi_0=\frac{h}{2e}}`, x + 24, b.y(.42), 66, { p: h }); }
  const g = q('302', 'w8', 1.4); stair(b, .735, { c: K.o, w: 8, dash: [22, 16], p: g }); if (on('302', 'w9')) put(M`\Or{?}`, b.x(2.75), b.y(1.75) + 62, 118, { p: q('302', 'w9', .5) }); if (on('303', -.02)) { wr(A`أعلى أم أقصر؟`, 1810, 1035, 92, '303', 'w5', { c: K.y }); think('303', 730, 985); }
};
// ---- 304: known and wanted ----
const known = () => {
  const two = on('304', 'w12'); pg(two ? 1 : 0, 3, G3); const X = 460, Y = 620, R = 270, d = 34; alpha(fade('304', -.02), () => wall(X, Y, R, d)); const pr = q('304', 'w3', .6), pd = fade('304', 'w6'); arrow(X, Y, X + R * Math.cos(.6), Y - R * Math.sin(.6), { c: K.g, w: 7, h: 28, p: pr }); dot(X, Y, 9 * pr, K.g); put(M`\Gr{R}`, X + 66, Y - 122, 92, { p: pr });
  alpha(pd, () => { arrow(X - R + 74, Y + 10, X - R + 4, Y + 10, { c: K.o, w: 6, h: 24 }); arrow(X - R - d - 74, Y + 10, X - R - d - 4, Y + 10, { c: K.o, w: 6, h: 24 }); put(M`\Or{d}`, X - R + 26, Y - 26, 92, {}); }); const z = A`نصف القطر`;
  row(340, M`\Gr{R}`, A`نصف القطر`, '304', 'w3', { x: 1050, z: 104, tz: 88, c: K.g }); row(470, M`\Or{d}`, A`سمك الجدار`, '304', 'w6', { x: 1050, z: 104, tz: 88, c: K.o }); row(600, M`\Cy{\lambda}`, A`عمق الاختراق`, '304', 'w9', { x: 1050, z: 104, tz: 88, c: K.c }); wr(M`\Or{d}<\Cy{\lambda}\ll\Gr{R}`, 1050, 720, 88, '304', 'w11', {});
  if (two) { wr(A`نريد: الفيض {m|\Pu{\Phi}} حين يلفّ الطور {m|\Y{n}} من المرّات`, 1850, 890, 84, '304', 'w12', { c: K.y }); wr(M`\Pu{\Phi}(\Y{n})=\,?`, 1050, 1020, 108, '304', 'w15', {}); }
};
// ---- 305-307: the momentum of a pair, summed round a circle inside the wall ----
const L1 = M`\Y{\hbar\,\nabla\theta}=\Or{m^{*}\mathbf v}+\Pu{q\,\mathbf A}`, L2 = M`\Y{n\,h}=\Or{m^{*}v\cdot2\pi R}+\Pu{q\,\Phi}`;
const sum = () => {
  const s6 = on('306', -.02), s7 = on('307', -.02); pg(2, 3, A`نريد: ماذا يقول الطور عن الفيض؟`); put(L1, 110, 330, 112, { p: q('305', 'w4', 1.4), a: s7 ? .55 : 1 }); if (!s6) { hang(L1, 110, 330, 112, K.y, A`زخم الزوج`, '305', 'w6', { c: K.y, z: 78, dy: 90 }); hang(L1, 110, 330, 112, K.o, A`للحركة`, '305', 'w9', { c: K.o, z: 78, dy: 90 }); hang(L1, 110, 330, 112, K.p, A`للمجال`, '305', 'w11', { c: K.p, z: 78, dy: 90 }); }
  if (s6) { put(L2, 110, 520, 116, { p: q('306', 'w8', 2) }); wr(A`نجمع على دائرة`, 1850, 430, 78, '306', 'w1', { c: K.s }); if (!s7) { hang(L2, 110, 520, 116, K.y, A`عدد اللفّات في {m|h}`, '306', 'w8', { c: K.y, z: 74, dy: 92, dx: 60 }); hang(L2, 110, 520, 116, K.o, A`الكتلة في السرعة في المحيط`, '306', 'w15', { c: K.o, z: 74, dy: 200 }); hang(L2, 110, 520, 116, K.p, A`الشحنة في الفيض`, '306', 'w21', { c: K.p, z: 74, dy: 92, dx: 90 }); } }
  if (!s7) { const f = fade('306', 'w1'), X = 1560, Y = 860; alpha(f, () => { wall(X, Y, 150, 34, { r: 167 }); ring(X, Y, 167, { c: K.y, w: 5, dash: [14, 10], p: q('306', 'w2', 1.2) }); }); }
  else { const Y = 800, f1 = fade('307', -.02), f2 = fade('307', 'w12'); alpha(f1, () => { wall(1400, Y, 78, 92, { r: 90 }); ring(1400, Y, 140, { c: K.y, w: 6, dash: [16, 12], p: q('307', 'w4', 1) }); }); alpha(f2, () => { wall(420, Y, 140, 26, { r: 153 }); }); wr(A`جدار سميك: {m|\Or{v}=0} على الدائرة`, 1850, 1050, 74, '307', 'w9', {}); wr(A`جدار رقيق: التيّار في كلّه`, 760, 1050, 74, '307', 'w14', { c: K.o }); }
};
// ---- 308-311: the field tells us the velocity ----
const AM = M`\Pu{B}=\mu_0\,\Gr{j}\,\Or{d}`;
const ampere = () => {
  pg(2, 3, A`نريد: السرعة {m|\Or{v}}، والمجال يخبرنا بها`); const t = B.T; alpha(fade('308', -.02), () => tube(330, 700, 190, 330, 14, { cur: on('309', -.02) ? t : null, flux: q('309', 'w6', .9), len: 250 }));
  const o = { x: 640, z: 100, tz: 76 }; row(360, AM, A`قانون أمبير`, '309', 'w6', { ...o, id2: '309', f2: 'w11' }); if (!on('310', -.02)) { hang(AM, 640, 360, 100, K.g, A`التيّار في المتر المربّع`, '309', 'w14', { c: K.g, z: 70, dy: 100, dx: -60 }); hang(AM, 640, 360, 100, K.o, A`السمك`, '309', 'w18', { c: K.o, z: 70, dy: 100, dx: 260 }); }
  row(530, M`\Pu{\Phi}=\Pu{B}\cdot\pi R^2`, A`المجال في مساحة الدائرة`, '310', 'w2', o); row(690, M`\Gr{j}=q\,|\psi|^2\,\Or{v}`, A`{m|\vert\psi\vert^2} عدد الأزواج في المتر المكعّب`, '311', 'w1', { ...o, tz: 62 }); wr(M`\Cy{\lambda}^2=\frac{m^{*}}{\mu_0\,q^2\,|\psi|^2}`, 640, 850, 88, '311', 'w7', {}); wr(A`عمق الاختراق`, 1850, 850, 76, '311', 'w8', { c: K.c }); wr(M`\Or{m^{*}v}=q\,\mu_0\,\Cy{\lambda}^2\,\Gr{j}`, 640, 1025, 108, '311', 'w11', {}); wr(A`السرعة من التيّار`, 1850, 1025, 76, '311', 'w12', { c: K.y });
};
// ---- 312-313: put together and solved ----
const solve = () => {
  pg(2, 3, A`نريد: حدّ الحركة بدلالة الفيض`); const o = { x: 110, z: 104, tz: 80 }; row(380, M`\Or{m^{*}v\cdot2\pi R}=q\,\mu_0\,\Gr{j}\cdot\Cy{\lambda}^2\cdot2\pi R`, A`السرعة من التيّار`, '312', 'w1', o); row(610, M`\mu_0\,\Gr{j}=\frac{\Pu{B}}{d}=\frac{\Pu{\Phi}}{\pi R^2\,d}`, A`التيّار من الفيض`, '312', 'w2', { ...o, f2: 'w2' }); wr(M`\Or{m^{*}v\cdot2\pi R}=q\,\Pu{\Phi}\cdot\Or{\frac{2\lambda^2}{R\,d}}`, 110, 880, 120, '312', 'w5', { d: 1.8 }); wr(A`حدّ الحركة صار الفيض`, 1850, 850, 80, '312', 'w5', { c: K.o }); wr(A`مضروبًا في كسر`, 1850, 960, 80, '312', 'w8', { c: K.o });
};
const solve2 = () => {
  pg(2, 3, A`نريد: الفيض {m|\Pu{\Phi}} وحده`); const EQ = M`\Y{n\,h}=\Or{m^{*}v\cdot2\pi R}+\Pu{q\,\Phi}=q\,\Pu{\Phi}\Bigl(1+\Or{\frac{2\lambda^2}{R\,d}}\Bigr)`; put(EQ, 110, 370, 96, { p: q('313', -.03, 1.4) }); answer(M`\Pu{\Phi}=\Y{n}\cdot\frac{\Phi_0}{1+\Or{\frac{2\lambda^2}{R\,d}}}`, 110, 720, 140, '313', 'w2', { c: K.w, u: 1.32, d: 2 }); wr(A`كمّ الفيض`, 1812, 640, 80, '313', 'w4', { c: K.s }); wr(M`\Phi_0=\frac{h}{q}=\frac{h}{2e}`, 1560, 640, 74, '313', 'w4', { c: K.s, al: 'r' }); wr(A`الدرجة أقصر!`, 1850, 850, 128, '313', 'w12', { c: K.y });
};
// ---- 314-317: the limits, the numbers, the computer ----
const F = (R, d) => 1 / (1 + 2 * 3600 / (R * d)), RB = plotBox(170, 290, 800, 590, [0, 5], [0, 1.15]);
const graph = (p1, p2, o = {}) => { RB.frame({ xt: [0, 1, 2, 3, 4, 5], yt: [0, .5, 1], z: 52 }); put(M`\Gr{R}\;(\mu\mathrm{m})`, 970, 1010, 62, { al: 'r' }); put(M`\Pu{\Phi}/\Y{n}\Phi_0`, 200, 262, 66, {}); line([[RB.x(0), RB.y(1)], [RB.x(5), RB.y(1)]], { c: K.y, w: 4, dash: [16, 12] }); const C = (d, c, p) => { line(Array.from({ length: 160 }, (_, i) => { const R = i / 159 * 5; return [RB.x(R), RB.y(R ? F(R * 1000, d) : 0)]; }), { c, w: 7, p }); }; C(60, K.c, p2); C(20, K.o, p1); if (p1 >= 1) put(M`\Or{d=20\ \mathrm{nm}}`, RB.x(2.15), RB.y(.66), 58, {}); if (p2 >= 1) put(M`\Cy{d=60\ \mathrm{nm}}`, RB.x(.12), RB.y(1.05), 54, {}); if (o.dots > 0) for (const [d, c] of [['20', K.o], ['60', K.c]]) SIM.cyl[d].forEach(([R, v], i) => dot(RB.x(R / 1000), RB.y(v), 12 * cl(o.dots * 11 - i), '#fff', {})); };
const doubt = () => {
  pg(3, 3, A`نشكّ: ماذا يحدث في الحالات السهلة؟`); alpha(fade('314', -.02), () => graph(q('314', 'w3', 2), q('315', 'w1', 1.6))); const FR = M`\Pu{\Phi}=\frac{\Y{n}\,\Phi_0}{1+\Or{\frac{2\lambda^2}{R\,d}}}`; put(FR, 1080, 350, 88, { p: 1, a: .9 });
  wr(A`{m|\Gr{R}} أكبر: الكسر أصغر`, 1850, 560, 80, '314', 'w3', { c: K.g }); wr(A`نعود إلى الدرجة الكاملة`, 1850, 670, 80, '314', 'w9', { c: K.y }); wr(A`{m|\Or{d}} أرقّ: الكسر أكبر`, 1850, 830, 80, '315', 'w1', { c: K.o }); wr(A`أزواج قليلة، فتسرع أكثر`, 1850, 940, 80, '315', 'w6', { c: K.o }); wr(A`نصيب الحركة أكبر`, 1850, 1045, 80, '315', 'w13', {});
};
const numbers = () => {
  pg(3, 3, A`نشكّ: ماذا تقول الأرقام والحاسوب؟`); graph(1, 1, { dots: q('317', 'w9', 1.6, u => u) }); const k = pop('317', 'w1', .5); if (k > 0) { ring(RB.x(1), RB.y(F(1000, 20)), 26 * k, { c: K.r, w: 6 }); line([[RB.x(1), RB.y(0)], [RB.x(1), RB.y(F(1000, 20)) + 26]], { c: K.r, w: 4, dash: [10, 10], a: k }); }
  wr(M`R=1\ \mu\mathrm{m},\;\;d=20\ \mathrm{nm},\;\;\lambda=60\ \mathrm{nm}`, 1850, 300, 50, '316', 'w2', { al: 'r', d: 2.6 }); wr(M`\Or{\frac{2\lambda^2}{R\,d}}=\frac{2\times60^2}{1000\times20}=0.36`, 1850, 480, 78, '316', 'w12', { al: 'r' }); wr(M`\frac{\Pu{\Phi}}{\Y{n}\Phi_0}=\frac{1}{1.36}=0.74`, 1850, 690, 92, '317', 'w1', { al: 'r' }); wr(A`والمعادلة كاملة داخل الجدار: {m|0.73}`, 1850, 870, 72, '317', 'w9', {}); if (on('317', 'w9')) { dot(1840, 960, 12, '#fff', { a: fade('317', 'w9') }); wr(A`حلّ الحاسوب`, 1810, 980, 66, '317', 'w10', { c: K.s }); wr(A`جدار أسمك: التقريب أضعف`, 945, 840, 58, '317', 'w14', { c: K.c }); }
};
// ---- 318-319: what is protected ----
const whole = () => {
  pg(3, 3, A`نشكّ: هل انكسر العدد؟`); const x = 210, W = 1500, y = 420, H = 130, p = q('318', 'w6', .8), s = q('318', 'w14', .9), f = .735; put(L2, 960 - B.wd(L2, 108) / 2, 340, 108, { p: q('318', 'w1', 1.4) }); if (p > 0) { rrect(x, y, W * p, H, 10, K.y); if (s > 0) { rrect(x + W * (1 - f * s), y + 170, W * f * s, H, 10, K.p); rrect(x, y + 170, W * (1 - f) * s, H, 10, K.o); } }
  alpha(p, () => put(A`لفّات الطور: عدد لا ينكسر`, x + W / 2, y + 88, 80, { al: 'c', c: K.k })); alpha(ss(.7, 1, s), () => { put(A`المجال: {m|74\%}`, x + W * .632, y + 258, 74, { al: 'c', c: K.k }); put(A`الحركة: {m|26\%}`, x + W * .132, y + 258, 64, { al: 'c', c: K.k }); });
  wr(A`ما لا يتغيّر هو عدد اللفّات، لا الفيض وحده`, 960, 850, 104, '318', 'w6', { al: 'c', c: K.y }); wr(M`\text{Quantization of Flux in a Superconducting Cylinder}`, 960, 975, 62, '319', 'w1', { al: 'c', c: K.c, d: 1.8 }); wr(M`\text{J. Bardeen, Phys. Rev. Lett. 7, 162 (1961)}`, 960, 1050, 48, '319', 'w3', { al: 'c', c: K.s, d: 1.4 });
};
export const s3 = [{ n: 'ask3', from: '301', f: ask }, { n: 'known', from: '304', f: known }, { n: 'sum', from: '305', f: sum }, { n: 'ampere', from: '308', f: ampere }, { n: 'solve', from: '312', f: solve }, { n: 'solve2', from: '313', f: solve2 }, { n: 'doubt', from: '314', f: doubt }, { n: 'numbers', from: '316', f: numbers }, { n: 'whole', from: '318', f: whole }];
