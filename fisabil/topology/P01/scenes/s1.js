// s1.js: lines 101-118, problem 1: four winding numbers by eye, and the computer that sees only three points
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip } from 'board';
import { pg, wr, pop, fade, term, tick, cross, hang, pole, plane, think, screen, answer, row, curl, plotBox, wagon, wheel, linT, w } from './kit.js';
const G1 = A`نريد: عدد اللفّات لكلّ منحنى، بالعين`;
const Z = [a => [3 * Math.cos(2 * a), -3 * Math.sin(2 * a)], a => [2 + Math.cos(3 * a), Math.sin(3 * a)], a => { const r = 2 + Math.cos(5 * a); return [r * Math.cos(a), r * Math.sin(a)]; }, a => [Math.cos(a), 2 * Math.sin(a)]];
const draw = (f, X, Y, s, o = {}) => line(Array.from({ length: 361 }, (_, i) => { const p = f(i / 360 * TAU); return [X + p[0] * s, Y - p[1] * s]; }), { c: K.c, w: 6, ...o });
const hand = (f, a, X, Y, s, o = {}) => { const p = f(a); arrow(X, Y, X + p[0] * s, Y - p[1] * s, { c: K.w, w: 7, h: 26, ...o }); dot(X + p[0] * s, Y - p[1] * s, o.r ?? 13, K.y); };
// ---- 101-103: the four curves ----
const FO = [M`3\,\ee^{-2\ii t}`, M`2+\ee^{3\ii t}`, M`(2+\cos5t)\,\ee^{\ii t}`, M`\cos t+2\ii\sin t`], SC = [55, 62, 55, 84], CX = [1642, 1188, 732, 278], OX = [0, -124, 0, 0];
const ask = () => {
  pg(on('102', -.02) && !on('103', -.02) ? 0 : 1, 1, G1); const t = B.T, Y = 440;
  for (let i = 0; i < 4; i++) { const f = ss(0, .5, t - w('101', 3) - i * .45); if (f <= 0) continue; const X = CX[i], x0 = X + OX[i]; alpha(f, () => { rrect(X - 212, Y - 205, 424, 410, 16, '#13232b', { s: K.d, w: 3 }); line([[X - 190, Y], [X + 190, Y]], { c: K.d, w: 2.5 }); line([[x0, Y - 188], [x0, Y + 188]], { c: K.d, w: 2.5 }); }); draw(Z[i], x0, Y, SC[i], { p: lin(0, 1.6, t - w('101', 3) - i * .45) }); pole(x0, Y, 1); put(FO[i], X, Y + 285, i === 2 ? 62 : 70, { al: 'c', c: K.c, p: lin(.5, 1.4, t - w('101', 3) - i * .45) });
    if (on('102', 'w9')) { const a = TAU * ((t - w('102', 9)) * .16 % 1); alpha(fade('102', 'w9'), () => hand(Z[i], a, x0, Y, SC[i], { w: 6, h: 20, r: 11 })); } }
  const h = fade('102', 'w1') * (1 - fade('103', -.05)); alpha(h, () => { curl(1500, 905, 84, .3, .3 + 4.9 * q('102', 'w13', .8), { c: K.y, w: 11, h: 38 }); num('+1', 1500, 936, 82, { al: 'c', c: K.y, a: fade('102', 'w16') }); wr(A`عكس عقارب الساعة`, 1350, 930, 80, '102', 'w13', { c: K.y }); curl(700, 905, 84, 2.8, 2.8 - 4.9 * q('102', 'w18', .8), { c: K.r, w: 11, h: 38 }); num('-1', 700, 936, 82, { al: 'c', c: K.r, a: fade('102', 'w19') }); wr(A`ومعها`, 550, 930, 80, '102', 'w18', { c: K.r }); });
  if (on('103', -.02)) { for (let i = 0; i < 4; i++) wr(M`\Y{W}=\,?`, CX[i], 860, 88, '103', 'w' + (2 + (i >> 1)), { al: 'c' }); think('103', 170, 985); }
};
// ---- 104-105: three times e^{-2it} ----
const first = () => {
  pg(2, 1, A`نريد: عدد لفّات الأوّل`); const t = B.T, X = 450, Y = 620, s = 98, u = io(linT(w('104', 6), w('104', 14) + .5)), a = TAU * u; line([[X - 350, Y], [X + 350, Y]], { c: K.d, w: 2.5 }); line([[X, Y - 350], [X, Y + 350]], { c: K.d, w: 2.5 }); draw(Z[0], X, Y, s, { p: 1, a: .4 });
  if (u > 0) line(Array.from({ length: 200 }, (_, i) => { const b = a * i / 199, r = 70 + 34 * b / TAU; return [X + r * Math.cos(2 * b), Y + r * Math.sin(2 * b)]; }), { c: K.r, w: 7 }); hand(Z[0], a, X, Y, s, { c: on('105', 'w3') ? K.y : K.w }); pole(X, Y, 1.4);
  put(M`z=\Y{3}\,\ee^{\Rd{-2\ii t}}`, 1010, 330, 124, { p: q('104', -.03, .8) }); row(490, M`\varphi=\Rd{-2t}`, A`زاوية السهم`, '104', 'w2', { x: 1010 }); row(610, M`t:\;0\to2\pi`, A`دورة لـ{m|t}`, '104', 'w6', { x: 1010 }); row(730, M`\varphi:\;0\to\Rd{-4\pi}`, A`دورتان للخلف`, '104', 'w10', { x: 1010, z: 84, tz: 72 }); answer(M`W=\tfrac{-4\pi}{2\pi}=-2`, 1010, 880, 104, '104', 'w15', { u: .5 });
  hang(M`z=\Y{3}\,\ee^{\Rd{-2\ii t}}`, 1010, 330, 124, K.y, A`طول السهم: لا يغيّر الزاوية`, '105', 'w3', { dx: 330, dy: 0, z: 1 }); wr(A`الثلاثة طول السهم، والطول لا يغيّر الزاوية`, 1850, 1030, 78, '105', 'w6', { c: K.y });
};
// ---- 106-107: a circle that does not go round the zero ----
const second = () => {
  pg(2, 1, A`نريد: عدد لفّات الثاني`); const t = B.T, X = 210, Y = 600, s = 205, C = X + 2 * s, a = TAU * (((t - w('106', 9)) * .11) % 1 + 1) * +on('106', 'w9'); line([[X - 110, Y], [X + 720, Y]], { c: K.d, w: 2.5 }); line([[X, Y - 330], [X, Y + 330]], { c: K.d, w: 2.5 }); draw(Z[1], X, Y, s, { p: q('106', 'w1', 1.4) });
  const c = fade('106', 'w4'); dot(C, Y, 12 * c, K.o); put(M`\Or{2}`, C, Y + 78, 84, { al: 'c', p: q('106', 'w5', .4) }); line([[C, Y], [C + s * Math.cos(-.7), Y - s * Math.sin(-.7)]], { c: K.g, w: 5, p: q('106', 'w6', .5) }); put(M`\Gr{1}`, C + 116, Y + 58, 70, { p: q('106', 'w8', .4) });
  const v = fade('107', 'w7'), h = s * 1.98; if (v > 0) alpha(v, () => { for (const k of [-1, 1]) line([[X, Y], [X + 620 * Math.cos(PI / 6), Y - k * 620 * Math.sin(PI / 6)]], { c: K.y, w: 4, dash: [14, 12], a: .8 }); arc(X, Y, 150, -PI / 6, PI / 6, { c: K.y, w: 5 }); }); if (on('106', 'w9')) hand(Z[1], a, X, Y, s, {}); pole(X, Y, 1.6);
  const m = M`z=\Or{2}+\Gr{1}\cdot\ee^{\Cy{3\ii t}}`; put(m, 1060, 330, 118, { p: q('106', -.03, .8) }); wr(A`المركز عند {o|2}`, 1850, 480, 84, '106', 'w3', { c: K.o }); wr(A`نصف القطر {g|1}`, 1850, 600, 84, '106', 'w6', { c: K.g }); wr(A`ثلاث دورات حول المركز`, 1850, 720, 84, '106', 'w10', { c: K.c });
  wr(A`والعمود خارج الدائرة: السهم يتأرجح ويعود`, 1850, 880, 80, '107', 'w5', { c: K.y }); answer(M`W=0`, 1850, 1020, 118, '107', 'w14', { al: 'r' });
};
// ---- 108-109: the flower ----
const third = () => {
  pg(2, 1, A`نريد: عدد لفّات الثالث`); const t = B.T, X = 430, Y = 610, s = 112, T = t - at('108'), a = TAU * ((T * .075) % 1), c = Z[2](a), r = Math.hypot(...c); line([[X - 370, Y], [X + 370, Y]], { c: K.d, w: 2.5 }); line([[X, Y - 370], [X, Y + 370]], { c: K.d, w: 2.5 }); draw(Z[2], X, Y, s, { p: q('108', 'w1', 1.8) }); if (on('108', 'w16')) for (const k of [1, 3]) ring(X, Y, k * s, { c: K.o, w: 3, dash: [10, 12], a: .8 }); hand(Z[2], a, X, Y, s, { c: K.o }); if (on('109', 'w1')) { ring(X, Y, 62, { c: K.c, w: 4, a: .5 }); dot(X + 62 * Math.cos(a), Y - 62 * Math.sin(a), 11, K.c); } pole(X, Y, 1.5);
  const m = M`z=\Or{(2+\cos5t)}\,\Cy{\ee^{\ii t}}`; put(m, 900, 350, 112, { p: q('108', -.03, 1) }); hang(m, 900, 350, 112, K.o, A`يمدّ السهم ويقصّره`, '108', 'w6', { dy: 92, z: 74, dx: -60, c: K.o }); wr(M`1\,\le\,\Or{2+\cos5t}\,\le\,3`, 900, 660, 100, '108', 'w9'); wr(A`موجب دائمًا`, 1850, 780, 84, '108', 'w14', { c: K.o }); hang(m, 900, 350, 112, K.c, A`يديره مرّة`, '109', 'w7', { dy: 92, z: 74, c: K.c });
  answer(M`W=1`, 1850, 960, 128, '109', 'w13', { al: 'r' });
};
// ---- 110-111: the stretched circle ----
const fourth = () => {
  pg(2, 1, A`نريد: عدد لفّات الرابع`); const t = B.T, X = 430, Y = 620, s = 168, b = lerp(2, 1, io(linT(w('110', 10), w('110', 18) + .4))), E = a => [Math.cos(a), b * Math.sin(a)], a = TAU * (((t - at('110')) * .10) % 1); line([[X - 340, Y], [X + 340, Y]], { c: K.d, w: 2.5 }); line([[X, Y - 385], [X, Y + 385]], { c: K.d, w: 2.5 }); draw(Z[3], X, Y, s, { p: q('110', 'w1', 1.4), a: b < 1.98 ? .28 : 1 }); if (b < 1.98) draw(E, X, Y, s);
  const f = fade('111', 'w4'); if (f > 0) alpha(f, () => { dot(X, Y, s, K.r, { a: .16 }); ring(X, Y, s, { c: K.r, w: 4, dash: [12, 12] }); }); hand(E, a, X, Y, s, {}); pole(X, Y, 1.5);
  const m = M`z=\cos t+\Or{b}\,\ii\sin t`; put(m, 960, 340, 110, { p: q('110', -.03, .9) }); const x0 = 1010, x1 = 1660, y = 500, k = fade('110', 'w9'); if (k > 0) alpha(k, () => { line([[x0, y], [x1, y]], { c: K.s, w: 6 }); [[1, x0], [2, x1]].forEach(([v, x]) => { line([[x, y - 14], [x, y + 14]], { c: K.s, w: 5 }); num(v, x, y + 72, 62, { al: 'c', c: K.s }); }); dot(lerp(x0, x1, b - 1), y, 20, K.o); put(M`\Or{b}`, 1740, y + 24, 92, {}); });
  wr(M`|z|^2=\cos^2t+\Or{b^2}\sin^2t`, 900, 700, 73, '111', 'w4', { d: 1 }); wr(M`\phantom{|z|^2}=1+(\Or{b^2}-1)\sin^2t\,\ge\,1`, 900, 820, 73, '111', 'w6', { d: 1 }); wr(A`لا يلمس الصفر`, 1850, 960, 84, '111', 'w10', { c: K.r }); answer(M`W=1`, 900, 970, 122, '111', 'w17');
};
// ---- 112-115: the computer sees three points ----
const PT = [0, TAU / 3, 2 * TAU / 3].map(v => 2 * v), CC = [430, 640, 285];
const trap = () => {
  pg(3, 1, A`نشكّ: ماذا يعطينا الحاسوب؟`); const t = B.T, [X, Y, R] = CC, P = a => [X + R * Math.cos(a), Y - R * Math.sin(a)], two = on('114', -.03); line([[X - 350, Y], [X + 350, Y]], { c: K.d, w: 2.5 }); line([[X, Y - 350], [X, Y + 350]], { c: K.d, w: 2.5 }); ring(X, Y, R, { c: K.c, w: 6, a: two ? .35 : lerp(1, .35, fade('112', 'w9')), p: q('112', 'w5', 1.4), a0: 0 });
  if (two) { const g = io(linT(w('114', 4), w('114', 8))); if (g > .02) curl(X, Y, R - 62, 0, PT[1] * g, { c: K.y, w: 12, h: 40 }); const h = io(linT(w('115', 2), w('115', 8))); if (h > .02) curl(X, Y, R + 48, 0, -TAU / 3 * h, { c: K.r, w: 12, h: 40 }); const a = on('115', 'w9') ? Math.min(3, Math.floor((t - w('115', 9)) / .45) + 1) : 0; for (let k = 1; k < a; k++) curl(X, Y, R + 48, -k * TAU / 3 - .12, -(k + 1) * TAU / 3, { c: K.r, w: 12, h: 40 }); }
  PT.forEach((a, i) => { const p = P(a), s = back(lin(0, .4, t - w('112', 9) - i * .3)); if (s > 0) { line([[X, Y], p], { c: K.w, w: 5, a: .7 * s }); dot(p[0], p[1], 25 * s, K.w); num(i + 1, p[0], p[1] + 17, 48 * s, { al: 'c', c: K.k }); } }); pole(X, Y, 1.4);
  if (!two) { wr(M`z=\ee^{2\ii t}`, 960, 330, 112, '112', 'w5', { c: K.c }); wr(A`يلفّ مرّتين`, 1850, 330, 92, '112', 'w6', { c: K.c }); wr(A`ثلاث نقاط فقط`, 1850, 470, 92, '112', 'w9'); const s = pop('112', 'w3', .5); if (s > 0) group(1380, 740, s, () => screen(0, 0, 620, 300, () => { put(M`\Rd{W=-1}`, 0, 52, 150, { al: 'c', p: q('113', 'w2', .7) }); if (!on('113', 'w2')) for (let k = 0; k < 3; k++) dot(-50 + k * 50, 0, 12, K.g, { a: .3 + .7 * ((Math.floor(t * 4) % 3) === k) }); })); }
  else { row(340, M`\Y{2\cdot\frac{2\pi}{3}=240^\circ}`, A`ما دار السهم فعلًا`, '114', 'w4', { x: 880, c: K.y }); wr(A`الحاسوب: البداية والنهاية فقط`, 1850, 500, 80, '114', 'w13', { c: K.s }); row(650, M`\Rd{240^\circ-360^\circ=-120^\circ}`, A`الأقصر`, '115', 'w2', { x: 860, c: K.r, z: 72 }); row(790, M`\Rd{3\times(-120^\circ)=-360^\circ}`, A`ثلاث خطوات`, '115', 'w9', { x: 860, c: K.r, z: 72, tz: 72 }); answer(M`\Rd{W=-1}`, 1850, 960, 118, '115', 'w12', { al: 'r', c: K.r }); }
};
// ---- 116: the wheel in the film ----
const reel = () => {
  pg(3, 1, A`نشكّ: أين رأينا هذا الخطأ؟`); const t = B.T, T = Math.max(0, t - at('116') + .5), n = Math.floor(T * 6), W = 1420, H = 610, Y = 545; rrect(960 - W / 2 - 24, Y - H / 2 - 24, W + 48, H + 48, 14, '#15191c', { s: '#8b9aa3', w: 5 }); rrect(960 - W / 2, Y - H / 2, W, H, 4, '#d9cfae');
  clip(960 - W / 2, Y - H / 2, W, H, () => { const g = B.g; g.fillStyle = '#c4a877'; g.fillRect(0, Y + 190, 1920, 200); for (let i = 0; i < 6; i++) { const x = ((i * 420 + n * 26) % 2300) - 100; line([[x, Y + 190], [x, Y + 105]], { c: '#7d6a45', w: 10 }); dot(x, Y + 78, 50, '#8f9a5c'); } wagon(1010, Y + 170, 1.05, n * PI / 6); if (on('116', 'w5')) arrow(760, Y - 235, 500, Y - 235, { c: '#a5563a', w: 14, h: 48, p: q('116', 'w6', .7) }); if (on('116', 'w9')) curl(1157, Y + 170, 190, PI * .78, PI * .78 - PI * .56 * q('116', 'w12', .8), { c: '#c0392b', w: 12, h: 46 }); });
  wr(A`الكاميرا تأخذ لقطات منفصلة`, 1850, 1000, 92, '116', 'w15', { c: K.c }); wr(A`الخدعة`, 760, 1000, 100, '1161', 'w4', { c: K.y }); wr(A`aliasing`, 470, 1000, 96, '9116', 0, { c: K.c });
};
// ---- 117-118: how many points are enough ----
const rule = () => {
  pg(3, 1, A`نشكّ: ما أقلّ عدد من النقاط؟`); const b = plotBox(190, 300, 660, 560, [2, 12.6], [-2, 3]), f = fade('117', -.02); alpha(f, () => { b.frame({ xt: [3, 5, 7, 9, 11], yt: [-1, 0, 1, 2], xl: M`N`, yl: null }); put(A`جواب الحاسوب {m|\Y{W}}`, 190 + 660, 275, 56, { al: 'r', c: K.s }); line([[b.x(2), b.y(2)], [b.x(12.6), b.y(2)]], { c: K.y, w: 4, dash: [16, 12] }); });
  SIM.seen.forEach(([N, W], i) => { const s = back(lin(0, .35, B.T - w('117', 4) - i * .22)); if (s > 0) dot(b.x(N), b.y(W), 17 * s, W === 2 ? K.y : K.r); }); const s4 = pop('118', 'w5', .4); if (s4 > 0) put(M`?`, b.x(4), b.y(.35), 90 * s4, { al: 'c', c: K.r });
  row(360, M`\frac{2}{N}`, A`خطوة السهم، بالدورات`, '117', 'w10', { x: 980, z: 88, f2: 'w7' }); row(560, M`\frac{2}{N}\,<\,\frac12`, A`أقلّ من نصف دورة`, '117', 'w14', { x: 980, z: 88 }); row(740, M`N>4`, A`الخمس تكفي`, '118', 'w1', { x: 980, f2: 'w6', c: K.y }); answer(M`N\,>\,2\,|W|`, 1850, 930, 124, '118', 'w9', { al: 'r' });
};
export const s1 = [{ n: 'ask', from: '101', f: ask }, { n: 'first', from: '104', f: first }, { n: 'second', from: '106', f: second }, { n: 'third', from: '108', f: third }, { n: 'fourth', from: '110', f: fourth }, { n: 'trap', from: '112', f: trap }, { n: 'reel', from: '116', f: reel }, { n: 'rule', from: '117', f: rule }];
