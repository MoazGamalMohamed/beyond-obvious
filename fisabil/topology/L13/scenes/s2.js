// s2.js: lines 201-219, step 2: from houses to ohms. The sheet with its battery, the time of a turn, the houses on a line, the current without the size, the plateaus, the TKNN formula read piece by piece, its second door (Kubo), its story, the runners, the hurry
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, wd, q, at, on, ss, io, back, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { page, wr, pop, fade, term, hang, strikeG, tick, cross, electron, linT, w, EL, KX, KY, FC, PUSH, WARM, mid, right, src, houses, crowd, wheel, crank, meter, plotBox, card, TM, pix, tone1, TWO, blend } from './kit.js';
import { yOf } from './s1.js';
const T = () => B.T, since = (id, f) => Math.max(0, B.T - at(id, f)), LX = K.c;
const climb = (D, u, c) => { const n = Math.floor(u); return n * (D === '4' ? 1 : D === '-4' ? -1 : 0) + yOf(D, u - n, c); };                 // houses climbed by the row c after u turns, turn after turn
const span = (x0, x1, y, m, p, o = {}) => { if (p <= 0) return; const c = (x0 + x1) / 2, h = (x1 - x0) / 2 * p; arrow(c, y, c + h, y, { c: o.c ?? LX, w: 7, h: 26 }); arrow(c, y, c - h, y, { c: o.c ?? LX, w: 7, h: 26 }); put(m, c, y + (o.dy ?? 84), o.z ?? 84, { al: 'c', c: o.c ?? LX, a: p }); };          // the length of something, with its letter
// ---- 201: houses here, ohms there ----
const ask = () => {
  const t = T(), X = 110, Y = 300, S = 118, u = t * .28; page(1, A`نريد: من البيوت إلى الأوم`, { goalAt: ['201', 'w1'] }); alpha(fade('201', 'w4'), () => { houses(X, Y, S, 3, 5); crowd(X, Y, S, 3, 5, (i, j) => [0, u % 1], { ex: 2, look: [0, -.8], mark: (i, j) => i === 1 }); for (let j = 0; j <= 5; j++) line([[X + 3 * S + 14, Y + j * S], [X + 3 * S + 44, Y + j * S]], { c: K.y, w: 6 }); }); wr(A`بيوت`, X + 1.5 * S, 985, 84, '201', 'w6', { al: 'c', c: K.y });
  arrow(560, 590, 690, 590, { c: K.s, w: 12, h: 40, p: q('201', 'w14', .6) }); meter(930, 600, 170, .34 + .3 * q('201', 'w12', 1.4, u => u) + .012 * Math.sin(t * 5), { a: fade('201', 'w7'), m: M`\Omega` }); wr(A`أوم`, 930, 985, 84, '201', 'w13', { al: 'c', c: WARM });
  wr(A`عرفنا الانسياق بالبيوت`, 1850, 400, 76, '201', 'w4', {}); wr(A`والمختبر يقيس بالأوم`, 1850, 560, 76, '201', 'w12', { c: WARM }); wr(A`فلنترجم!`, 1850, 800, 132, '201', 'w14', { c: K.y });
};
// ---- 202: the push of the battery on one electron ----
export const PU = M`\Or{F}=\frac{e\,\Or{V}}{\Cy{L}}`;
const battery = () => {
  const t = T(), S = 88, X = 130, Y = 280, nx = 10, ny = 4, x1 = X + nx * S, yb = 930, a = q('202', 'w4', .8), b = q('202', 'w7', .7); page(1, A`نريد: القوّة، بلغة المختبر`); houses(X, Y, S, nx, ny, { a: fade('202', 'w2') }); crowd(X, Y, S, nx, ny, (i, j) => [.05 * b * Math.sin(t * 3 + i + 2 * j), 0], { r: S * .26, look: [.7 * b, 0], a: fade('202', 'w2') }); if (b > 0) for (let j = 0; j < ny; j++) for (let i = 1; i < nx; i += 3) arrow(X + (i + .85) * S, Y + (j + .5) * S, X + (i + 1.45) * S, Y + (j + .5) * S, { c: PUSH, w: 8, h: 26, a: b });
  const W = '#d8b25a', Y2 = Y + ny * S / 2; line([[X, Y2], [X - 60, Y2], [X - 60, yb], [505, yb]], { c: W, w: 10, p: a }); line([[x1, Y2], [x1 + 60, Y2], [x1 + 60, yb], [635, yb]], { c: W, w: 10, p: a }); if (a > 0) alpha(a, () => { rrect(505, yb - 62, 44, 124, 6, '#c0504a'); rrect(549, yb - 62, 86, 124, 6, '#33454f'); rrect(635, yb - 26, 12, 52, 3, '#b9c6cc'); }); put(M`\Or{V}`, 745, yb - 34, 104, { al: 'c', p: a });
  span(X, x1, Y + ny * S + 48, M`\Cy{L}`, q('202', 'w15', .7)); const z = 168, x = 1240, y = 600; wr(PU, x, y, z, '202', 'w7', { d: 2.4 }); hang(PU, x, y, z, [2, 2], A`شحنته`, '202', 'w11', { z: 64, up: 1, dy: 64, dx: -70, c: K.w }); hang(PU, x, y, z, [3, 3], A`الجهد`, '202', 'w13', { z: 64, up: 1, dy: 64, dx: 40, c: PUSH }); hang(PU, x, y, z, K.c, A`طول الورقة`, '202', 'w15', { z: 64, dy: 120, dx: 20, c: LX }); wr(A`القوّة على كلّ إلكترون`, 1850, 1015, 76, '202', 'w8', { c: PUSH });
};
// ---- 203: the time of a turn, and what it means: two sheets, one voltage ----
export const TL = M`T_B=\frac{h}{\Or{F}\,a}=\frac{h\,\Cy{L}}{e\,\Or{V}\,a}`;
const SHORT = { X: 90, Y: 300, n: 5, f: 1 }, LONG = { X: 90, Y: 670, n: 10, f: .5 };
const sheet = (o, u, a, p = {}) => { const S = 74, ny = 3; houses(o.X, o.Y, S, o.n, ny, { a }); crowd(o.X, o.Y, S, o.n, ny, (i, j) => [0, p.still ? 0 : climb('4', u, i % 5)], { r: S * .27, ex: 3 + Math.floor(u), look: p.still ? [.6, 0] : [0, -.8], a }); if ((p.line ?? 0) > 0) line([[o.X - 20, o.Y + 1.5 * S], [o.X + o.n * S + 20, o.Y + 1.5 * S]], { c: K.y, w: 8, p: p.line }); const xm = o.X + o.n * S / 2, l = o.f * 150; arrow(xm - l, o.Y + ny * S + 38, xm + l, o.Y + ny * S + 38, { c: PUSH, w: 14, h: 40, p: a }); return S; };
const period = () => {
  const t = T(), m = on('203', 'w18') ? 1 : 0, a = fade('203', 'w20'), v = since('203', 'w23') * .3, z = 122, x = mid(TL, 960, z), y = m ? 400 : 570; page(1, A`نريد: زمن الدورة، بلغة المختبر`);
  if (!m) { wr(TL, x, y, z * 1.12, '203', 'w1', { d: 4.6 }); const xx = x, Z = z * 1.12; hang(TL, xx, y, Z, [0, 1], A`زمن الدورة`, '203', 'w3', { z: 66, dy: 130 }); hang(TL, xx, y, Z, K.c, A`طول الورقة`, '203', 'w9', { z: 66, up: 1, dy: 74, dx: 60, c: LX }); hang(TL, xx, y, Z, [9, 10], A`الشحنة في الجهد`, '203', 'w12', { z: 66, dy: 150, dx: -90, c: PUSH }); hang(TL, xx, y, Z, [11, 11], A`طول البيت`, '203', 'w16', { z: 66, dy: 260, dx: 60, c: K.w }); return; }
  sheet(SHORT, 0, 1, { still: 1 }); sheet(LONG, 0, a, { still: 1 }); wheel(1010, 400, 92, v, 8, { r: 19, w: 9, mark: 0 }); if (a > 0) alpha(a, () => wheel(1010, 790, 92, v / 2, 8, { r: 19, w: 9, mark: 0 })); put(M`\Cy{L}`, 90 + 185, 280, 74, { al: 'c' }); put(M`2\Cy{L}`, 90 + 370, 650, 74, { al: 'c', a });
  wr(A`طالت الورقة`, 1850, 400, 92, '203', 'w20', { c: LX }); wr(A`ضعفت القوّة`, 1850, 600, 92, '203', 'w22', { c: PUSH }); wr(A`وأبطأت الدورة`, 1850, 800, 92, '203', 'w24', { c: K.y });
};
// ---- 204: who crosses a line along the sheet ----
export const NL = M`\frac{\Cy{L}}{a}`;
const crossing = () => {
  const t = T(), S = 92, X = 90, Y = 270, nx = 10, ny = 5, u = since('204', 'w19') * .22, yl = Y + 2.5 * S, k = q('204', 'w12', 2.2, u => u); page(1, A`نريد: كم إلكترونًا يعبر الخطّ؟`); houses(X, Y, S, nx, ny); crowd(X, Y, S, nx, ny, (i, j) => [0, climb('4', u, i)], { ex: 3 + Math.floor(u), look: [0, -.8], mark: (i, j) => u > 0 && j === 1 - Math.floor(u) + Math.floor(u) }); line([[X - 26, yl], [X + nx * S + 26, yl]], { c: K.y, w: 10, p: q('204', 'w3', 1) });
  for (let i = 0; i < nx; i++) { if (k * nx > i) rrect(X + i * S + 6, yl - S / 2 + 6, S - 12, S - 12, 8, null, { s: K.y, w: 5, a: .75 * cl(k * nx - i) }); if (u > 0) { const y0 = climb('4', u, i), y1 = climb('4', Math.max(0, u - .035), i), hit = Math.floor(y0 - .02) > Math.floor(y1 - .02); if (hit) dot(X + (i + .5) * S, yl, 46, K.y, { a: .5, glow: 1.6 }); } }
  span(X, X + nx * S, Y + ny * S + 56, M`\Cy{L}`, q('204', 'w14', .7)); span(X + 4 * S, X + 5 * S, Y - 34, M`a`, q('204', 'w17', .5), { c: K.w, dy: -26, z: 70 });
  wr(A`بيوت على الخطّ`, 1850, 330, 84, '204', 'w12', { c: K.y }); wr(NL, 1480, 620, 150, '204', 'w14', { d: 1.4 }); wr(A`في كلّ دورة، عند كلّ بيت`, 1850, 850, 68, '204', 'w19', {}); wr(A`يعبر {m|\Y{C}} من الإلكترونات`, 1850, 980, 84, '204', 'w25', {});
};
// ---- 205: the length goes, the house goes ----
export const I1 = M`I=\frac{e\,\Y{C}\,\Cy{L}/a}{T_B}`, I2 = M`=\;e\,\Y{C}\;\frac{\Cy{L}}{a}\cdot\frac{e\,\Or{V}\,a}{h\,\Cy{L}}`, I3 = M`I=\Y{C}\;\frac{e^2}{h}\;\Or{V}`;
const current = () => {
  const z = 118, W = wd(I1, z) + 30 + wd(I2, z), x = 960 - W / 2, x2 = x + wd(I1, z) + 30, y = 415; page(1, A`نريد: التيّار`); wr(I1, x, y, z, '205', 'w1', { d: 2 }); hang(I1, x, y, z, [2, 6], A`شحنة العابرين`, '205', 'w2', { z: 64, up: 1, dy: 66 }); hang(I1, x, y, z, [7, 8], A`زمن الدورة`, '205', 'w5', { z: 64, dy: 110, c: K.w }); wr(I2, x2, y, z, '205', 'w7', { d: 1.6 });
  strikeG(I2, x2, y, z, 3, 3, q('205', 'w9', .4)); strikeG(I2, x2, y, z, 10, 10, q('205', 'w11', .4)); strikeG(I2, x2, y, z, 4, 4, q('205', 'w12', .4)); strikeG(I2, x2, y, z, 8, 8, q('205', 'w14', .4));
  const Z = 176, X = mid(I3, 960, Z), Y = 845; wr(I3, X, Y, Z, '205', 'w15', { d: 2.6 }); hang(I3, X, Y, Z, K.y, A`عدد تشيرن`, '205', 'w16', { z: 66, dy: 130, dx: -150 }); hang(I3, X, Y, Z, [3, 5], A`من الطبيعة`, '205', 'w19', { z: 66, dy: 80, dx: 0, c: K.w }); hang(I3, X, Y, Z, K.o, A`الجهد`, '205', 'w25', { z: 66, dy: 130, dx: 110, c: PUSH });
};
// ---- 206: more of them, but slower: a tie ----
const tie = () => {
  const t = T(), u = 4 * linT(w('206', 3), w('206', 12)), lp = q('206', 'w1', .6), n1 = [0, 1, 2, 3, 4].reduce((s, i) => s + Math.max(0, Math.floor(climb('4', u, i) + .5)), 0), n2 = 2 * [0, 1, 2, 3, 4].reduce((s, i) => s + Math.max(0, Math.floor(climb('4', u / 2, i) + .5)), 0); page(1, A`نريد: لماذا اختفى الطول؟`); sheet(SHORT, u, 1, { line: lp }); sheet(LONG, u / 2, 1, { line: lp }); put(M`\Cy{L}`, 275, 280, 74, { al: 'c' }); put(M`2\Cy{L}`, 460, 650, 74, { al: 'c' });
  put(A`العابرون`, 1010, 300, 58, { al: 'c', c: K.s }); num(String(n1), 1010, 460, 150, { al: 'c', c: K.y }); num(String(n2), 1010, 830, 150, { al: 'c', c: K.y }); wr(A`في الورقة الأطول:`, 1850, 350, 76, '206', 'w4', { c: LX }); wr(A`عابرون أكثر`, 1850, 480, 92, '206', 'w6', { c: K.g }); wr(A`ودورة أبطأ`, 1850, 610, 92, '206', 'w9', { c: '#ff8d7a' }); wr(A`فتعادلا!`, 1850, 780, 128, '206', 'w12', { c: K.y }); wr(A`ولم يبق إلّا العدد {m|\Y{C}}`, 1850, 970, 80, '206', 'w20', {});
};
// ---- 207: the resistance: the plateaus of Klitzing ----
export const RHC = M`\frac{\Or{V}}{I}=R_H=\frac{h}{e^2}\,\frac{1}{\Y{C}}`, NUM = M`\approx\frac{25\,800\ \Omega}{\Y{C}}`, PR = plotBox(170, 290, 800, 610, [.4, 4.6], [0, 30]);
const ohm = () => {
  page(1, A`نريد: مقاومة هول`); alpha(fade('207', 'w19'), () => { PR.frame({ xt: [1, 2, 3, 4], yt: [0, 10, 20, 30], z: 54 }); put(M`R_H\ (\mathrm{k}\Omega)`, 170, 262, 64, { al: 'l', c: K.s }); put(M`\Y{C}`, 570, 1040, 84, { al: 'c' }); }); const P = []; for (let c = 1; c <= 4; c++) P.push([PR.x(c - .42), PR.y(25.8128 / c)], [PR.x(c + .42), PR.y(25.8128 / c)]); line(P, { c: EL, w: 12, p: q('207', 'w20', 1.8) }); for (let c = 1; c <= 4; c++) if (on('207', 'w24')) num(['25.8', '12.9', '8.6', '6.5'][c - 1], PR.x(c), PR.y(25.8128 / c) - 24, 58, { al: 'c', c: K.y, p: fade('207', 'w24') });
  const z = 104, x = 1850 - wd(RHC, z), y = 420; wr(RHC, x, y, z, '207', 'w3', { d: 2.6 }); wr(NUM, x + 235, 680, z, '207', 'w14', { d: 1.6 }); wr(A`هضاب كليتسنغ!`, 1850, 930, 116, '207', 'w24', { c: K.y });
};
// ---- 208-209: the formula, and how to read it ----
export const TK = M`\sigma_H=\frac{e^2}{h}\;\frac{1}{2\pi}\iint\Gr{\mathcal F}\;\dd\Cy{k_x}\,\dd\Pk{k_y}`;
const NAMES = [[M`\mathrm{T}`, M`\mathrm{Thouless}`], [M`\mathrm{K}`, M`\mathrm{Kohmoto}`], [M`\mathrm{N}`, M`\mathrm{Nightingale}`], [M`\mathrm{N}`, M`\mathrm{den\ Nijs}`]];
const tknn = () => {
  const two = on('209', -.02), z = 138, x = mid(TK, 960, z), y = 470; page(1, two ? A`نريد: قراءتها حدًّا حدًّا` : A`نريد: الصيغة كاملة`); wr(TK, x, y, z, '208', 'w2', { d: 4.2 });
  if (!two) { wr(A`صيغة {m|\mathrm{TKNN}}`, 1850, 760, 116, '208', 'w13', { c: K.y }); wr(M`\mathrm{the\ TKNN\ formula}`, 1130, 760, 96, '9208', 0, { c: K.c, al: 'r' }); NAMES.forEach(([l, n], i) => { const X = 270 + i * 460, p = pop('208', 'w15', .4 + .25 * i); if (p <= 0) return; put(l, X, 930, 120 * Math.min(1, p), { al: 'c', c: K.y }); put(n, X, 1025, 66, { al: 'c', c: K.c, a: Math.min(1, p) }); }); return; }
  hang(TK, x, y, z, [0, 1], A`موصليّة هول`, '209', 'w5', { z: 66, dy: 130, dx: -20, c: K.w }); hang(TK, x, y, z, [3, 5], A`وحدة من الطبيعة`, '209', 'w14', { z: 66, dy: 90, dx: 20, c: EL }); hang(TK, x, y, z, [6, 17], A`هندسة`, '209', 'w22', { z: 84, dy: 110, dx: 0, c: FC }); wr(A`تيّار الجانب على الجهد`, x + 120, 790, 60, '209', 'w7', { al: 'c' }); wr(A`مجموع انحناء المقاعد المشغولة، على {m|2\pi}`, 1370, 790, 62, '209', 'w23', { al: 'c', c: FC }); wr(A`وهذا الجزء هو العدد الصحيح!`, 960, 990, 112, '209', 'w32', { al: 'c', c: K.y });
};
// ---- 210: their own door: a push mixes in a little of the state above the gap ----
export const MX = M`\propto\frac{\Or{F}}{\Delta}`;
const mix = () => {
  const t = T(), g = io(linT(w('210', 24), w('210', 29) + .4)), gap = lerp(230, 430, g), yl = 860, yu = yl - gap, p = q('210', 'w14', .8), am = p * lerp(.62, .2, g), X = 130, W = 760; page(1, A`نريد: طريقهم إلى الصيغة`); for (const [y, c] of [[yl, EL], [yu, WARM]]) { rrect(X, y - 22, W, 44, 10, c, { a: .25 }); line([[X, y], [X + W, y]], { c, w: 10 }); }
  const sh = 26 * p * Math.sin(t * 4.2); electron(X + 380 + sh, yl - 56, 48, { look: [p, 0] }); if (am > 0) { for (let i = 0; i < 6; i++) dot(X + 380 + sh * .8, lerp(yl - 120, yu + 30, (i / 6 + t * .5) % 1), 7, WARM, { a: am * .8 }); electron(X + 380 + sh, yu - 56, 48, { look: [p, 0], a: am }); } arrow(X + 60, yl - 60, X + 250, yl - 60, { c: PUSH, w: 15, h: 46, p: q('210', 'w10', .6) }); put(M`\Or{F}`, X + 60, yl - 100, 88, { al: 'l', p: q('210', 'w10', .6) });
  const d = q('210', 'w22', .6); arrow(X + 640, yl - gap / 2, X + 640, yl - 16, { c: K.w, w: 7, h: 26, p: d }); arrow(X + 640, yl - gap / 2, X + 640, yu + 16, { c: K.w, w: 7, h: 26, p: d }); put(M`\Delta`, X + 670, yl - gap / 2 + 26, 96, { al: 'l', p: d }); put(A`نطاقنا الممتلئ`, X + W, yl + 82, 58, { c: EL }); put(A`نطاق فوق الفجوة`, X + W, yu - 52, 58, { c: WARM });
  wr(A`Perturbation theory`, 1850, 430, 52, '210', 'w10', { al: 'r', c: K.c }); wr(A`ماذا تفعل قوّة صغيرة؟`, 1850, 345, 80, '210', 'w8', {}); wr(A`تضيف جزءًا من الأعلى`, 1850, 520, 80, '210', 'w14', { c: WARM }); wr(A`الجزء المضاف`, 1850, 730, 76, '210', 'w17', { c: WARM }); wr(MX, 1330, 740, 118, '210', 'w17', { d: 1.2 }); wr(A`فجوة أوسع، جزء أصغر`, 1850, 970, 76, '210', 'w24', { c: K.y });
};
// ---- 211: the same curvature in the language of speeds and energies ----
export const KB = M`\Gr{\mathcal F}=\ii\hbar^2\sum_{m\neq n}\frac{\langle n|\Cy{v_x}|m\rangle\langle m|\Pk{v_y}|n\rangle-(x\leftrightarrow y)}{(E_n-E_m)^2}`;
const kubo = () => {
  const z = 100, x = mid(KB, 960, z), y = 500; page(1, A`نريد: الانحناء بلغة السرعات`); wr(KB, x, y, z, '211', 'w8', { d: 4 }); hang(KB, x, y, z, [10, 17], A`سرعة اليمين`, '211', 'w17', { z: 66, up: 1, dy: 80, dx: -20, c: KX }); hang(KB, x, y, z, [18, 25], A`سرعة الأعلى`, '211', 'w20', { z: 66, up: 1, dy: 80, dx: 40, c: KY }); hang(KB, x, y, z, [32, 39], A`مربّع الفجوة`, '211', 'w24', { z: 66, dy: 118, c: K.y }); put(A`{m|n} نطاقنا الممتلئ، {m|m} نطاق آخر`, 90, 760, 56, { al: 'l', c: K.s, a: fade('211', 'w15') });
  wr(A`صيغة كوبو`, 1850, 960, 120, '211', 'w27', { c: K.y }); wr(M`\mathrm{the\ Kubo\ formula}`, 1290, 960, 100, '9211', 0, { c: K.c, al: 'r' });
};
// ---- 212: the famous formula was one paragraph ----
const paragraph = () => {
  page(1, A`نريد: قصّة الورقة`); card('tknn', 560, 415, 880, q('212', 'w1', .6), { rot: -.015 }); card('after', 640, 785, 980, q('212', 'w17', .6), { rot: .012, sweep: q('212', 'w22', 1.4) }); src(A`محاضرة هولدين عند جائزة نوبل، 2016`, 640, 1040, fade('212', 'w18'), 46);
  wr(A`كانت عن مسألة أخرى`, 1850, 380, 80, '212', 'w4', {}); wr(A`نلقاها في المحاضرة 14`, 1850, 500, 66, '212', 'w8', { c: K.s }); wr(A`والصيغة العامّة:`, 1850, 690, 80, '212', 'w12', {}); wr(A`فقرة واحدة!`, 1850, 830, 116, '212', 'w15', { c: K.y }); wr(A`أُضيفت في أثناء الكتابة`, 1850, 980, 72, '212', 'w21', { c: WARM });
};
// ---- 213: is there a link? I doubt it ----
const person = (x, y, s, coat, hair, o = {}) => group(x, y, s, () => { B.poly([[-92, 210], [-78, 78], [-34, 52], [34, 52], [78, 78], [92, 210]], coat); poly([[-24, 52], [0, 108], [24, 52]], '#f3f0e6'); dot(0, 0, 58, '#e8b98f'); if (hair) arc(0, -6, 57, .12, PI - .12, { c: hair, w: 22 }); for (const k of [-1, 1]) { dot(k * 21, -2, 8, '#22303a'); ring(k * 21, -2, 17, { c: '#22303a', w: 4 }); } line([[-4, -2], [4, -2]], { c: '#22303a', w: 4 }); arc(0, o.sad ? 40 : 14, 20, o.sad ? .5 : PI + .5, o.sad ? PI - .5 : TAU - .5, { c: '#8a4a34', w: 6 }); });
const bubble = (x, y, W, H, m, z, p, side, c = '#f7f3e4') => { if (p <= 0) return; group(x, y, Math.min(1.04, p), () => { rrect(-W / 2, -H / 2, W, H, 34, c); poly([[side * W * .2, H / 2 - 4], [side * W * .34, H / 2 - 4], [side * W * .36, H / 2 + 58]], c); put(m, 0, z * .34, z, { al: 'c', c: '#22303a' }); }); };
const doubt = () => {
  page(1, A`نريد: هل عرفوا أنّها طوبولوجيا؟`); card('nevert', 650, 345, 1160, q('213', 'w1', .6), { sweep: q('213', 'w6', 1) }); src(A`باري سايمن، 2020`, 650, 505, fade('213', 'w4'), 46); const a = fade('213', 'w7', .5); if (a > 0) alpha(a, () => { person(990, 850, 1.05, '#4d6f8f', '#c9c3b8'); person(270, 850, 1.05, '#7a5a48', '#8b8378', { sad: 1 }); put(A`بيري`, 990, 1040, 58, { al: 'c' }); put(A`ثاولس`, 270, 1040, 58, { al: 'c' }); });
  bubble(930, 640, 640, 150, A`هل بين صيغتكم وطوري صلة؟`, 56, pop('213', 'w11', .5), 1); bubble(330, 660, 420, 130, A`أشكّ في ذلك!`, 64, pop('213', 'w18', .5), -1); wr(A`لا كلمة طوبولوجيا`, 1850, 390, 88, '213', 'w5', { c: K.y }); wr(A`بيري يسأل`, 1850, 690, 84, '213', 'w9', { c: '#8fc3ec' }); wr(A`وثاولس يشكّ`, 1850, 850, 84, '213', 'w18', { c: WARM });
};
// ---- 214: the same night ----
const simon = () => {
  page(1, A`نريد: من وجد الصلة؟`); card('night', 600, 440, 1080, q('214', 'w4', .6), { rot: -.012, sweep: q('214', 'w11', 1.6) }); src(A`سايمن يروي قصّته، 2020`, 600, 660, fade('214', 'w6'), 46); wr(A`باري سايمن`, 1850, 350, 100, '214', 'w4', { c: K.y }); wr(M`\mathrm{Barry\ Simon}`, 1850, 450, 80, '214', 'w5', { al: 'r', c: K.c });
  [['w19', A`الانحناء`, M`\Gr{\mathcal F}`, FC], ['w22', A`طور بيري`, M`\gamma`, K.g], ['w26', A`عدد تشيرن`, M`\Y{C}`, K.y]].forEach(([f, n, m, c], i) => { const x = 1660 - i * 330, k = pop('214', f, .5); if (k <= 0) return; group(x, 700, Math.min(1.05, k), () => { ring(0, 0, 92, { c, w: 7 }); dot(0, 0, 88, '#16303b'); put(m, 0, 34, 116, { al: 'c' }); put(n, 0, 160, 62, { al: 'c', c }); }); if (i) arrow(x + 225, 700, x + 108, 700, { c: K.s, w: 8, h: 28, p: q('214', f, .4) }); });
  const y = 975, X = [260, 420, 1560], L = ['1982', '1983', '2016'], S = [A`الصيغة`, A`الصلة`, A`نصف جائزة نوبل`], F = ['w17', 'w14', 'w32']; line([[180, y], [1700, y]], { c: K.s, w: 5, p: q('214', 'w28', 1) }); X.forEach((x, i) => { const a = fade('214', i === 2 ? 'w32' : 'w28'); dot(x, y, 15, i === 2 ? K.y : EL, { a }); num(L[i], x, y - 34, 60, { al: 'c', a }); put(S[i], x, y + 72, 56, { al: 'c', c: i === 2 ? K.y : K.s, a }); });
};
// ---- 215: who knows the integer? nobody ----
const CR = SIM.crowd, HM = CR.side.map(v => v * TAU);                                                 // houses a turn if this moment lasted: the mean of all is 1
const PICK = [HM.indexOf(Math.max(...HM)), HM.reduce((b, v, i) => Math.abs(v - .25) < Math.abs(HM[b] - .25) ? i : b, 0), HM.indexOf(Math.min(...HM))];
const runners = () => {
  const t = T(), X = 160, Y = 300, W = 560, n = CR.n, s = W / n, a = fade('215', 'w7'); page(1, A`نريد: هل يصعد كلّ إلكترون بيوتًا كاملة؟`); alpha(a, () => { pix('crowd13', n, n, (i, j) => tone1(TWO, (HM[i * n + j] + 3.17 * .4) / (3.17 * 1.4)), X, Y, W, W, { smooth: 0 }); put(M`\Cy{k_x}`, X + W / 2, Y + W + 78, 74, { al: 'c' }); put(M`\Pk{k_y}`, X - 20, Y + 40, 74, { al: 'r' }); }); put(A`السرعة إلى الأعلى في لحظة`, X + W / 2, 1035, 54, { al: 'c', c: K.s, a });
  PICK.forEach((q0, k) => { const f = ['w10', 'w12', 'w14'][k], c = [K.g, K.y, '#c99bff'][k], p = pop('215', f, .4), x = 1140 - k * 150, i = Math.floor(q0 / n), j = q0 % n, u = Math.max(0, t - w('215', [10, 12, 14][k])) * .45 * HM[q0]; if (p <= 0) return; rrect(x - 56, Y, 112, W, 10, '#1a3744', { s: '#3f6a7c', w: 4 }); clip(x - 56, Y, 112, W, () => { for (let m = -2; m < 7; m++) electron(x, Y + W - 80 - ((m * 140 + u * 140) % 980 + 980) % 980 + 70, 40, { look: [0, HM[q0] > .1 ? -.9 : HM[q0] < 0 ? .9 : 0] }); }); ring(X + (i + .5) * s, Y + W - (j + .5) * s, 17, { c, w: 6 }); put([A`يركض`, A`يزحف`, A`يرجع`][k], x, Y + W + 78, 66, { al: 'c', c, a: Math.min(1, p) }); });
  wr(A`هل يصعد كلٌّ بيتًا؟`, 1850, 370, 80, '215', 'w2', {}); wr(A`لا!`, 1850, 520, 130, '215', 'w6', { c: '#ff8d7a' }); wr(A`لا أحد يمشي عددًا صحيحًا`, 1850, 730, 68, '215', 'w17', {}); wr(A`العدد يظهر في المجموع`, 1850, 900, 76, '215', 'w27', { c: K.y });
};
// ---- 216: when the formula fails ----
const PH = plotBox(150, 300, 900, 560, [0, 1.7], [0, 1.4]);
const haste = () => {
  page(1, A`نريد: متى تخطئ الصيغة؟`); const p = q('216', 'w5', 2, u => u), H = [[0, 1], ...SIM.haste]; rrect(PH.x0, PH.y0, PH.x(.12) - PH.x0, PH.H, 0, K.g, { a: .16 * fade('216', 'w16') }); PH.frame({ xt: [0, .5, 1, 1.5], yt: [0, .5, 1], z: 54 }); put(A`الصعود في الدورة، بالبيوت`, 150, 272, 56, { al: 'l', c: K.s }); put(M`\frac{\Or{F}\,a}{\Delta}`, 1130, 905, 76, { al: 'c' }); line([[PH.x(0), PH.y(1)], [PH.x(1.7), PH.y(1)]], { c: K.y, w: 5, dash: [16, 14] }); line(H.map(([a, h]) => [PH.x(a), PH.y(h)]), { c: EL, w: 9, p }); H.slice(1).forEach(([a, h], i) => { if (p > (i + 1) / H.length) dot(PH.x(a), PH.y(h), 15, a < .15 ? K.g : WARM); });
  put(A`أمان`, PH.x(.13), PH.y(.12), 62, { al: 'l', c: K.g, a: fade('216', 'w16') }); wr(A`حين تكبر القوّة`, 1850, 370, 100, '216', 'w5', { c: WARM }); wr(M`\Or{F}\,a\ll\Delta`, 1850, 590, 140, '216', 'w8', { al: 'r' }); wr(A`شغل القوّة على بيت`, 1850, 720, 64, '216', 'w9', { c: K.s }); wr(A`وإلّا عبر بعضها`, 1850, 880, 80, '216', 'w21', { c: '#ff8d7a' }); wr(A`إلى نطاق ينساق بالعكس`, 1850, 990, 68, '216', 'w28', {});
};
// ---- 217: the laboratory is far on the safe side ----
const safe = () => {
  const X = 170, W = 1560, y = 640, x = e => X + (e - 2) / 6 * W, a = fade('217', 'w3'); page(1, A`نريد: هل القوّة في المختبر صغيرة؟`); alpha(fade('217', 'w1'), () => { rrect(x(2), y - 34, x(6) - x(2), 68, 12, K.g, { a: .32 }); rrect(x(6), y - 34, x(8) - x(6), 68, 12, K.r, { a: .4 * Math.max(.35, a) }); for (let e = 2; e <= 8; e++) { line([[x(e), y - 34], [x(e), y + 34]], { c: '#cfe3ea', w: 5 }); put([M`10^2`, M`10^3`, M`10^4`, M`10^5`, M`10^6`, M`10^7`, M`10^8`][e - 2], x(e), y + 116, 70, { al: 'c' }); } }); put(A`المجال الكهربائيّ، بالفولت على المتر`, 950, 860, 62, { al: 'c', c: K.s, a: fade('217', 'w1') });
  const b = pop('217', 'w14', .5), c = pop('217', 'w9', .5); if (c > 0) { arrow(x(6), y - 170, x(6), y - 48, { c: '#ff8d7a', w: 13, h: 40, p: Math.min(1, c) }); put(A`هنا تخطئ`, x(6), y - 200, 88, { al: 'c', c: '#ff8d7a', a: Math.min(1, c) }); } if (b > 0) { arrow(x(3), y - 170, x(3), y - 48, { c: K.g, w: 13, h: 40, p: Math.min(1, b) }); put(A`هنا نقيس`, x(3), y - 200, 88, { al: 'c', c: K.g, a: Math.min(1, b) }); } wr(A`نحن في أمان`, 960, 1010, 116, '217', 'w18', { al: 'c', c: K.y });
};
// ---- 218-219: a question ----
const twice = () => {
  const t = T(), two = on('219', -.02), u = 4 * linT(w('219', 3), w('219', 7) + 1); page(1, A`سؤال`); sheet(SHORT, two ? u : 0, 1, { line: two ? 1 : 0, still: !two }); sheet(LONG, two ? u / 2 : 0, fade('218', 'w3'), { line: two ? 1 : 0, still: !two }); put(M`\Cy{L}`, 275, 280, 74, { al: 'c' }); put(M`2\Cy{L}`, 460, 650, 74, { al: 'c', a: fade('218', 'w3') }); TM(1010, 560, at('218', 'e'), at('219') - .1);
  if (!two) { wr(A`ضاعفنا طول الورقة`, 1850, 400, 88, '218', 'w2', { c: LX }); wr(A`والجهد كما هو`, 1850, 560, 88, '218', 'w5', { c: PUSH }); wr(A`كيف يتغيّر التيّار؟`, 1850, 800, 108, '218', 'w8', { c: K.y }); return; }
  wr(A`لا يتغيّر!`, 1850, 420, 140, '219', 'w1', { c: K.y }); wr(A`العابرون`, 1850, 670, 88, '219', 'w3', {}); wr(M`\times 2`, 1500, 680, 120, '219', 'w4', { al: 'r', c: K.g }); wr(A`الدورة`, 1850, 850, 88, '219', 'w5', {}); wr(M`\times\tfrac12`, 1500, 860, 120, '219', 'w6', { al: 'r', c: '#ff8d7a' });
};
export const s2b = [{ n: 'paragraph', from: '212', f: paragraph }, { n: 'doubt', from: '213', f: doubt }, { n: 'simon', from: '214', f: simon }, { n: 'runners', from: '215', f: runners }, { n: 'haste', from: '216', f: haste }, { n: 'safe', from: '217', f: safe }, { n: 'twice', from: '218', f: twice }];
export const s2a = [{ n: 'ask', from: '201', f: ask }, { n: 'battery', from: '202', f: battery }, { n: 'period', from: '203', f: period }, { n: 'crossing', from: '204', f: crossing }, { n: 'current', from: '205', f: current }, { n: 'tie', from: '206', f: tie }, { n: 'ohm', from: '207', f: ohm }, { n: 'tknn', from: '208', f: tknn }, { n: 'mix', from: '210', f: mix }, { n: 'kubo', from: '211', f: kubo }];
