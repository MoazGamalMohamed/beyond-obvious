// s3.js: lines 301-317, step 3: how many live at the end? three bridges, the number z, the equation of the inside and of the end, the goat counts the solutions, scissors, bridges that go back, 244 chains, a question
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip, wd, rng } from 'board';
import { page, wr, pop, fade, term, tick, cross, hang, atom, bridge, street, wall, roof, clock, h2, peg, rope, goat, plotBox, card, electron, glow, debt, TM, IN, OUT, HC, AA, BB, WOOD, RS, gapBox, handOf, mute, bars, scissors, linT, w, seq, src } from './kit.js';
export const G3 = A`نريد: قانونًا يعدّ حالات الطرف من الداخل`, T3 = K.c;
const X5 = (x0, a) => j => [x0 + (j + .28) * a, x0 + (j + .72) * a];
const arch = (x0, x1, y, h, c, p = 1, W = 13, a = 1) => { const P = Array.from({ length: 41 }, (_, i) => { const u = i / 40; return [lerp(x0, x1, u), y - h * 4 * u * (1 - u)]; }); line(P, { c: '#0c161c', w: W + 9, p, a: a * .8 }); line(P, { c, w: W, p, a }); };
const ZP = [-.4, -.75], hz = (x, y) => { const a = [x - ZP[0], y], b = [x - ZP[1], y]; return [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]]; };                      // h(z) = (z + 0.4)(z + 0.75) = 0.3 + 1.15 z + z^2
const circle = (X, Y, R, r, o = {}) => ring(X, Y, R * r, { c: o.c || K.c, w: o.w ?? 7, a: o.a, dash: o.dash });
// ---- 301: a law for every chain ----
const law = () => {
  page(2, G3); const t = B.T, a = 300, x0 = 110, y = 760, X = X5(x0, a), p = linT(w('301', 7), w('301', 10) + .4); street(x0, a, 6, y, { s1: .5, s2: .8, r: 32, w: 42, up: 76, dn: 82, roofs: 0 }); for (let j = 0; j < 5; j++) { const v = cl(p * 2 - j * .15); if (v > 0 && j < 4) arch(X(j)[1], X(j + 2)[0], y - 30, 120, T3, v); const u = cl(p * 2 - .9 - j * .1); if (u > 0 && j < 3) arch(X(j)[1], X(j + 3)[0], y - 34, 200, '#e6a3ff', u, 9); if (u > 0 && j > 0) arch(X(j)[1], X(j - 1)[0], y + 30, -130, K.o, u, 9); }
  const k = pop('301', 'w12', .5); if (k > 0) { glow(X(0)[0], y, 110, 130, .8 * cl(k), '255,120,100'); put(M`?`, X(0)[0], y - 130, 150 * k, { al: 'c', c: RS }); } wr(A`كم حالة عند الطرف؟`, 1850, 340, 116, '301', 'w11', { c: K.y }); wr(A`من الداخل وحده`, 1850, 1035, 104, '301', 'w17', {});
};
// ---- 302: three hands meet at the second atom ----
const F3 = M`0=\Te{t_1}\,a_n+\Pu{t_2}\,a_{n+1}+\Cy{t_3}\,a_{n+2}`;
const three = () => {
  page(2, G3); const a = 560, x0 = 110, y = 640, X = X5(x0, a), h3 = q('302', 'w3', .8); street(x0, a, 3, y, { s1: .5, s2: .9, r: 46, w: 56, up: 100, dn: 106, roofs: 0 }); if (h3 > 0) arch(X(0)[1], X(2)[0], y - 44, 230, T3, h3, 17); ring(X(0)[1], y, 68, { c: K.y, w: 7, p: q('302', 'w9', .5) });
  const run = (f, c, i, d) => { const p = linT(w('302', f), w('302', f + 2) + .2); if (p <= 0) return; const u = io(p), P = i === 2 ? [lerp(X(2)[0], X(0)[1], u), y - 44 - 230 * 4 * u * (1 - u)] : [lerp(X(i)[0], X(0)[1], u), y]; if (p < 1) dot(P[0], P[1], 20, c, { glow: 1 }); else ring(X(0)[1] + (i - 1) * 34, y + 104, 13, { c, w: 7 }); }; run(13, IN, 0); run(15, OUT, 1); run(18, T3, 2);
  put(M`a_n`, X(0)[0], y + 190, 88, { al: 'c', p: q('302', 'w13', .5) }); put(M`a_{n+1}`, X(1)[0], y + 190, 88, { al: 'c', p: q('302', 'w15', .5) }); put(M`a_{n+2}`, X(2)[0], y + 190, 88, { al: 'c', p: q('302', 'w18', .5) }); wr(A`الجسر الثالث {m|\Cy{t_3}}`, 1850, 330, 100, '302', 'w2', { c: T3 }); wr(F3, 960, 1010, 128, '302', 'w12', { al: 'c', d: 4 });
};
// ---- 303: the trick ----
const Fz = M`a_{n+1}=\Gr{z}\,a_n`, Fn = M`a_n=\Gr{z}^{n}`;
const trick = () => {
  page(2, G3); const t = B.T, z = on('303', 'w20'), W = z ? io(linT(w('303', 20), w('303', 22) + .4)) : 0, r = .8, f = .62 * W; put(F3, 1850, 318, 80, { al: 'r', a: .7 }); wr(Fz, 130, 510, 150, '303', 'w5', { al: 'l' }); hang(Fz, 130, 510, 150, [5, 5], A`عدد لا يتغيّر`, '303', 'w12', { c: K.g, dy: 70 }); wr(Fn, 1130, 510, 150, '303', 'w12', { al: 'l' });
  const n = 6, p = linT(w('303', 5), w('303', 11) + .3) * n; for (let j = 0; j < n; j++) { const s = back(cl(p - j + .4)), x = 220 + j * 290; if (s <= 0) continue; clock(x, 780, 100 * Math.min(1.05, s), r ** j, f * j, K.w); num(String(j), x, 952, 72, { al: 'c', c: K.s, a: cl(s) }); if (j) { arrow(x - 178, 780, x - 112, 780, { c: K.g, w: 8, h: 26, p: cl(p - j) }); put(M`\Gr{\times z}`, x - 145, 746, 58, { al: 'c', p: cl(p - j) }); } } wr(A`وقد يكون مركّبًا: يصغّر ويدير`, 1850, 1055, 76, '303', 'w20', { c: K.g });
};
// ---- 304-3041: the equation of the chain ----
const Fa = M`\Te{t_1}\,\Gr{z}^{n}+\Pu{t_2}\,\Gr{z}^{n+1}+\Cy{t_3}\,\Gr{z}^{n+2}=0`, Fq = M`\Te{t_1}+\Pu{t_2}\,\Gr{z}+\Cy{t_3}\,\Gr{z}^2=0`, F2 = M`\Te{t_1}+\Pu{t_2}\,\Gr{z}=0\ \ \Rightarrow\ \ \Gr{z}=-\frac{\Te{t_1}}{\Pu{t_2}}=-r`;
const equation = () => {
  page(2, G3); const two = on('3041', -.02), k = q('304', 'w5', .8); wr(Fa, 960, 370, 120, '304', 'w1', { al: 'c', d: 2.2 }); if (k > 0 && !two) { put(A`نقسم على {m|\Gr{z}^{n}}`, 1850, 486, 66, { c: K.g, p: k }); } wr(Fq, 960, 620, 160, '304', 'w13', { al: 'c', d: 3 }); const X = 960 - wd(Fq, 160) / 2; hang(Fq, X, 620, 160, IN, A`داخل البيت`, '304', 'w13', { c: IN, dy: 74 }); hang(Fq, X, 620, 160, OUT, A`إلى البيت التالي`, '304', 'w16', { c: OUT, dy: 74 }); hang(Fq, X, 620, 160, K.c, A`إلى الذي بعده`, '304', 'w20', { c: K.c, dy: 74 }); if (two) wr(F2, 960, 920, 108, '3041', 'w1', { al: 'c', d: 3 });
};
// ---- 305: the arrow of the bridges once more ----
const Fh = M`\Or{h}(\Gr{z})=\Te{t_1}+\Pu{t_2}\,\Gr{z}+\Cy{t_3}\,\Gr{z}^2`, Fe = M`\Gr{z}=\ee^{\ii k}`;
const same = () => {
  page(2, G3); const t = B.T, k = t * .9, X = 230, Y = 640, S = 98, T = [.75, 1.1, .55], p = q('305', 'w12', 1.2); const P = [[X, Y]]; for (const [m, c] of [[0, IN], [1, OUT], [2, T3]]) { const [x, y] = P.at(-1), n = [x + S * 1.5 * T[m] * Math.cos(m * k), y - S * 1.5 * T[m] * Math.sin(m * k)]; arrow(x, y, n[0], n[1], { c, w: 13, h: 38, p: q('305', 'w12', .5 + m * .4) }); P.push(n); } arrow(X, Y, ...P[3], { c: HC, w: 16, h: 46, p: q('305', 'w13', .8) }); peg(X, Y, 1.3); line(Array.from({ length: 121 }, (_, i) => { const f = i / 120 * TAU; let x = 0, y = 0; T.forEach((v, m) => { x += v * Math.cos(m * f); y += v * Math.sin(m * f); }); return [X + S * 1.5 * x, Y - S * 1.5 * y]; }), { c: HC, w: 4, a: .5, p });
  wr(Fe, 1850, 420, 150, '305', 'w3', { al: 'r' }); hang(Fe, 1850 - wd(Fe, 150), 420, 150, [4, 4], A`زاوية الخطوة`, '305', 'w10', { c: K.y, up: 1, dy: 50 }); wr(Fh, 1850, 660, 124, '305', 'w5', { al: 'r', d: 2 }); wr(A`متّجه الجسور`, 1850, 800, 100, '305', 'w13', { c: HC }); wr(A`دالّة واحدة: للداخل وللطرف`, 1850, 1000, 100, '305', 'w15', { c: K.y });
};
// ---- 306: the length of z ----
const lengths = () => {
  page(2, G3); const t = B.T, e = on('306', 'w11'), wv = (y, r, p, c) => { for (let j = 0; j < 15; j++) { const s = cl(p * 16 - j); if (s > 0) clock(135 + j * 118, y, 52 * s, r ** j, .55 * j + t * .0, c, {}); } }; wv(480, 1, linT(w('306', 3), w('306', 9) + .3), K.w); put(M`|\Gr{z}|=1`, 1850, 350, 108, { al: 'r', p: q('306', 'w5', .6) }); wr(A`في الداخل: تملأ السلسلة`, 90, 640, 88, '306', 'w8', { al: 'l' }); wv(840, .72, linT(w('306', 11), w('306', 18) + .3), RS); put(M`|\Gr{z}|<1`, 1850, 730, 108, { al: 'r', p: q('306', 'w14', .6) }); wr(A`عند الطرف: تتلاشى`, 90, 1000, 88, '306', 'w17', { al: 'l', c: RS });
};
// ---- 307: solutions inside the circle ----
const inside = () => {
  page(2, G3); const t = B.T, X = 560, Y = 620, R = 290, Z = [[-.4, .28], [-.4, -.28], [1.28, 0]]; line([[X - 430, Y], [X + 480, Y]], { c: K.s, w: 3 }); line([[X, Y - 345], [X, Y + 345]], { c: K.s, w: 3 }); circle(X, Y, R, 1); B.g.save(); B.g.globalAlpha *= .14 * fade('307', 'w5'); dot(X, Y, R, K.c); B.g.restore(); Z.forEach(([x, y], i) => { const s = pop('307', i < 2 ? 'w3' : 'w8', .4 + i * .1); dot(X + R * x, Y - R * y, 22 * s, i < 2 ? RS : K.s, { glow: i < 2 }); }); put(M`1`, X + R + 26, Y + 58, 66, { al: 'c', c: K.c }); put(M`\Gr{z}`, X + 440, Y - 250, 110, { al: 'c' });
  wr(A`حالة حافّة: حلّ داخل الدائرة`, 1850, 430, 72, '307', 'w1', { c: RS }); wr(A`كم حلًّا في داخلها؟`, 1850, 700, 116, '307', 'w11', { c: K.y }); wr(A`خارجها: موجة تكبر`, 1850, 880, 80, '307', 'w6', { c: K.s });
};
// ---- 308-309: the goat counts ----
const count = () => {
  page(2, G3); const t = B.T, two = on('309', -.02), sh = two ? 1 - io(linT(at('309'), w('309', 4))) : linT(w('308', 18), w('308', 27)), r = lerp(1, .16, sh), X = 370, Y = 620, R = 255, X2 = 950, Y2 = 640, S = 118, k = t * 1.5, N = ZP.filter(z => Math.abs(z) < r).length, F = Array.from({ length: 181 }, (_, i) => { const f = i / 180 * TAU, [x, y] = hz(r * Math.cos(f), r * Math.sin(f)); return [X2 + S * x, Y2 - S * y]; });
  line([[X - 320, Y], [X + 320, Y]], { c: K.s, w: 3, a: .7 }); line([[X, Y - 310], [X, Y + 310]], { c: K.s, w: 3, a: .7 }); circle(X, Y, R, 1, { w: 4, a: .35, dash: [12, 12] }); circle(X, Y, R, r); for (const z of ZP) dot(X + R * z, Y, 20, Math.abs(z) < r ? RS : K.s, { glow: Math.abs(z) < r }); dot(X + R * r * Math.cos(k), Y - R * r * Math.sin(k), 15, K.g, { glow: 1 }); put(M`\Gr{z}`, X + 300, Y - 260, 104, { al: 'c' });
  line(F, { c: HC, w: 8 }); const [gx, gy] = hz(r * Math.cos(k), r * Math.sin(k)), G = [X2 + S * gx, Y2 - S * gy]; rope(X2, Y2, G[0], G[1], 8); peg(X2, Y2, 1.4); goat(G[0], G[1] - 10, .72, Math.cos(k) > 0 ? -1 : 1, t * 6); put(M`\Or{h}(\Gr{z})`, X2 - 40, 330, 104, { al: 'c', a: two ? 0 : 1 });
  if (!two) { wr(A`لفّات الحبل`, 1850, 420, 96, '308', 'w15', { c: K.y }); num(String(N), 1730, 700, 250, { al: 'c', c: K.y, a: fade('308', 'w15') }); wr(A`كلّما مرّت بحلّ نقص واحد`, 1850, 1035, 92, '308', 'w20', { c: RS }); } else { wr(A`عدد اللفّات`, 1850, 350, 88, '309', .02, { c: K.y }); wr(A`= الحلول في الداخل`, 1850, 480, 88, '309', 'w4', { c: RS }); wr(A`= حالات الطرف`, 1850, 610, 88, '309', 'w9', { c: RS }); wr(A`عدد الداخل يحدّد عدد حالات الحافّة!`, 1850, 850, 60, '309', 'w13', {}); term(A`التقابل بين الحجم والحافّة`, A`bulk-boundary correspondence`, 1850, 1045, 88, '309', 'w20', { id2: '9309', f2: 0 }); }
};
export const s3a = [{ n: 'law', from: '301', f: law }, { n: 'three', from: '302', f: three }, { n: 'trick', from: '303', f: trick }, { n: 'equation', from: '304', f: equation }, { n: 'same', from: '305', f: same }, { n: 'lengths', from: '306', f: lengths }, { n: 'inside', from: '307', f: inside }, { n: 'count3', from: '308', f: count }];
