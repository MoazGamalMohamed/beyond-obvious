// s1.js: lines 101-114, step 1: a hop is a road, so the field writes an angle on every bridge (Peierls); the sum round one square, the share phi of a house; phi = 1 is no field; the two combs, the big house, a question
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { page, wr, pop, fade, term, hang, tick, cross, electron, clock, TM, roof, blend, linT, w, since, src, mid, right, out, hut, plank, sheet, plot, comb, EL, FLD, CR, WARM } from './kit.js';
const T = () => B.T, HAND = '#c9a6ff', dial = (x, y, r, turns, o = {}) => clock(x, y, r, 1, TAU * turns, o.c ?? HAND, o);
// ---- 101: the field over the crystal ----
const aim = () => {
  const S = 180, X = 140, Y = 930, a = q('101', 'w7', .8); page(0, A`نريد: ماذا يغيّر المجال في البلّورة؟`, { goalAt: ['101', 'w4'] }); const P = sheet(X, Y, S, 6, 4, { hut: 1.1, a: fade('101', .02) }); for (let i = 0; i < 5; i++) for (let j = 0; j < 3; j++) { const [x, y] = P(i, j), p = cl(a * 3 - (i + j) * .3); plot(x, y, S, { a: .85 * p }); out(x + S / 2, y - S / 2, 1.7, p); }
  wr(A`البلّورة`, 1850, 420, 112, '101', 'w7', { c: '#c99bff' }); wr(A`في مجال مغناطيسيّ`, 1850, 560, 88, '101', 'w9', { c: CR }); wr(A`ماذا يغيّر؟`, 1850, 800, 124, '101', 'w12', { c: K.y });
};
// ---- 102: two ideas we have ----
const two = () => {
  const t = T(), y = 640; page(0, A`نريد: أن نجمع فكرتين`); const a = fade('102', 'w4'), b = fade('102', 'w19'), u = (t * .45) % 2, h = io(cl(u < 1 ? u * 1.6 : (2 - u) * 1.6));
  alpha(a, () => { plank(1150, y, 1690, y, { w: 26 }); hut(1130, y + 40, 1.9); hut(1710, y + 40, 1.9); electron(lerp(1190, 1650, h), y - 52 - 90 * Math.sin(PI * h), 38, { look: [u < 1 ? .8 : -.8, 0] }); }); put(A`المحاضرة 5`, 1420, 330, 66, { al: 'c', c: K.s, a }); wr(A`يقفز على جسر`, 1420, 830, 84, '102', 'w8', { al: 'c' }); wr(A`قوّته {m|\Te{t}}`, 1420, 950, 92, '102', 'w16', { al: 'c' });
  if (b > 0) alpha(b, () => { for (let i = 0; i < 3; i++) for (let j = 0; j < 2; j++) out(260 + i * 210, 470 + j * 290, 1.5, .55); const R = 215, v = (t * .12) % 1, c = [470, 610], p = s => [c[0] - 330 + 660 * s, c[1] + 60 * Math.sin(TAU * s)]; line(Array.from({ length: 60 }, (_, i) => p(i / 59)), { c: '#7a5b3a', w: 34 }); line(Array.from({ length: 60 }, (_, i) => p(i / 59)), { c: '#c9a878', w: 4, dash: [20, 18] }); const e = p(v); electron(e[0], e[1] - 34, 36, { look: [.8, 0] }); dial(e[0], e[1] - 150, 70, v * 1.7); });
  put(A`المحاضرة 6`, 470, 330, 66, { al: 'c', c: K.s, a: b }); wr(A`المجال يدير السعة`, 470, 890, 84, '102', 'w21', { al: 'c', c: '#c99bff' });
};
// ---- 103 + 9103: a hop is a road: the bridge keeps its strength and gets an angle ----
const phase = () => {
  const y = 560, x0 = 330, x1 = 1590, u = io(linT(w('103', 12), w('103', 17) + .3)), go = on('103', 'w12'), x = lerp(x0 + 70, x1 - 70, u), th = .21; page(0, A`نريد: أثر المجال في القفزة`); for (let i = 0; i < 6; i++) for (const yy of [400, 720]) out(430 + i * 212, yy, 1.4, .5); plank(x0, y, x1, y, { w: 34 }); hut(x0, y + 52, 2.3); hut(x1, y + 52, 2.3); const a = q('103', 'w11', .8); if (a > 0) { const cx = 960, cy = y + 2; dot(cx, cy, 62, '#1b1430'); ring(cx, cy, 62, { c: FLD, w: 6 }); put(M`\Pu{\theta}`, cx, cy + 26, 84, { al: 'c', a }); }
  if (go) { electron(x, y - 58, 44, { look: [.8, 0] }); dial(x, y - 176, 66, -th * u); }
  wr(A`القفزة طريق!`, 1850, 850, 92, '103', 'w4', {}); wr(A`قوّة الجسر كما هي`, 1850, 975, 78, '103', 'w6', { c: '#6fe0c4' }); term(A`طور بايرلز`, M`\mathrm{Peierls\ phase}`, 1000, 850, 84, '103', 'w20', { id2: '9103', f2: 'w2' }); wr(A`زاوية على كلّ جسر`, 1000, 975, 72, '103', 'w11', { c: '#c99bff' });
};
// ---- 104: the formula and its meaning ----
export const PH = M`\Pu{\theta}=-\frac{e}{\hbar}\int\mathbold{A}\cdot\dd\mathbold{l}`;
const formula = () => {
  const z = 150, x = mid(PH, 960, z), y = 440; page(0, A`نريد: قيمة الزاوية`); wr(PH, x, y, z, '104', 'w2', { d: 3.4 }); hang(PH, x, y, z, [3, 4], A`الشحنة على {m|\hbar}`, '104', 'w3', { z: 62, dy: 104, dx: -110 }); hang(PH, x, y, z, [5, 9], A`الجهد المتّجه على طول الجسر`, '104', 'w8', { z: 62, dy: 104, dx: 110 });
  const a = fade('104', 'w14'), u = io(cl((T() * .35) % 1.6)); alpha(a, () => { const Y = 970; plank(330, Y, 890, Y, { w: 24 }); hut(310, Y + 38, 1.6); hut(910, Y + 38, 1.6); dial(lerp(390, 830, u), Y - 104, 76, -.21 * u); }); wr(A`لا يضعف الجسر`, 1850, 870, 88, '104', 'w17', { c: '#6fe0c4' }); wr(A`بل يدير السعة`, 1850, 1000, 96, '104', 'w20', { c: '#c99bff' });
};
// ---- 105: the easiest way to write the field: the bridges to the right are bare, the bridges upwards carry angles that grow from column to column ----
const F105 = .11;
const choice = () => {
  const S = 196, X = 160, Y = 930, nx = 5, ny = 4; page(0, A`نريد: أسهل كتابة`); const a = q('105', 'w18', .5), P = sheet(X, Y, S, nx, ny, { hut: 1.05, side: 1, up: 1 }); if (on('105', 'w15')) for (let i = 0; i < nx - 1; i++) for (let j = 0; j < ny; j++) { const [x, y] = P(i, j), p = q('105', 'w15', .5); line([[x + 40, y], [x + S - 40, y]], { c: K.w, w: 8, a: .35 * p }); }
  for (let i = 0; i < nx; i++) { const p = cl(linT(w('105', 21) + i * .32, w('105', 21) + i * .32 + .5)); for (let j = 0; j < ny - 1; j++) { const [x, y] = P(i, j); if (p > 0) dial(x, y - S / 2, 46 * p, -F105 * i); } num(String(i), P(i, 0)[0], Y + 96, 64, { al: 'c', c: K.s, a }); }
  wr(A`نختار الأسهل`, 1850, 370, 84, '105', 'w11', { c: K.s }); wr(A`Gauge`, 1850, 450, 56, '105', 'w7', { al: 'r', c: K.c }); wr(A`إلى اليمين:`, 1850, 540, 84, '105', 'w14', {}); wr(A`بلا زاوية`, 1850, 645, 92, '105', 'w16', { c: '#6fe0c4' }); wr(A`إلى الأعلى:`, 1850, 830, 84, '105', 'w19', {}); wr(A`تكبر من عمود إلى عمود`, 1850, 940, 72, '105', 'w22', { c: '#c99bff' });
};
// ---- 106: the closed walk round one square ----
export const LOOP = M`-2\pi\Pu{\varphi}`;
const loop = () => {
  const S = 430, X = 210, Y = 890, C = [[X, Y], [X + S, Y], [X + S, Y - S], [X, Y - S]], c = [w('106', 11), w('106', 14) - .2, w('106', 15) + .2, w('106', 16) + .1, w('106', 17) + .5], v = c.slice(0, 4).reduce((s, a, i) => s + io(linT(a, c[i + 1])), 0), k = Math.min(3, Math.floor(v)), u = v - k, p = [lerp(C[k][0], C[(k + 1) % 4][0], u), lerp(C[k][1], C[(k + 1) % 4][1], u)]; page(0, A`نريد: ما لا يتغيّر باختيارنا`);
  plot(X, Y, S, { a: .8 * fade('106', 'w14') }); for (let i = 0; i < 4; i++) plank(...C[i], ...C[(i + 1) % 4], { w: 26 }); for (const [x, y] of C) hut(x, y + 40, 1.6); const lab = [[M`0`, X + S / 2, Y + 86, 0], [M`-2\pi\Pu{\varphi}\,(x+1)`, X + S + 60, Y - S / 2 + 24, 1], [M`0`, X + S / 2, Y - S - 36, 2], [M`+2\pi\Pu{\varphi}\,x`, X + 78, Y - S / 2 + 24, 3]]; lab.forEach(([m, x, y, i]) => put(m, x, y, i % 2 ? 72 : 84, { al: i === 1 || i === 3 ? 'l' : 'c', c: K.w, p: q('106', 0, .001) * cl((v - i) * 1.6) }));
  if (v > 0) { electron(p[0] + (k === 1 ? -52 : k === 3 ? 52 : 0), p[1] + (k % 2 ? 0 : k ? 56 : -56), 40, { look: [[.8, 0], [0, -.8], [-.8, 0], [0, .8]][k] }); if (v < 4) arc(X + S / 2, Y - S / 2, S * .3, -.2, 4.6, { c: FLD, w: 8, a: .0 }); }
  wr(A`الدورة المغلقة`, 1850, 370, 104, '106', 'w7', { c: K.y }); wr(A`أربعة جسور`, 1850, 500, 84, '106', 'w11', {}); wr(A`يبقى الفرق بين عمودين`, 1850, 680, 76, '106', 'w18', {}); wr(LOOP, right(LOOP, 1840, 190), 900, 190, '106', 'w22', { d: 1.2 });
};
// ---- 107: phi, the hero of the day ----
export const FI = M`\Pu{\varphi}=\frac{B\,a^2}{h/e}`;
const hero = () => {
  const z = 140, x = right(FI, 1760, z), y = 545; page(0, A`نريد: معنى هذا العدد`); wr(FI, x, y, z, '107', 'w5', { d: 2.2 }); hang(FI, x, y, z, [2, 2], A`المجال`, '107', 'w13', { z: 60, up: 1, dy: 46, dx: -120, c: '#c99bff' }); hang(FI, x, y, z, [3, 4], A`مساحة المربّع`, '107', 'w15', { z: 60, up: 1, dy: 46, dx: 20 }); hang(FI, x, y, z, [5, 7], A`كمّ الفيض`, '107', 'w18', { z: 60, dy: 78, dx: 0 });
  const S = 210, X = 130, Y = 930, on2 = on('107', 'w22'), P = sheet(X, Y, S, 4, 4, { hut: 1.2 }); for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) { const [a, b] = P(i, j), first = i === 1 && j === 1, p = first ? fade('107', 'w5') : fade('107', 'w23', .4) * cl(1 - .001); if (p <= 0) continue; plot(a, b, S, { a: .85 * p }); out(a + S / 2, b - S / 2, 1.7, p); if (on2) arrow(a + 26, b - 26, a + S * .36, b - S * .36, { c: K.y, w: 8, h: 26, p: q('107', 'w24', .6) }); }
  wr(A`لكلّ بيت مربّع`, 1850, 900, 80, '107', 'w22', { c: CR }); wr(A`عدد كموم الفيض في البيت`, 1850, 1005, 76, '107', 'w26', { c: K.y });
};
// ---- 108: phi = 1 is no field ----
const one = () => {
  const S = 300, X = 210, Y = 800, u = io(linT(w('108', 5), w('108', 11) + .3)), v = 4 * u, k = Math.min(3, Math.floor(v)), f = v - k, C = [[X, Y], [X + S, Y], [X + S, Y - S], [X, Y - S]], p = [lerp(C[k][0], C[(k + 1) % 4][0], f), lerp(C[k][1], C[(k + 1) % 4][1], f)], gone = fade('108', 'w21', .8); page(0, A`نريد: القيم التي تكفينا`);
  plot(X, Y, S, { a: .8 * (1 - gone) }); out(X + S / 2, Y - S / 2, 2.4, 1 - gone); for (let i = 0; i < 4; i++) plank(...C[i], ...C[(i + 1) % 4], { w: 22 }); for (const [x, y] of C) hut(x, y + 34, 1.4); electron(p[0], p[1] - 34, 36, { look: [.5, 0] }); dial(790, 580, 130, -u, {}); if (u > 0) arc(790, 580, 158, PI / 2, PI / 2 - TAU * u + 1e-6 > PI / 2 ? PI / 2 : PI / 2 - TAU * u, { c: K.y, w: 12 });
  put(M`\Pu{\varphi}=1`, 1840, 380, 140, { al: 'r', p: q('108', 'w2', .8) }); wr(A`دورة كاملة`, 1850, 540, 100, '108', 'w10', { c: K.y }); wr(A`ليس في نموذجنا إلّا البيوت والجسور`, 1850, 680, 56, '108', 'w15', { c: K.s }); wr(A`فلا أثر للمجال!`, 1850, 790, 92, '108', 'w21', { c: '#ff8d7a' });
  const X0 = 1040, X1 = 1780, y = 960, a = fade('108', 'w26'), s = q('108', 'w30', .8); alpha(a, () => { line([[X0 - 60, y], [X1 + 60, y]], { c: K.s, w: 6 }); if (s > 0) line([[X0, y], [lerp(X0, X1, s), y]], { c: FLD, w: 16 }); for (const [t, x] of [['0', X0], ['1', X1]]) { line([[x, y - 24], [x, y + 24]], { c: K.w, w: 7 }); num(t, x, y + 92, 70, { al: 'c' }); } put(M`\Pu{\varphi}`, (X0 + X1) / 2, y - 34, 80, { al: 'c' }); });
};
// ---- 109: from column to column, phi = 1/3 ----
const walk = () => {
  const n = 7, S = 236, X = 250, Y = 660, m = Math.floor(1e-6 + 1 + 6 * linT(w('109', 2), w('109', 6) + .4)), third = on('109', 'w19'); page(0, A`نريد: متى تتكرّر الورقة؟`);
  for (let i = 0; i < n; i++) { const x = X + i * S, ph = third ? i / 3 : i * lerp(.13, .13, 1), hot = third && i % 3 === 0 ? q('109', 'w22', .6) : 0; if (i < n - 1) plank(x, Y + 200, x + S, Y + 200, { w: 18 }); plank(x, Y + 200, x, Y + 20, { w: 18 }); hut(x, Y + 228, 1.15); if (i < m) dial(x, Y - 60, 86, -ph, { rim: hot > .4 ? K.y : undefined }); if (hot > 0) ring(x, Y - 60, 100, { c: K.y, w: 9, a: hot }); num(String(i), x, Y + 316, 62, { al: 'c', c: K.s }); }
  wr(A`كلّ عمود يزيد {m|\Pu{\varphi}} من الدورة`, 1850, 330, 80, '109', 'w9', {}); if (third) { put(M`\Pu{\varphi}=\frac{1}{3}`, 130, 350, 110, { al: 'l', p: q('109', 'w19', .7) }); const p = q('109', 'w26', .8); for (const i of [0, 3]) { const a = X + i * S + 30, b = X + (i + 3) * S - 30; line([[a, Y - 190], [lerp(a, b, p), Y - 190]], { c: K.y, w: 8 }); if (p > .9) num('3', (a + b) / 2, Y - 215, 84, { al: 'c', c: K.y }); } }
};
// ---- 110-111: the two combs ----
const CS = 195, CX = 160, YU = 408, YD = 850, TH = 196, ph0 = 3 / 8;
const combs = () => {
  const b = on('111', -.02), deaf = on('111', 'w14'), phi = deaf ? 1 / Math.sqrt(8) : ph0, d2 = CS / phi, n1 = 9, n2 = Math.floor(8.4 * phi) + 1, meet = b ? 1 : q('110', 'w24', .6), hot = k => { if (!meet) return 0; if (!deaf) return k % 8 === 0 ? meet : 0; return k === 0 ? 1 : 0; }, hot2 = k => { if (!meet) return 0; if (!deaf) return k % 3 === 0 ? meet : 0; return k === 0 ? 1 : 0; }; page(0, b ? A`نريد: متى يلتقي المشطان؟` : A`نريد: صورة للتكرار`);
  comb(CX, YU, CS, n1, '#3f9d63', { h: TH, p: b ? 1 : q('110', 'w3', 1), hot }); comb(CX, YD, d2, n2, FLD, { up: 1, h: TH, x1: CX + 8 * CS, p: b ? 1 : q('110', 'w10', 1), hot: hot2, a: b ? (deaf ? fade('111', 'w14') : 1) : 1 });
  const one = b ? 1 : q('110', 'w9', .5), oo = b ? 1 : q('110', 'w18', .5); if (one > 0) { arrow(CX + CS * .5, YU + 74, CX + 14, YU + 74, { c: K.w, w: 5, h: 18, p: one }); arrow(CX + CS * .5, YU + 74, CX + CS - 14, YU + 74, { c: K.w, w: 5, h: 18, p: one }); num('1', CX + CS / 2, YU + 60, 62, { al: 'c', p: one }); } if (oo > 0) { arrow(CX + d2 * .5, YD - 60, CX + 14, YD - 60, { c: K.w, w: 5, h: 18, p: oo }); arrow(CX + d2 * .5, YD - 60, CX + d2 - 14, YD - 60, { c: K.w, w: 5, h: 18, p: oo }); put(M`1/\Pu{\varphi}`, CX + d2 / 2, YD - 78, 62, { al: 'c', p: oo }); }
  if (!b) { wr(A`مشط البلّورة: الأعمدة`, 1850, 330, 76, '110', 'w4', { c: CR }); wr(A`مشط المجال: دورة كاملة للسعة`, 1850, 985, 76, '110', 'w11', { c: '#c99bff' }); wr(A`التقت سنّان`, 700, 985, 76, '110', 'w24', { c: K.y }); return; }
  if (!deaf) { put(M`\Pu{\varphi}=\frac{p}{q}=\frac{3}{8}`, 1850, 296, 74, { al: 'r', p: q('111', 'w4', 1) }); const s = q('111', 'w10', .8); if (s > 0) { line([[CX, YD + 56], [lerp(CX, CX + 8 * CS, s), YD + 56]], { c: K.y, w: 8 }); wr(A`{m|q} من البيوت، و{m|p} من الأمواج`, CX + 4 * CS, YD + 160, 80, '111', 'w11', { al: 'c', c: K.y }); } }
  else { wr(A`عدد أصمّ`, 1850, 330, 88, '111', 'w16', { c: '#c3d2da' }); wr(A`التقيا مرّة، ثمّ لا يلتقيان أبدًا`, 960, 990, 88, '111', 'w17', { al: 'c', c: '#ff8d7a' }); }
};
// ---- 112: the big house ----
const big = () => {
  const n = 8, S = 200, X = 210, Y = 690, p = q('112', 'w3', .8), d = S / ph0; page(0, A`نريد: ما الذي يتكرّر؟`); rrect(X - S / 2 + 14, Y - 190, n * S - 28, 250, 10, 'rgba(255,214,90,.12)', { s: K.y, w: 7, a: p }); if (p > 0) roof(X - S / 2 + 14, X + (n - .5) * S - 14, Y - 190, 120, { p }); for (let i = 0; i < n; i++) { if (i < n - 1) plank(X + i * S, Y, X + (i + 1) * S, Y, { w: 18 }); hut(X + i * S, Y + 28, 1.2); } for (let k = 0; k < 3; k++) { const u = pop('112', 'w9', .3 + k * .15); if (u > 0) out(X - S / 2 + (k + .5) * n * S / 3, Y - 118, 2.4 * Math.min(1, u)); }
  wr(A`{m|q} من البيوت`, 1850, 860, 84, '112', 'w4', { c: CR }); wr(A`{m|p} من كموم الفيض`, 1330, 860, 84, '112', 'w9', { c: '#c99bff' }); wr(A`الأصمّ بلا بيت كبير`, 1850, 1010, 80, '112', 'w21', { c: '#c3d2da' }); wr(A`الخليّة الأوّليّة المغناطيسيّة`, 760, 860, 66, '112', 'w14', { c: K.y }); wr(M`\mathrm{magnetic\ unit\ cell}`, 760, 1000, 66, '112', 'w17', { c: K.c, al: 'r' });
};
// ---- 113-114: a question ----
const ask = () => {
  const n = 5, S = 210, X = 200, Y = 780, an = on('114', -.02), p = q('114', 'w1', .8); page(0, null); wr(A`سؤال`, 1850, 190, 84, '113', .05, { c: K.y }); put(M`\Pu{\varphi}=\frac{2}{5}`, 1840, 450, 144, { al: 'r', p: q('113', 'w2', .9) }); wr(A`كم بيتًا في البيت الكبير؟`, 1850, 660, 72, '113', 'w5', {}); wr(A`كم كمًّا من الفيض فيه؟`, 1850, 780, 72, '113', 'w10', {}); TM(1500, 930, at('113', 'e'), at('114'));
  if (p > 0) { rrect(X - S / 2 + 14, Y - 200, n * S - 28, 262, 10, 'rgba(255,214,90,.12)', { s: K.y, w: 7, a: p }); roof(X - S / 2 + 14, X + (n - .5) * S - 14, Y - 200, 120, { p }); } for (let i = 0; i < n + (an ? 0 : 1); i++) { if (i < n - 1 || (!an && i < n)) plank(X + i * S, Y, X + (i + 1) * S, Y, { w: 18 }); hut(X + i * S, Y + 28, 1.2); } if (an) { for (let k = 0; k < 2; k++) { const u = pop('114', 'w3', .3 + k * .2); if (u > 0) out(X - S / 2 + (k + .5) * n * S / 2, Y - 124, 2.6 * Math.min(1, u)); } wr(A`خمسة بيوت`, 1850, 930, 92, '114', 'w1', { c: K.g }); wr(A`وكمّان`, 1850, 1040, 92, '114', 'w3', { c: K.g }); }
};
export const s1 = [{ n: 'aim', from: '101', f: aim }, { n: 'two', from: '102', f: two }, { n: 'phase', from: '103', f: phase }, { n: 'formula', from: '104', f: formula }, { n: 'choice', from: '105', f: choice }, { n: 'loop', from: '106', f: loop }, { n: 'hero', from: '107', f: hero }, { n: 'one', from: '108', f: one }, { n: 'walk', from: '109', f: walk }, { n: 'combs', from: '110', f: combs }, { n: 'big', from: '112', f: big }, { n: 'ask', from: '113', f: ask }];
