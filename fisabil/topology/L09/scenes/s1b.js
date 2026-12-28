// s1b.js: lines 111-123: when does nobody live there, the number of the inside, the silent atoms, the tail, two ends, the computer, the atoms of Illinois, a question
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip, wd, rng } from 'board';
import { page, wr, pop, fade, term, tick, cross, hang, atom, bridge, street, wall, roof, clock, hl, h2, peg, rope, plotBox, card, ratio, electron, glow, TM, IN, OUT, HC, AA, BB, WOOD, RS, gapBox, handOf, mute, bars, linT, w, seq, src } from './kit.js'; import { G1 } from './s1.js';
const X5 = (x0, a) => j => [x0 + (j + .28) * a, x0 + (j + .72) * a];
// ---- 111: the inner bridge is the stronger one ----
const grow = () => {
  page(0, G1); const t = B.T, a = 330, x0 = 90, y = 860, n = 5, X = X5(x0, a), sw = io(linT(w('111', 20), w('111', 23) + .3)), g = linT(w('111', 11), w('111', 14) + .2) * n, r = lerp(1.62, .6, sw); street(x0, a, n, y, { s1: lerp(1, .42, sw), s2: lerp(.42, 1, sw), r: 36, w: 48, up: 80, dn: 86, roofs: 0 });
  for (let j = 0; j < n; j++) { const s = sw > 0 ? 1 : cl(g - j), h = lerp(24, 330, sw) * r ** (2 * j) * s; if (h > 0) { const H = Math.min(h, 420); rrect(X(j)[0] - 42, y - 62 - H, 84, H, 6, RS); if (h > 420) arrow(X(j)[0], y - 62 - 436, X(j)[0], y - 62 - 520, { c: RS, w: 14, h: 40, a: 1 - sw }); } }
  put(M`\Gr{r}>1`, 130, 340, 140, { al: 'l', p: q('111', 'w8', .7), a: 1 - sw }); put(M`\Gr{r}<1`, 130, 340, 140, { al: 'l', a: sw, c: K.w }); alpha(1 - sw, () => wr(A`تكبر بلا نهاية!`, 620, 520, 104, '111', 'w12', { al: 'c', c: RS })); { const k = q('111', 'w15', .6) * (1 - sw); if (k > 0) cross(X(0)[0], y, 130, k); } if (sw > 0) { glow(X(0)[0], y, 110, 130, .7 * sw, '255,120,100'); } wr(A`يبقى عند الطرف إذا كان الخارجيّ أقوى`, 1850, 1035, 72, '111', 'w19', { c: OUT });
};
// ---- 112: the number inside knows what is at the end ----
const know = () => {
  page(0, G1); const t = B.T, X = 420, Y = 640, S = 165, k = t * 1.2, p = linT(at('112'), w('112', 4)); wr(M`\Pu{t_2}>\Te{t_1}`, 1850, 390, 150, '112', .02, { al: 'r' }); wr(A`العدد {y|1}`, 1850, 590, 130, '112', 'w7', {});
  const C = Array.from({ length: 91 }, (_, i) => { const [x, y] = h2(.75, 1.25, i / 90 * TAU); return [X + S * x, Y - S * y]; }); line(C, { c: HC, w: 10, p: cl(p * 1.2) }); peg(X, Y, 1.5); { const [x, y] = h2(.75, 1.25, k); arrow(X, Y, X + S * x, Y - S * y, { c: HC, w: 13, h: 38 }); } put(M`\Or{h}`, X + 30, Y - 235, 110, { al: 'c' });
  const e = fade('112', 'w10', .5); if (e > 0) { const x0 = 930, a = 220, y = 850; street(x0, a, 4, y, { s1: .36, s2: 1, r: 26, w: 36, up: 58, dn: 62, rh: 58, a: 1, p: e }); const x = x0 + .28 * a; glow(x, y, 80, 96, .85 * q('112', 'w14', .6), '255,120,100'); ring(x, y, 44 + 3 * Math.sin(t * 5), { c: RS, w: 8, p: q('112', 'w14', .6) }); arrow(700, 780, 890, 845, { c: K.y, w: 9, h: 28, p: q('112', 'w14', .7) }); }
  wr(A`عدد الداخل يخبرنا بالطرف!`, 1850, 1035, 100, '112', 'w10', { c: K.y });
};
// ---- 113: a prison without bars ----
const silent = () => {
  page(0, G1); const t = B.T, a = 330, x0 = 90, y = 820, n = 5, X = X5(x0, a); street(x0, a, n, y, { s1: .42, s2: 1, r: 40, w: 50, up: 92, dn: 98, roofs: 0 }); for (let j = 0; j < n; j++) { const s = pop('113', 'w7', .4 + j * .1); if (s > 0) mute(X(j)[1], y - 150, 1.15 * Math.min(1.06, s)); }
  const g = linT(w('113', 11), w('113', 21) + .3), h = Math.abs(Math.sin(t * 2.2)), u = g <= 0 ? 0 : g < 1 ? .62 * Math.abs(Math.sin(g * PI * 2.5)) : 0; const ex = lerp(X(0)[0], X(0)[1] - 90, u / .62 * .8); glow(X(0)[0], y, 120, 140, .7, '255,120,100'); electron(ex, y - 128 - 16 * h, 56, { look: [1, 0], scarf: -1 });
  const p = fade('113', 'w23', .5); if (p > 0) { const bx = 1090, by = 300, W = 620, H = 330; alpha(p, () => { rrect(bx, by, W, H, 10, '#18272f', { s: '#7d95a1', w: 12 }); for (let i = 1; i < 7; i++) { const x = bx + i * W / 7; line([[x, by + 8], [x, by + H - 8]], { c: '#7d95a1', w: 13, a: 1 - q('113', 'w24', .8, z => z) }); } }); electron(bx + W / 2, by + H - 96, 84, { look: [Math.sin(t * 1.2), 0], sad: 1, scarf: -1 }); for (const k of [-1, 1]) mute(bx + W / 2 + k * 215, by + H / 2, 1.5 * q('113', 'w28', .5)); }
  wr(A`سعات الثانية: صفر`, 620, 400, 100, '113', 'w9', { al: 'c', c: BB }); wr(A`محبوس بلا جدار`, 1400, 1035, 108, '113', 'w23', { al: 'c', c: K.y }); wr(A`كلّها صامتة`, 560, 1035, 100, '113', 'w7', { al: 'c', c: BB });
};
// ---- 114: how long is the tail? ----
const Fx = M`\Rd{\xi}=\frac{1}{\ln(\Pu{t_2}/\Te{t_1})}`;
const tail = () => {
  page(0, G1); const t = B.T, u = io(linT(w('114', 13), w('114', 17) + .3)), xi = lerp(1.5, 5.2, u), P = plotBox(200, 330, 900, 480, [0, 12], [0, 1.08]), p = q('114', 'w4', 1.4); P.frame({}); put(A`البيت {m|n}`, P.x(7.5), P.y0 + P.H + 84, 78, { al: 'c', c: K.s }); put(M`|a_n|`, P.x0 - 24, P.y0 + 66, 88, { al: 'r' }); for (const [v, m] of [[0, M`0`], [5, M`5`], [10, M`10`]]) put(m, P.x(v), P.y0 + P.H + 70, 60, { al: 'c', c: K.s }); 
  line(Array.from({ length: 90 }, (_, i) => { const x = i / 89 * 12; return [P.x(x), P.y(Math.exp(-x / xi))]; }), { c: RS, w: 5, a: .55, p }); for (let n = 0; n <= 12; n++) { const s = cl(p * 13 - n); if (s > 0) dot(P.x(n), P.y(Math.exp(-n / xi)), 13 * s, RS); }
  const v = q('114', 'w7', .8); if (v > 0) { const e = Math.exp(-1); line([[P.x0, P.y(e)], [P.x(xi), P.y(e)]], { c: K.y, w: 5, dash: [14, 12], p: v }); line([[P.x(xi), P.y(e)], [P.x(xi), P.y(0)]], { c: K.y, w: 5, dash: [14, 12], p: cl(v * 2 - 1) }); put(A`نحو الثلث`, P.x(xi) + 40, P.y(e) - 26, 78, { al: 'l', c: K.y, p: v }); put(M`\Rd{\xi}`, P.x(xi) + 40, P.y(0) - 24, 96, { al: 'c', p: v }); }
  wr(Fx, 1215, 500, 100, '114', .03, { al: 'l', d: 2 }); hang(Fx, 1215, 500, 100, [0, 0], A`طول الذيل بالبيوت`, '114', 'w2', { c: RS, dy: 96 }); const z = 1240; bridge(z, 780, z + 250, 780, lerp(.3, .82, u), IN, { w: 60, a: fade('114', 'w13') }); bridge(z + 310, 780, z + 560, 780, 1, OUT, { w: 60, a: fade('114', 'w13') }); wr(A`تقاربا فطال الذيل`, 1850, 900, 84, '114', 'w14', { c: K.y }); term(A`طول الاضمحلال`, A`decay length`, 1850, 1040, 96, '114', 'w21', { f2: 'w22' });
};
// ---- 115: the other end ----
const two = () => {
  page(0, G1); const t = B.T, a = 246, x0 = 98, y = 760, n = 7, X = X5(x0, a), m = q('115', 'w3', 1.2), r2 = .3, H = 300; street(x0, a, n, y, { s1: .42, s2: 1, r: 30, w: 42, up: 72, dn: 78, rh: 0, roofs: 0 }); for (let j = 0; j < n; j++) { const h = H * r2 ** j; if (h > 2) rrect(X(j)[0] - 30, y - 56 - h, 60, h, 5, RS); const g = H * r2 ** (n - 1 - j) * m; if (g > 2) rrect(X(j)[1] - 30, y - 56 - g, 60, g, 5, '#ffb35c'); }
  const v = q('115', 'w9', .8); if (v > 0) { const x = x0 + n * a / 2; line([[x, 340], [x, 900]], { c: '#8fd0ff', w: 10, a: .8, p: v }); line([[x + 16, 352], [x + 16, 888]], { c: '#d8f0ff', w: 3, a: .5, p: v }); } wr(A`حالة الطرف الأوّل`, 90, 350, 88, '115', .02, { al: 'l', c: RS }); wr(A`حالة الطرف الثاني`, 1850, 350, 88, '115', 'w5', { c: '#ffb35c' }); wr(A`على الذرّات الثانية`, 1850, 1000, 100, '115', 'w10', { c: BB }); wr(A`على الأولى`, 90, 1000, 100, '115', .1, { al: 'l', c: AA });
};
// ---- 116-117: the computer ----
const sim = () => {
  page(0, G1); const two = on('117', -.02), P = plotBox(210, 310, 1120, 560, [.4, 8.6], [0, .82]), E = SIM.end; P.frame({}); for (let i = 1; i <= 8; i++) num(String(i), P.x(i), P.y0 + P.H + 68, 60, { al: 'c', c: K.s }); put(A`رقم البيت`, P.x(4.5), P.y0 + P.H + 164, 76, { al: 'c', c: K.s }); for (const v of [.25, .5, .75]) { num(String(v), P.x0 - 20, P.y(v) + 20, 56, { al: 'r', c: K.s }); line([[P.x0, P.y(v)], [P.x0 + 14, P.y(v)]], { c: K.s, w: 4 }); }
  put(A`الاحتمال على الذرّات الأولى`, P.x(8.4), 410, 76, { c: K.s }); const c = ['w1', 'w5', 'w8']; if (two) for (let i = 0; i < 8; i++) { const s = i < 3 ? q('117', c[i], .7) : q('117', 'w8', .5 + i * .1), h = (P.y(0) - P.y(E[2 * i])) * s; rrect(P.x(i + 1) - 42, P.y(0) - h, 84, h, 4, RS); } if (two) for (let i = 0; i < 8; i++) { const s = pop('117', 'w11', .3 + i * .12); if (s > 0) { dot(P.x(i + 1), P.y(.75 * .25 ** i), 15 * Math.min(1.1, s), K.w); ring(P.x(i + 1), P.y(.75 * .25 ** i), 24 * Math.min(1.1, s), { c: K.w, w: 4 }); } }
  const N = [M`0.75`, M`0.19`, M`0.05`]; if (two) N.forEach((m, i) => put(m, P.x(i + 1) + 64, P.y([.75, .1875, .0469][i]) + (i ? -24 : 60), 84, { al: 'l', c: RS, p: q('117', c[i], .5) }));
  wr(A`{y|30} بيتًا`, 1850, 400, 108, '116', 'w4', {}); wr(M`\Te{t_1}=\tfrac12`, 1850, 560, 118, '116', 'w7', { al: 'r' }); wr(M`\Pu{t_2}=1`, 1850, 710, 118, '116', 'w8', { al: 'r' }); const l = fade('117', 'w9', .4); if (l > 0) { rrect(1772, 820, 60, 60, 4, RS, { a: l }); put(A`الحاسوب`, 1750, 872, 84, { c: RS, a: l }); } const l2 = fade('117', 'w11', .4); if (l2 > 0) { alpha(l2, () => { dot(1802, 962, 15, K.w); ring(1802, 962, 24, { c: K.w, w: 4 }); }); put(M`\tfrac34\,(\tfrac14)^{n-1}`, 1750, 985, 84, { al: 'r', a: l2 }); }
};
// ---- 118-119: the same chain made of atoms ----
const meier = () => {
  page(0, A`نريد: حالة الحافّة في المختبر`); const two = on('119', -.02), a = fade('118', 'w2', .6); card('meier', 1500, 440, 660, a, { rot: .012, sweep: q('118', 'w8', 1.2) }); src(M`\text{Meier, An, Gadway}`, 1500, 620, a, 46); src(M`\text{Nat. Commun. 7, 13986 (2016)}`, 1500, 684, a, 46); const b = fade('118', 'w14', .6), W = 1010; card('end', 590, 655, W, b, {}); wr(A`بقعة، فظلام، فبقعة`, 590, 318, 92, '118', 'w18', { al: 'c', c: K.y });
  if (on('1181', -.02) && !two) { const k = q('1181', 'w5', .5); rrect(372, 398, 152, 70, 16, 'rgba(255,210,74,.18)', { s: '#c98a00', w: 7, a: k }); wr(A`الموضع: زخم الذرّة`, 1850, 850, 96, '1181', 'w6', { c: K.y }); wr(A`والجسر: ضوء الليزر`, 1850, 990, 96, '1181', 'w10', { c: K.o }); }
  if (two) { wr(A`المضيئة: الذرّات الأولى`, 1850, 790, 80, '119', 'w1', { c: AA }); wr(A`المظلمة: الذرّات الصامتة`, 1850, 890, 80, '119', 'w5', { c: BB }); wr(M`\Gr{r}=0.45,\quad \Gr{r}^2\approx\tfrac15`, 1850, 1020, 98, '119', 'w9', { al: 'r' }); }
};
// ---- 120: how the minus sign was seen ----
const sign = () => {
  page(0, A`نريد: الإشارة السالبة في المختبر`); const t = B.T, a = fade('120', .02), sgn = on('120', 'w22') ? 1 : -1; card('sign', 1290, 610, 1050, fade('120', 'w16', .6), {}); src(M`\text{Meier, An, Gadway (2016)}`, 1290, 840, fade('120', 'w16', .6), 46); const x0 = 170, d = 330, y = 640; alpha(a, () => { bridge(x0, y, x0 + d, y, .5, K.s, { w: 40 }); for (const [i, x] of [[0, x0], [1, x0 + d]]) { atom(x, y, 48, 0); const f = q('120', i ? 'w11' : 'w10', .4); handOf(x, y - 170, 88 * f, i ? .8 * sgn : .8, K.w); } });
  const s1 = q('120', 'w16', .8), s2 = q('120', 'w22', .8); wr(A`تعاكسا: عند الطرف`, 335, 830, 92, '120', 'w16', { al: 'c', c: K.g }); wr(A`اتفقا: تنتشر!`, 335, 960, 92, '120', 'w22', { al: 'c', c: RS }); wr(A`البقعة الأولى والثانية`, 335, 370, 74, '120', 'w9', { al: 'c' });
};
// ---- 121-122: a question ----
const quiz = () => {
  page(0, A`سؤال`); const t = B.T, a = 400, x0 = 130, y = 700, X = X5(x0, a), an = on('122', -.02); street(x0, a, 4, y, { s1: .36, s2: 1.08, r: 42, w: 56, up: 100, dn: 106, rh: 96 }); wr(M`\Te{t_1}=1`, 130, 400, 124, '121', 'w4', { al: 'l' }); wr(M`\Pu{t_2}=3`, 620, 400, 124, '121', 'w6', { al: 'l' }); wr(A`كم الاحتمال في البيت الأوّل؟`, 1850, 400, 84, '121', 'w7', { c: K.y });
  const k = pop('121', 'w9', .5); rrect(x0 + 6, y - 108, a - 12, 222, 12, null, { s: K.y, w: 9, a: cl(k) }); if (an) { seq(150, 975, 108, [[M`\Gr{r}=\tfrac13`, q('122', 'w3', .6)], [M`\ \Rightarrow\ \Gr{r}^2=\tfrac19`, q('122', 'w5', .7)], [M`\ \Rightarrow\ 1-\Gr{r}^2=`, q('122', 'w7', .7)]]); put(M`\tfrac89`, 1720, 990, 200, { al: 'c', c: K.y, p: q('122', 'w1', .7) }); } else { const u = cl((t - at('121', 'e')) / 4); if (u > 0) arc(1720, 940, 76, PI / 2, PI / 2 - TAU * (1 - u), { c: K.y, w: 14 }); }
};
// ---- 123: his energy is exactly zero ----
const ask = () => { page(0, G1); const Y = gapBox(230, 300, 620, 640, [[0, 1, 0]], { mid: 1 }); put(M`E=0`, 900, 652, 140, { al: 'l', c: RS, p: q('123', 'w7', .5) }); wr(A`حالة الحافّة`, 1850, 420, 108, '123', 'w1', {}); tick(1330, 400, 80, q('123', 'w3', .5)); wr(A`في الوسط بالضبط!`, 1850, 800, 108, '123', 'w8', { c: RS }); wr(A`مصادفة؟`, 1850, 980, 140, '123', 'w10', { c: K.y }); };
export const s1b = [{ n: 'grow', from: '111', f: grow }, { n: 'know', from: '112', f: know }, { n: 'silent', from: '113', f: silent }, { n: 'tail', from: '114', f: tail }, { n: 'two', from: '115', f: two }, { n: 'sim', from: '116', f: sim }, { n: 'meier', from: '118', f: meier }, { n: 'sign', from: '120', f: sign }, { n: 'quiz', from: '121', f: quiz }, { n: 'ask', from: '123', f: ask }];
