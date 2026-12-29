// s0.js: lines 001-006: more flux quanta than electrons, the staircase with a new step at 15 tesla, the number one third against the theorem of Lecture 13, the assumption that we drop, the name, the five steps
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, cl, lerp, io, line, arrow, dot, ring, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { card } from 'card'; import { view, page, wr, pop, fade, road, cross, tick, linT, w, glow, src, SIM, INK, PANEL, PRIM, mid, blend, hs, el, zero, fq, busTop, row, crowd, coilUp, cf, drop, stairs, plot, EL, ZR, TH, FL, RIMS } from './kit.js';
const P0 = () => page(9, null);
// ---- 001: a sheet, few electrons, many flux quanta ----
const more = () => {
  P0(); const a = fade('001', -.03, .5), X = 500, Y = 560, f = linT(w('001', 24), w('001', 27)), e = fade('001', 'w29', .6); alpha(a, () => rrect(X - 390, Y - 290, 780, 580, 20, '#17384a', { s: RIMS, w: 6 })); for (let i = 0; i < 6; i++) for (let j = 0; j < 4; j++) { const k = i * 4 + j; fq(X - 325 + i * 130, Y - 217 + j * 145, 30, cl(f * 28 - k)); }
  for (let i = 0; i < 8; i++) { const c = [i % 4, i >> 2], x = X - 285 + c[0] * 190 + 30 * Math.sin(B.T * .8 + i * 2), y = Y - 145 + c[1] * 290 + 26 * Math.cos(B.T * .9 + i); el(x, y, 34, cl(a - .1) * (.35 + .65 * Math.max(e, 1 - f))); }
  num('1982', 1850, 250, 120, { al: 'r', c: K.w, a: fade('001', 0, .5) }); card('tsuT', 1500, 440, 660, fade('001', 'w8', .6), {}); src(M`\mathrm{D.\ C.\ Tsui,\ H.\ L.\ Stormer,\ A.\ C.\ Gossard}`, 1500, 660, fade('001', 'w8', .6), 42);
  wr(A`كمّات الفيض`, 1850, 790, 84, '001', 'w26', { c: FL }); wr(A`أكثر من`, 1420, 790, 76, '001', 'w28', {}); wr(A`الإلكترونات`, 1850, 920, 84, '001', 'w31', { c: EL }); wr(M`\mathrm{flux\ quanta>electrons}`, 1850, 1020, 56, '001', 'w28', { al: 'r', c: K.c }); wr(A`شريحة زرنيخيد الغاليوم`, X, 960, 66, '001', 'w15', { al: 'c', c: K.s });
};
// ---- 002: the staircase (a drawing), colder: a new step ----
const step = () => {
  P0(); const u = linT(w('002', 4), w('002', 9)), c = ss(0, 1, linT(w('002', 12), w('002', 18))), hit = fade('002', 'w19', .5); const F = plot(230, 230, 900, 640, 0, 17.5, 0, 3.6, { a: fade('002', -.03, .4), xt: [[0, '0'], [5, '5'], [10, '10'], [15, '15']], yt: [[1, '1'], [2, '2'], [3, '3']], f: (x, y) => { if (hit > 0) { rrect(x(13.2), y(3.28), x(16.8) - x(13.2), y(2.72) - y(3.28), 14, 'rgba(255,210,74,.30)', { a: hit }); } line(Array.from({ length: 260 }, (_, i) => { const b = .4 + 17 * i / 259; return [x(b), y(stairs(b, c))]; }), { c: K.c, w: 11, p: Math.max(.01, u) }); } });
  if (u > 0) { put(M`\rho_{xy}\;[h/e^{2}]`, 230, 200, 66, { al: 'l', c: K.s }); put(M`B\;[\mathrm{T}]`, 1130, 1010, 66, { al: 'r', c: K.s }); } put(A`رسم مبسّط`, 560, 1005, 52, { al: 'c', c: K.s, a: fade('002', 'w4', .5) });
  // thermometer
  const T = lerp(.62, .12, c); rrect(1760, 220, 60, 300, 30, '#0f2a36', { s: RIMS, w: 5 }); rrect(1776, 505 - 270 * T, 28, 270 * T, 14, blend('#ff6a5c', '#5cc8ea', c)); dot(1790, 530, 48, blend('#ff6a5c', '#5cc8ea', c)); wr(M`2\,\mathrm{K}`, 1720, 330, 84, '002', 'w1', { al: 'r' }); wr(M`<0.5\,\mathrm{K}`, 1720, 480, 84, '002', 'w14', { al: 'r', c: K.c });
  wr(A`هضبة جديدة`, 1850, 690, 92, '002', 'w19', { c: K.y }); wr(A`عند 15 تسلا`, 1850, 800, 78, '002', 'w22', {}); wr(M`\rho_{xy}=3\,\dfrac{h}{e^{2}}`, 1850, 960, 100, '002', 'w26', { al: 'r', c: K.y });
};
// ---- 003: one third, and the theorem ----
const third = () => {
  P0(); wr(M`\sigma_{xy}=\Y{\tfrac{1}{3}}\,\dfrac{e^{2}}{h}`, 1850, 350, 150, '003', 'w1', { al: 'r' }); const a = fade('003', 'w9', .5); alpha(a, () => { rrect(120, 220, 760, 560, 20, '#efe6d0', { s: '#b9a778', w: 6 }); put(A`المحاضرة 13`, 830, 310, 70, { c: '#6b5b34' }); put(M`\sigma_{xy}=C\,\dfrac{e^{2}}{h}`, 500, 520, 110, { al: 'c', c: INK }); put(M`C\in\mathbb{Z}`, 500, 690, 120, { al: 'c', c: '#0b5fa5' }); });
  wr(A`ثلث`, 1850, 660, 130, '003', 'w7', { c: K.y }); wr(A`العدد صحيح دائمًا`, 500, 925, 80, '003', 'w16', { al: 'c' }); wr(A`فهل أخطأ البرهان؟`, 1850, 900, 104, '003', 'w20', { c: K.r });
};
// ---- 004: the assumption: every electron alone; now they repel ----
const alone = () => {
  const t = B.T; P0(); const k = ss(0, 1, linT(w('004', 19), w('004', 20) + .4)), X = 520, Y = 570, a = fade('004', -.03, .5); alpha(a, () => rrect(X - 420, Y - 330, 840, 660, 24, '#17384a', { s: RIMS, w: 6 })); const Q = Array.from({ length: 9 }, (_, i) => [X - 260 + (i % 3) * 260, Y - 200 + (i / 3 | 0) * 200]).map(([x, y], i) => [x + lerp((hs(i) - .5) * 210, 8 * Math.sin(t * 2 + i), k), y + lerp((hs(i + 40) - .5) * 170, 8 * Math.cos(t * 2.3 + i), k)]);
  if (k > .3) Q.forEach((p, i) => Q.forEach((r, j) => { const d = Math.hypot(r[0] - p[0], r[1] - p[1]); if (i !== j && d < 300) { const s = 46 / d, e = (d / 2 - 4) / d; arrow(lerp(p[0], r[0], e), lerp(p[1], r[1], e), lerp(p[0], r[0], s), lerp(p[1], r[1], s), { c: K.r, w: 7, h: 24, p: 1 }); } })); Q.forEach(([x, y], i) => el(x, y, 40, a * (i === 4 ? 1 : lerp(on('004', 'w10') ? .16 : 1, 1, k))));
  wr(A`البرهان صحيح`, 1850, 270, 92, '004', 'w1', { c: K.g }); wr(A`وافتراضه: كلّ إلكترون وحده`, 1850, 430, 74, '004', 'w5', {}); const s = q('004', 'w16', .6); if (s > 0) line([[1860, 408], [1860 - 640 * s, 411]], { c: K.r, w: 9 }); wr(A`الإلكترونات تتنافر`, 1850, 680, 96, '004', 'w19', { c: K.r }); wr(M`\mathrm{repulsion}`, 1850, 780, 66, '004', 'w20', { al: 'r', c: K.c }); wr(A`ومنه تأتي هضبة الثلث`, 1850, 960, 84, '004', 'w22', { c: K.y });
};
// ---- 005: the name, the prize ----
const name = () => {
  P0(); wr(A`تأثير هول الكمّيّ الكسريّ`, 960, 330, 124, '005', 'w4', { al: 'c', c: K.y }); wr(M`\mathrm{Fractional\ quantum\ Hall\ effect}`, 960, 450, 82, '005', 'w4', { al: 'c', c: K.c }); const p = pop('005', 'w13', .5); if (p > 0) group(960, 690, p, () => { glow(0, 0, 330, 260, .4, '255,210,74'); poly([[-46, -190], [46, -190], [26, -90], [-26, -90]], '#2f6f8a'); dot(0, 0, 122, '#b8862c'); dot(0, 0, 108, '#e6b84a'); num('1998', 0, 26, 82, { al: 'c', c: '#5a3f0c' }); });
  [[A`تسوي`, M`\mathrm{D.\ C.\ Tsui}`, 1560, 'w10'], [A`شتورمر`, M`\mathrm{H.\ L.\ Stormer}`, 960, 'w11'], [A`لافلن`, M`\mathrm{R.\ B.\ Laughlin}`, 360, 'w12']].forEach(([m, e, x, c], i) => { const y = i === 1 ? 960 : 730; wr(m, x, y, 92, '005', c, { al: 'c' }); wr(e, x, y + 80, 60, '005', c, { al: 'c', c: K.s }); });
};
// ---- 006: the five steps ----
const path = () => { page(9, null); road('006', A`الطريق خمس خطوات`, ['w6', 'w16', 'w22', 'w31', 'w37'], [
  () => { group(0, 0, .30, () => busTop(0, 0, 690, [1, 4, 5], { n: 7 })); }, () => { dot(0, 0, 66, '#1f6f90'); [0, 1, 2].forEach(i => zero(20 * Math.cos(i * TAU / 3 + B.T), 20 * Math.sin(i * TAU / 3 + B.T), 13)); }, () => coilUp(0, 40, .5, .5 + .5 * Math.sin(B.T)), () => { [-60, -10, 45].forEach((x, i) => drop(x, -20 + ((B.T * 90 + i * 37) % 80) - 30, 15, '#5cc8ea')); line([[-92, 62], [92, 62]], { c: '#7a5334', w: 12 }); }, () => cf(0, 0, 30)],
  [A`أماكن الإلكترونات`, A`دالّة لافلن`, A`ثلث شحنة`, A`القياس`, A`الكسور الأخرى`]); };
export const s0 = [{ n: 'more', from: '001', f: more }, { n: 'step', from: '002', f: step }, { n: 'third', from: '003', f: third }, { n: 'alone', from: '004', f: alone }, { n: 'name', from: '005', f: name }, { n: 'path', from: '006', f: path }];
