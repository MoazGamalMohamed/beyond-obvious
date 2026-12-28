// s1.js: lines 101-123, step 1: who lives at the end? an easy chain, two hands that cancel, a geometric sequence, silent atoms, the tail, the computer, Illinois, a question
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip, wd, rng } from 'board';
import { page, wr, pop, fade, term, tick, cross, hang, atom, bridge, street, wall, roof, clock, twoArrows, hl, peg, rope, plotBox, card, electron, glow, TM, IN, OUT, HC, AA, BB, WOOD, RS, gapBox, handOf, mute, bars, scissors, linT, w, seq, src } from './kit.js';
export const G1 = A`نريد: الحالة التي عند الطرف`;
const FL = j => j % 2 ? '#1d3641' : '#1a303a', X5 = (x0, a) => j => [x0 + (j + .28) * a, x0 + (j + .72) * a];
const arcs = (x0, x1, y, h, c, p) => line(Array.from({ length: 25 }, (_, i) => { const u = i / 24; return [lerp(x0, x1, u), y - h * 4 * u * (1 - u)]; }), { c, w: 9, p });
// ---- 101: what we look for ----
const want = () => {
  page(0, G1); const t = B.T, a = 300, x0 = 110, y = 660; street(x0, a, 6, y, { s1: .32, s2: 1.05, r: 36, w: 46, up: 82, dn: 88, rh: 84, p: 1 }); const X = X5(x0, a)(0)[0], k = pop('101', 'w8', .5); glow(X, y, 120, 150, .8 * k, '255,120,100'); ring(X, y, (62 + 4 * Math.sin(t * 5)) * k, { c: RS, w: 9 }); put(M`?`, X, y - 230, 170 * Math.max(.01, k), { al: 'c', c: RS });
  wr(A`ما الحالة عند الطرف؟`, 1850, 340, 124, '101', 'w8', { c: K.y }); wr(A`نكتبها بأيدينا`, 1850, 940, 104, '101', 'w12', {});
};
// ---- 102: cut the weak bridge: everybody has a partner behind the wall, except the first ----
const cut = () => {
  page(0, G1); const t = B.T, a = 340, x0 = 110, n = 5, y = 660, c = linT(w('102', 9), w('102', 11) + .5), X = X5(x0, a); street(x0, a, n, y, { s1: .32 * (1 - io(cl(c * 2 - .7))), s2: 1.05, r: 40, w: 50, up: 96, dn: 100, rh: 92 });
  for (let j = 0; j < n; j++) { const u = cl(c * 1.6 - j * .12), m = x0 + (j + .5) * a; if (u > 0 && u < 1) scissors(m, y - 34 + 60 * u, .62, 1 - Math.abs(2 * u - 1) * .9 + .1, PI); } for (let j = 0; j < n - 1; j++) { const p = linT(w('102', 15) + j * .22, w('102', 17) + j * .22); if (p > 0) arcs(X(j)[1], X(j + 1)[0], y - 46, 84, OUT, p); }
  const k = pop('102', 'w20', .5); if (k > 0) { glow(X(0)[0], y, 120, 150, .85 * k, '255,120,100'); ring(X(0)[0], y, (66 + 4 * Math.sin(t * 5)) * k, { c: RS, w: 9 }); } wr(A`التوأم الذي عدده {y|1}`, 1850, 310, 108, '102', 'w5', {}); wr(A`نقطع الجسر الضعيف`, 1850, 920, 96, '102', 'w9', { c: IN }); wr(A`لكلّ ذرّة شريك`, 1240, 920, 96, '102', 'w15', { c: OUT }); wr(A`إلّا الأولى!`, 440, 920, 104, '102', 'w20', { c: RS });
};
// ---- 103: his energy ----
const alone = () => {
  page(0, G1); const t = B.T, a = 300, x0 = 90, y = 700, X = X5(x0, a); street(x0, a, 3, y, { s1: 0, s2: 1.05, r: 38, w: 50, up: 96, dn: 100, rh: 92 }); const x = X(0)[0], h = 1 - Math.abs(2 * ((t * .8) % 1) - 1); glow(x, y, 130, 160, .8, '255,120,100'); electron(x, y - 112 - 10 * h * fade('103', 'w5'), 52, { look: [Math.sin(t * 1.4), .1], scarf: -1 }); cross(X(0)[0] + 80, y, 58, q('103', 'w3', .5));
  const Y = gapBox(1330, 330, 440, 560, [[0, q('103', 'w10', .9), 0]], { a: fade('103', 'w5'), mid: 1 }), v = q('103', 'w13', .6); put(M`E=0`, 1306, 646, 104, { al: 'r', c: RS, p: q('103', 'w11', .5) }); for (const s of [-1, 1]) { arrow(1700, 610 + s * 14, 1700, 610 + s * 118, { c: K.w, w: 8, h: 24, p: v }); arrow(1700, 610 + s * 90, 1700, 610 + s * 14, { c: K.w, w: 8, h: 24, p: v }); } put(A`الفجوة`, 1550, 985, 84, { al: 'c', c: K.s, a: fade('103', 'w5') });
  term(A`حالة الحافّة`, A`edge state`, 1040, 340, 112, '103', 'w20', { id2: '9103', f2: 0 });
};
// ---- 104: we have cheated ----
const cheat = () => {
  page(0, G1); const t = B.T, a = 520, x0 = 90, y = 660, X = X5(x0, a), b = io(linT(w('104', 7), w('104', 8) + .4)); street(x0, a, 3, y, { s1: .34 * b, s2: 1.05, r: 52, w: 58, up: 110, dn: 116, rh: 104, s: 1 }); const k = pop('104', 'w3', .4), x = X(0)[0], go = linT(w('104', 11), at('104', 'e')), u = .5 - .5 * Math.cos(go * TAU * 1.5); if (k > 0) group(1560, 330, Math.min(k, 1.1), () => { B.g.rotate(-.1); rrect(-170, -86, 340, 150, 16, null, { s: K.r, w: 10 }); put(A`غشّ!`, 0, 26, 130, { al: 'c', c: K.r }); });
  wr(A`نعيد الجسر ضعيفًا`, 1850, 930, 100, '104', 'w7', { c: IN }); glow(x, y, 140, 170, .6, '255,120,100'); electron(x + 110 * u, y - 130 - 20 * Math.sin(PI * u), 58, { look: [1, .2], scarf: -1 }); wr(A`هل يبقى عند الطرف؟`, 700, 930, 96, '104', 'w10', { c: RS });
};
// ---- 105-106: standing on the second atom ----
const F = M`E\,\Pk{b_n}=-\bigl(\Te{t_1}\,a_n+\Pu{t_2}\,a_{n+1}\bigr)`, Fz = M`0=\Te{t_1}\,a_n+\Pu{t_2}\,a_{n+1}`;
const lineTwo = () => {
  page(0, G1); const t = B.T, z = on('106', -.02), y = 560, W = [70, 960, 1850], x1 = 270, x2 = 740, x3 = 1200, x4 = 1650, one = io(linT(w('105', 15), w('105', 20) + .2)), two = io(linT(w('105', 21), w('105', 27) + .2)), can = z ? io(linT(w('106', 14), w('106', 16) + .3)) : 0;
  for (const j of [0, 1]) rrect(W[j], y - 118, 890, 226, 0, FL(j), { a: .85 }); bridge(x1, y, x2, y, .36, IN, { w: 60 }); bridge(x3, y, x4, y, .36, IN, { w: 60, a: .5 }); bridge(x2, y, x3, y, 1, OUT, { w: 60 }); for (const x of W) { wall(x, y - 118, y - 34, { w: 24 }); wall(x, y + 34, y + 108, { w: 24 }); } atom(x1, y, 50, 0); atom(x3, y, 50, 0); atom(x4, y, 50, 1, { a: .5 }); atom(x2, y, 50, 1); ring(x2, y, 72 + 3 * Math.sin(t * 4), { c: K.y, w: 7, p: q('105', 'w4', .6) });
  put(M`a_n`, x1, y + 168, 92, { al: 'c', p: q('105', 'w16', .4) }); put(M`\Pk{b_n}`, x2, y + 168, 92, { al: 'c', p: q('105', 'w4', .4) }); put(M`a_{n+1}`, x3, y + 168, 92, { al: 'c', p: q('105', 'w22', .4) }); const f = z ? 1 - .0 * can : 1, H = 86, v = z ? 1 : 0; handOf(x1, y - 210, H, .9, K.w); handOf(x3, y - 210, H, -.40, K.w);
  if (one > 0) arrow(lerp(x1, x2 - 40, one), y - 170, lerp(x1, x2 - 40, one), y - 170 - 96 * (1 - can), { c: IN, w: 15 * (1 - .8 * can), h: 42 * (1 - can) + .1, a: 1 - can }); if (two > 0) arrow(lerp(x3, x2 + 40, two), y - 266, lerp(x3, x2 + 40, two), y - 266 + 96 * (1 - can), { c: OUT, w: 15 * (1 - .8 * can), h: 42 * (1 - can) + .1, a: 1 - can }); if (can > .6) mute(x2, y - 215, 1.5 * back(cl(can * 2.5 - 1.5)), 1);
  const X = 180, Y = z ? 890 : 875; if (!z) { wr(F, X, Y, 128, '105', 'w11', { al: 'l', d: 3.2 }); hang(F, X, Y, 128, [1, 2], A`سعة الثانية`, '105', 'w12', { c: BB, dy: 66 }); hang(F, X, Y, 128, [8, 9], A`سعة الأولى`, '105', 'w15', { c: K.w, dy: 128 }); hang(F, X, Y, 128, IN, A`الداخليّ`, '105', 'w19', { c: IN, dy: 66 }); hang(F, X, Y, 128, OUT, A`الخارجيّ`, '105', 'w26', { c: OUT, dy: 66 }); hang(F, X, Y, 128, [13, 16], A`في البيت التالي`, '105', 'w22', { c: K.w, dy: 128 }); hang(F, X, Y, 128, [0, 0], A`الطاقة`, '105', 'w30', { dy: 128 }); }
  else { const s = io(linT(at('106'), w('106', 5) + .2)); put(F, X, Y, 128, { al: 'l', a: 1 - s }); put(Fz, X, Y, 132, { al: 'l', a: s }); wr(A`سعتان متعاكستان`, 1850, Y, 96, '106', 'w12', { c: K.y }); wr(A`المجموع صفر`, 740, 1035, 92, '106', 'w10', { al: 'c' }); }
};
// ---- 107: headphones that make silence ----
const noise = () => {
  page(0, G1); const t = B.T, p1 = linT(w('107', 5) - .1, w('107', 6) + .2), p2 = linT(w('107', 7) - .1, w('107', 7) + .7), m = io(linT(w('107', 8) - .15, w('107', 8) + .7)), f = u => Math.sin(u * .021 - t * 5) * (1 + .3 * Math.sin(u * .008 + 1)), W = (y, s, c, p, a) => p > 0 && line(Array.from({ length: 160 }, (_, i) => { const u = i / 159 * 820; return [90 + u, y + s * 72 * f(u)]; }), { c, w: 10, p, a });
  W(lerp(420, 600, m), 1, K.o, p1, 1 - m); W(lerp(780, 600, m), -1, K.c, p2, 1 - m); if (m > 0) line([[90, 600], [910, 600]], { c: K.w, w: 10, a: m }); put(M`+`, 500, 632, 110, { al: 'c', c: K.w, a: p2 * (1 - m) }); if (m > .5) mute(500, 470, 2.1 * back(cl(m * 2 - 1)));
  const hx = 1440, hy = 560; arc(hx, hy - 20, 190, PI, 0, { c: '#39505c', w: 34 }); arc(hx, hy - 20, 190, PI, 0, { c: '#7d95a1', w: 10 }); electron(hx, hy, 150, { look: [0, m > .5 ? .5 : -.1], scarf: null }); for (const k of [-1, 1]) { rrect(hx + k * 184 - 42, hy - 96, 84, 190, 38, '#2b3f4a', { s: '#7d95a1', w: 7 }); rrect(hx + k * 150 - 18, hy - 78, 36, 154, 16, '#d8563f'); }
  wr(A`صمت!`, 1440, 330, 128, '107', 'w8', { al: 'c', c: K.y }); term(A`التداخل الهدّام`, A`destructive interference`, 1850, 960, 104, '107', 'w11', { id2: '9107', f2: 0 });
};
// ---- 108: from one house to the next ----
const Fa = M`a_{n+1}=-\frac{\Te{t_1}}{\Pu{t_2}}\,a_n`, Fr = M`a_{n+1}=-\Gr{r}\,a_n`, Rr = M`\Gr{r}=\frac{\Te{t_1}}{\Pu{t_2}}`;
const ratioP = () => {
  page(0, G1); const s = io(linT(w('108', 2), w('108', 4) + .2)); put(Fz, 150, 400, 118, { al: 'l', a: 1 - .55 * s }); wr(Fa, 110, 660, 140, '108', 'w5', { al: 'l', d: 2.6 }); hang(Fa, 110, 660, 140, [0, 3], A`البيت التالي`, '108', 'w6', { up: 1, dy: 84 }); hang(Fa, 110, 660, 140, [10, 11], A`هذا البيت`, '108', 'w10', { dy: 104 }); hang(Fa, 110, 660, 140, [5, 5], A`انقلاب`, '108', 'w16', { c: K.r, up: 1, dy: 110 });
  const b = q('108', 'w14', .9); wr(Rr, 1270, 660, 146, '108', 'w14', { al: 'l' }); put(A`نسبة الجسرين`, 1850, 890, 100, { c: K.g, p: b }); if (b > 0) { bridge(1250, 985, 1500, 985, .36, IN, { w: 56, p: b }); bridge(1560, 985, 1810, 985, 1, OUT, { w: 56, p: b }); }
};
// ---- 109: every house repeats what the one before it did ----
const geom = () => {
  page(0, G1); const t = B.T, a = 330, x0 = 90, y = 755, n = 5, r = .62, p = linT(w('109', 6), w('109', 11) + .4) * n; put(Fr, 960, 330, 138, { al: 'c' }); street(x0, a, n, y, { s1: .4, s2: 1, r: 36, w: 48, up: 86, dn: 92, rh: 86 });
  const T = [M`1`, M`-\Gr{r}`, M`\Gr{r}^2`, M`-\Gr{r}^3`, M`\Gr{r}^4`]; for (let j = 0; j < n; j++) { const s = back(cl(p - j + .35)), x = X5(x0, a)(j)[0]; if (s <= 0) continue; handOf(x, 478, 78 * Math.min(1.05, s), (j % 2 ? -1 : 1) * r ** j, K.w); put(T[j], x, 968, 104, { al: 'c', p: cl(s) }); if (j > 0) { const v = cl(p - j - .05); arrow(x - a + 100, 478, x - 100, 478, { c: K.g, w: 8, h: 26, p: v }); put(M`\times(-\Gr{r})`, x - a / 2, 446, 60, { al: 'c', p: v }); } } wr(A`المتتالية الهندسيّة`, 1850, 1045, 92, '109', 'w13', { c: K.y });
};
// ---- 110: one half ----
const half = () => {
  page(0, G1); const t = B.T, a = 330, x0 = 90, y = 900, n = 5, X = X5(x0, a), c = ['w4', 'w6', 'w9', 'w11'], T = [M`1`, M`-\tfrac12`, M`\tfrac14`, M`-\tfrac18`]; put(M`\Gr{r}=\tfrac12`, 1850, 330, 128, { al: 'r', p: q('110', 'w3', .6) }); street(x0, a, n, y, { s1: .5, s2: 1, r: 34, w: 46, up: 78, dn: 84, rh: 0, roofs: 0 });
  const h = q('110', 'w13', 1.2); for (let j = 0; j < 4; j++) { const s = pop('110', c[j], .4), x = X(j)[0]; if (s <= 0) continue; handOf(x, 420, 84 * Math.min(1.05, s), (j % 2 ? -1 : 1) * .5 ** j, K.w, { a: 1 - .0 * h }); put(T[j], x + 156, 452, 92, { al: 'c', p: cl(s) }); if (h > 0) rrect(x - 40, y - 60 - 240 * .25 ** j * h, 80, 240 * .25 ** j * h, 6, RS); }
  wr(A`الاحتمال {m|=a_n^2}`, 1850, 700, 96, '110', 'w13', { c: RS }); const v = q('110', 'w16', .8); if (v > 0) { rrect(x0 + 6, y - 340, a - 12, 432, 14, null, { s: K.y, w: 7, a: v }); put(M`\tfrac34`, X(0)[1] + 6, y - 150, 170, { al: 'c', c: K.y, p: v }); }
};
export const s1a = [{ n: 'want', from: '101', f: want }, { n: 'cut', from: '102', f: cut }, { n: 'alone', from: '103', f: alone }, { n: 'cheat', from: '104', f: cheat }, { n: 'lineTwo', from: '105', f: lineTwo }, { n: 'noise', from: '107', f: noise }, { n: 'ratio', from: '108', f: ratioP }, { n: 'geom', from: '109', f: geom }, { n: 'half', from: '110', f: half }];
