// s1.js: lines 101-110, step 1: dancers, bridges and springs, which states mix, the arrow of a state and its sister, the gap
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip } from 'board';
import { page, wr, pop, fade, term, hang, tick, cross, electron, clock, table, atom, bridge, spring, glow, dance, WOOD, under } from './kit.js';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), DC = K.c;                              // DC = colour of delta
export const G1 = A`نريد: من أغلق الطريق؟`;

// ---- 101: a condition that nobody checked ----
const cond = () => {
  page(0, G1, { goalAt: ['101', 'w4'] }); const n = 9, x0 = 170, d = 197, y = 640, k = q('101', 'w16', 1.2); for (let i = 0; i < n - 1; i++) bridge(x0 + i * d, y, x0 + (i + 1) * d, y, .6, WOOD, { a: fade('101', .02) }); for (let i = 0; i < n; i++) atom(x0 + i * d, y, 46 * pop('101', .02 + .006 * i, .4), 2, { look: [0, -.3] });
  for (let i = 0; i < n - 1; i++) { const p = cl(k * 5 - i * .5); if (p > 0) { const a = x0 + i * d + 8, b = x0 + (i + 1) * d - 8, Y = y - 100, m = (a + b) / 2; arrow(m, Y, lerp(m, a, p), Y, { c: K.c, w: 5, h: 18 }); arrow(m, Y, lerp(m, b, p), Y, { c: K.c, w: 5, h: 18 }); for (const x of [a, b]) line([[x, Y - 26 * p], [x, Y + 26 * p]], { c: K.c, w: 5 }); } }
  wr(A`شرط لم نفحصه`, 1850, 330, 112, '101', 'w12', { c: K.r }); wr(A`مسافات متساوية؟`, 960, 890, 140, '101', 'w19', { al: 'c', c: K.y });
};

// ---- 102: the dancers ----
const DX = Array.from({ length: 8 }, (_, i) => 960 + (i - 3.5) * 222);
const dancers = () => {
  page(0, G1); const t = B.T, a = io(linT(w('102', 8), w('102', 11) + .3)), b = io(linT(w('102', 12), w('102', 14) + .3)), c = io(linT(w('102', 15) - .1, w('102', 17))), sway = .02 * Math.sin(t * 2.2), L = i => { const p = i < 2 ? a : i < 4 ? b : c; return (i % 2 ? -1 : 1) * .17 * p + sway * (1 - p); }, y = 850;
  { const g = B.g, G = g.createLinearGradient(0, 800, 0, 1000); G.addColorStop(0, 'rgba(120,92,62,0)'); G.addColorStop(.25, 'rgba(120,92,62,.55)'); G.addColorStop(1, 'rgba(120,92,62,0)'); g.fillStyle = G; g.fillRect(0, 800, 1920, 200); }
  for (let j = 0; j < 4; j++) { const p = j === 0 ? a : j === 1 ? b : c; glow((DX[2 * j] + DX[2 * j + 1]) / 2, y - 150, 215, 190, .42 * p * fade('102', 'w15', .5)); }
  alpha(fade('102', -.02, .5), () => dance(DX, y, 2.0, L, { look: i => [(i % 2 ? -1 : 1) * (i < 2 ? a : i < 4 ? b : c), 0] })); [1, 2, 3, 4].forEach((n, i) => { const f = ['w9', 'w11', 'w12', 'w14'][i], k = pop('102', f, .4); if (k > 0) num(n, DX[i] + (i % 2 ? -1 : 1) * 30, y - 325, 92 * Math.min(k, 1), { al: 'c', c: K.y }); });
  wr(A`صفّ من الراقصين، يدًا بيد`, 1850, 300, 104, '102', 'w2', {}); term(A`الديمرة`, A`dimerization`, 1850, 430, 92, '102', 'w21', { id2: '9102', f2: 0 }); wr(A`صار الصفّ أزواجًا!`, 960, 1010, 120, '102', 'w15', { al: 'c', c: K.y });
};

// ---- 103: strong, weak, strong, weak ----
const strong = () => {
  page(0, G1); const t = B.T, X = 960, y = 420, n = linT(w('103', 3), w('103', 6)), f = linT(w('103', 9), w('103', 11)), h = 250 - 90 * io(n) + 190 * io(f), one = 1 - fade('103', 'w12', .5), two = fade('103', 'w12', .5);
  alpha(one, () => { const s = lerp(.6, 1.15, io(n)) - .88 * io(f); bridge(X - h, y, X + h, y, s, WOOD, { w: 62 }); atom(X - h, y, 78, 2, { look: [1, 0] }); atom(X + h, y, 78, 2, { look: [-1, 0] }); }); alpha(one, () => { wr(A`تقتربان: يقوى الجسر`, 960, 690, 112, '103', 'w4', { al: 'c' }); wr(A`تبتعدان: يضعف`, 960, 860, 112, '103', 'w10', { al: 'c' }); });
  alpha(two, () => { const N = 10, d = 192, u = 34, x = i => 960 + (i - 4.5) * d + (i % 2 ? -1 : 1) * u, Y = 470; for (let i = 0; i < N - 1; i++) bridge(x(i), Y, x(i + 1), Y, i % 2 ? .22 : 1.1, WOOD, { w: 56 }); for (let i = 0; i < N; i++) atom(x(i), Y, 48, 2);
    ['w14', 'w15', 'w16', 'w17'].forEach((c, i) => { const m = (x(i + 2) + x(i + 3)) / 2; wr([A`قويّ`, A`ضعيف`][i % 2], m, 350, 80, '103', c, { al: 'c', c: i % 2 ? K.s : K.y }); }); const p = q('103', 'w18', .9); put(M`t+\Cy{\delta}`, 620, 760, 140, { al: 'c', p }); put(M`t-\Cy{\delta}`, 1300, 760, 140, { al: 'c', p }); if (p > .5) { arrow(620, 640, (x(2) + x(3)) / 2, 515, { c: K.s, w: 5, h: 20, p: p * 2 - 1 }); arrow(1300, 640, (x(5) + x(6)) / 2, 515, { c: K.s, w: 5, h: 20, p: p * 2 - 1 }); } wr(A`دلتا {m|\Cy{\delta}}: مقدار التغيّر`, 960, 950, 112, '103', 'w19', { al: 'c' }); });
};

// ---- 104: the springs ask for their price ----
const price = () => {
  page(0, G1); const t = B.T, d = 236, u = 44 * (.5 - .5 * Math.cos(Math.max(0, t - w('104', 7)) * 1.7)), x = i => 960 + (i - 3.5) * d + (i % 2 ? -1 : 1) * u, Y = 440, a = fade('104', -.02); for (let i = 0; i < 7; i++) { bridge(x(i), Y, x(i + 1), Y, .62 + (i % 2 ? -1 : 1) * u / 100, WOOD, { a, w: 46 }); spring(x(i) + 12, Y + 88, x(i + 1) - 12, Y + 88, { a: fade('104', 'w3'), h: 20, w: 6, c: i % 2 ? '#ffb27a' : '#7fd0f0' }); } for (let i = 0; i < 8; i++) { if (fade('104', 'w3') > 0) line([[x(i), Y + 40], [x(i), Y + 88]], { c: '#8a99a1', w: 9, a: fade('104', 'w3') }); atom(x(i), Y, 50, 2, { a }); }
  wr(A`للإزاحة طاقة`, 1850, 300, 112, '104', 'w1', { c: K.y }); const hk = fade('1041', -.05); alpha(1 - hk, () => { wr(A`بين كلّ جارين نابض`, 1850, 655, 92, '104', 'w3', {}); const k = q('104', 'w12', 1.2); put(M`\frac{K\,\Cy{\delta}^2}{2\alpha^2}`, 440, 890, 150, { al: 'c', p: k }); wr(A`الطاقة لكلّ ذرّة`, 1850, 805, 92, '104', 'w12', {}); });
  if (hk > 0) { const f = M`\tfrac12\,K\,\Bigl(\frac{\Cy{\delta}}{\alpha}\Bigr)^{2}`, x = 440 - B.wd(f, 150) / 2; put(f, x, 850, 150, { a: hk }); hang(f, x, 850, 150, [0, 2], A`نصف ثابت النابض`, '1041', 'w1', { c: '#ff9a8a', dy: 92, dx: -40, z: 62 }); hang(f, x, 850, 150, [3, 7], A`مربّع الإزاحة`, '1041', 'w4', { c: K.c, dy: 66, dx: 60, z: 66 }); term(A`قانون هوك`, A`Hooke's law`, 1850, 740, 96, '1041', 'w7', { f2: 'w8' }); } wr(A`{m|K} ثابت النابض`, 1850, 922, 78, '104', 'w15', { c: K.s }); wr(A`{m|\alpha} كم يتغيّر الجسر مع المسافة`, 1850, 1030, 78, '104', 'w16', { c: K.s });
};

// ---- 105: which states mix? ----
const who = () => {
  page(0, G1); const t = B.T, X = i => 200 + i * 217, Y = 720, k = fade('105', 'w15', .6); for (let i = 0; i < 7; i++) bridge(X(i), Y, X(i + 1), Y, lerp(.6, i % 2 ? .22 : 1.05, k), WOOD, { w: 48 }); for (let i = 0; i < 8; i++) atom(X(i), Y, 46, 2);
  const p = q('105', 'w12', .8); for (let i = 0; i < 8; i++) { clock(X(i), 540, 74 * cl(p * 2.5 - i * .15), 1, -i * .7 - t * .5, K.w); } for (let i = 0; i < 8; i++) electron(X(i) + 0, Y - 78, 24 * pop('105', 'w5', .4 + .04 * i), { look: [Math.sin(t + i), 0] });
  wr(A`ما الذي ينقص الطاقة؟`, 1850, 300, 112, '105', 'w1', { c: K.y }); wr(A`الإلكترونات`, 1010, 300, 112, '105', 'w5', { c: K.c }); wr(A`أيّ الحالات تقترن؟`, 960, 960, 130, '105', 'w11', { al: 'c' });
};

// ---- 106: half a turn more at every step ----
const sister = () => {
  page(0, G1); const n = 8, X = i => 160 + i * 150, ang = -PI / 4, z = fade('106', 'w21', .5), g1 = 1 - z, dirs = [310, 545, 830]; const g = B.g;
  alpha(g1, () => { for (let i = 0; i < n; i++) { clock(X(i), dirs[0] + 40, 62, 1, i * ang, K.w, { s: cl(q('106', -.02, .8) * 3 - i * .2) }); const s = cl(q('106', 'w' + (3 + Math.min(i, 3)), .4)); if (s > 0) { const c = i % 2 ? '#ff9f8a' : '#8fe0a0'; dot(X(i), dirs[1] + 20, 40 * s, c); put(i % 2 ? M`-` : M`+`, X(i), dirs[1] + 44, 78 * s, { al: 'c', c: '#122' }); } clock(X(i), dirs[2] + 40, 62, 1, i * (ang + PI), K.y, { s: cl(q('106', 'w12', 1.0) * 3 - i * .2) }); } put(M`+`, 58, dirs[1] - 60, 84, { al: 'c', c: K.s, p: q('106', 'w12', .4) }); put(M`=`, 58, dirs[2] - 90, 84, { al: 'c', c: K.s, p: q('106', 'w12', .4) });
    wr(A`زاوية الخطوة {m|q}`, 1850, 370, 92, '106', .02, {}); wr(A`نصف دورة كلّ خطوة`, 1850, 585, 92, '106', 'w7', { c: K.r }); wr(A`صارت {m|\Y{q+\pi}}`, 1850, 890, 100, '106', 'w14', { c: K.y }); });
  alpha(z, () => { const x = 640, y = 620, r = 330, a0 = .9, P = a => [x + r * Math.cos(a), y - r * Math.sin(a)], k = q('106', 'w27', 1.0); ring(x, y, r, { c: '#cfe3ea', w: 9 }); for (let i = 0; i < 20; i++) { const p = P(i / 20 * TAU + .1); dot(p[0], p[1], 9, '#7f97a3'); } const p1 = P(a0), p2 = P(a0 + PI); if (k > 0) { arc(x, y, r * .46, a0, a0 + PI * k, { c: K.r, w: 9 }); line([p1, p2], { c: K.y, w: 9, dash: [20, 14], p: q('106', 'w27', .8) }); } dot(p1[0], p1[1], 30, K.w); dot(p2[0], p2[1], 30 * pop('106', 'w27', .4), K.y); put(M`q`, p1[0] + 50, p1[1] - 26, 110, { p: q('106', 'w21', .4) }); put(M`q+\pi`, p2[0] - 44, p2[1] + 96, 110, { al: 'r', c: K.y, p: q('106', 'w27', .6) }); put(M`\pi`, x - 62, y - 18, 92, { al: 'c', c: K.r, p: q('106', 'w30', .5) });
    wr(A`كلّ حالة تقترن`, 1850, 440, 116, '106', 'w21', {}); wr(A`بأخت واحدة`, 1850, 610, 116, '106', 'w26', { c: K.y }); wr(A`تسبقها بنصف دورة`, 1850, 780, 104, '106', 'w29', { c: K.r }); });
};

// ---- 107: two levels and their mixing: a table, an arrow ----
const levels = (x, W, e, D, o = {}) => { const L = Math.sqrt(e * e + D * D); return L; };
const arrowE = () => {
  page(0, G1); const Y = 600, e = 170, x = 420, a = q('107', 'w6', .5), b = q('107', 'w9', .5), c = q('107', 'w13', .8); line([[120, Y], [760, Y]], { c: K.s, w: 4, dash: [16, 14] }); line([[x - 210, Y + e], [x + 210, Y + e]], { c: K.w, w: 11, p: a }); line([[x - 210, Y - e], [x + 210, Y - e]], { c: K.y, w: 11, p: b }); put(M`-\varepsilon`, x + 240, Y + e + 28, 96, { p: a }); put(M`+\varepsilon`, x + 240, Y - e + 28, 96, { p: b, c: K.y }); if (a > 0) electron(x, Y + e - 40, 32, { look: [0, -.6] });
  if (c > 0) { const s = .5 + .5 * Math.sin(B.T * 3); arrow(x - 90, Y + e - 60 - 0, x - 90, Y + e - 60 - (2 * e - 120) * c, { c: K.c, w: 9, h: 30, a: .6 + .4 * s }); arrow(x + 90, Y - e + 60, x + 90, Y - e + 60 + (2 * e - 120) * c, { c: K.c, w: 9, h: 30, a: 1 - .4 * s }); put(M`\Cy{\eta}`, x, Y + 34, 100, { al: 'c', p: c }); }
  wr(A`الوسط`, 1010, Y + 26, 80, '107', 'w8', { al: 'r', c: K.s }); wr(A`نصف الدورة يقلب إشارة الطاقة`, 1850, 300, 96, '107', 'w1', {}); const k = q('107', 'w15', .9), X = 1530; table(X, 560, 190, { p: k }); const P = [[-1, -1, M`-\varepsilon`], [1, -1, M`\Cy{\eta}`], [-1, 1, M`\Cy{\eta}`], [1, 1, M`\Y{+\varepsilon}`]]; P.forEach(([i, j, m]) => put(m, X + i * 95, 560 + j * 71 + 30, 88, { al: 'c', p: cl(k * 2 - 1) })); const h = q('107', 'w17', .9); if (h > 0) { const s = .62; arrow(X - 60, 985, X - 60 + 260 * s * h, 985, { c: K.c, w: 7, h: 24 }); arrow(X - 60, 985, X - 60, 985 - 340 * s * h, { c: K.w, w: 7, h: 24 }); arrow(X - 60, 985, X - 60 + 260 * s * h, 985 - 340 * s * h, { c: K.o, w: 13, h: 40 }); } wr(A`المتّجه {m|\mathbold{d}} {m|\mathrm{(vector\ d)}}`, 1260, 930, 84, '107', 'w18', { c: K.o });
};

// ---- 108: the triangle ----
const triangle = () => {
  page(0, G1); const t = B.T, X = 250, Y = 860, e = 400, D = 300, a = q('108', 'w5', .7), b = q('108', 'w10', .7), c = q('108', 'w14', .9); line([[X, Y], [X, Y - e * a]], { c: K.w, w: 13 }); line([[X, Y - e], [X + D * b, Y - e]], { c: K.c, w: 13, a: b > 0 ? 1 : 0 }); if (b > 0) rrect(X, Y - e, 40, 40, 0, null, { s: K.s, w: 5, a: b }); arrow(X, Y, X + D * c, Y - e * c, { c: K.o, w: 17, h: 52, a: c > 0 ? 1 : 0 });
  put(M`\varepsilon`, X - 50, Y - e / 2 + 20, 124, { al: 'r', p: a }); put(M`\Cy{\eta}`, X + D / 2, Y - e - 36, 116, { al: 'c', p: b }); put(M`\Or{\sqrt{\varepsilon^2+\eta^2}}`, X + D * .62 + 40, Y - e * .36, 104, { p: c });
  const k = io(linT(w('108', 18), w('108', 21))), y0 = 700, E = 128, L = Math.hypot(E, E * .75), x = 1450; line([[1130, y0], [1850, y0]], { c: K.s, w: 4, dash: [16, 14], a: fade('108', -.02) }); alpha(fade('108', -.02), () => { for (const s of [1, -1]) { line([[x - 190, y0 + s * E], [x + 190, y0 + s * E]], { c: s > 0 ? K.w : K.y, w: 6, a: .35, dash: [18, 14] }); const Y1 = y0 + s * lerp(E, L, k); line([[x - 190, Y1], [x + 190, Y1]], { c: s > 0 ? K.w : K.y, w: 12 }); if (k > .1) arrow(x - 250, y0 + s * E, x - 250, y0 + s * (E + (L - E) * k), { c: K.o, w: 7, h: 22 }); } electron(x, y0 + lerp(E, L, k) - 40, 31, { look: [0, .6] }); });
  wr(A`طول المتّجه وتر المثلّث`, 1850, 300, 100, '108', 'w3', { c: K.o }); wr(A`الدنيا تنزل`, 1850, y0 + 290, 92, '108', 'w18', {}); wr(A`وأختها تصعد`, 1850, y0 - 225, 92, '108', 'w20', { c: K.y });
};

// ---- 109-110: the taken seats go down, the empty ones go up; the gap ----
export const bandGap = (X, Y, W, H, d, n, o = {}) => {                       // energies +-sqrt(cos^2 q + d^2 sin^2 q) in units of 2t; d = delta / t
  const E = k => { const c = Math.cos(k), s = Math.sin(k); return (Math.abs(k) < PI / 2 ? -1 : 1) * Math.sqrt(c * c + d * d * s * s); }, P = (a, b) => Array.from({ length: 61 }, (_, i) => { const k = lerp(a, b, i / 60); return [X + k / PI * W, Y - E(k) * H]; }), e = 1e-4; for (const [a, b, c] of [[-PI, -PI / 2 - e, K.y], [-PI / 2 + e, PI / 2 - e, K.w], [PI / 2 + e, PI, K.y]]) line(P(a, b), { c, w: 7, a: o.a }); if (o.old) line(Array.from({ length: 121 }, (_, i) => { const k = -PI + i / 120 * TAU; return [X + k / PI * W, Y + Math.cos(k) * H]; }), { c: K.s, w: 4, a: .5 * o.old, dash: [12, 12] });
  for (let i = 0; i < n; i++) { const k = -PI + (i + .5) / n * TAU, p = [X + k / PI * W, Y - E(k) * H], f = o.fill ? o.fill(k, i) : Math.abs(k) < PI / 2; if (f) electron(p[0], p[1], o.r ?? 20, { look: [0, .5 * (o.lk ?? 0)] }); else { dot(p[0], p[1], (o.r ?? 20) * .82, '#101c23'); ring(p[0], p[1], (o.r ?? 20) * .8, { c: K.y, w: 4 }); } } return E;
};
const down = () => {
  page(0, G1); const t = B.T, two = on('110', -.03), d = .30 * io(linT(w('109', 6), w('109', 11))) * (1 - .9 * io(linT(at('110'), at('110') + .5)) * (1 - io(linT(w('110', 8) - .1, w('110', 10) + .4)))), X = 640, Y = 610, W = 540, H = 300; line([[X - W - 40, Y], [X + W + 40, Y]], { c: K.s, w: 3, dash: [16, 14] }); bandGap(X, Y, W, H, d, 20, { old: d > .02 ? 1 : 0, lk: 1 }); line([[X - W, Y + H + 60], [X + W, Y + H + 60]], { c: K.s, w: 4 }); for (const [v, m] of [[-1, M`-\pi`], [0, M`0`], [1, M`\pi`]]) { line([[X + v * W, Y + H + 50], [X + v * W, Y + H + 70]], { c: K.s, w: 4 }); put(m, X + v * W, Y + H + 134, 62, { al: 'c', c: K.s }); } put(M`q`, X + W * .5, Y + H + 134, 76, { al: 'c' });
  if (!two) { wr(A`المشغولة: النصف الأدنى`, 1850, 330, 92, '109', 'w2', {}); wr(A`تنزل المشغولة`, 1850, 520, 104, '109', 'w7', {}); wr(A`وتصعد الفارغة`, 1850, 680, 104, '109', 'w10', { c: K.y }); wr(A`المجموع ينقص!`, 1850, 920, 122, '109', 'w12', { c: K.y }); }
  else { const k = q('110', 'w9', .6), x = X + W / 2, h = d * H; if (k > 0) { arrow(x, Y, x, Y - h * k, { c: K.r, w: 9, h: 26 }); arrow(x, Y, x, Y + h * k, { c: K.r, w: 9, h: 26 }); } put(M`4\Cy{\delta}`, 1850, 700, 190, { al: 'r', p: q('110', 'w10', .8) }); wr(A`آخر المشغول`, 1850, 325, 92, '110', 'w2', {}); wr(A`يلامس أوّل الفارغ`, 1850, 455, 92, '110', 'w5', {}); wr(A`الفجوة!`, 1850, 930, 150, '110', 'w13', { c: K.r }); ring(x, Y, 60, { c: K.y, w: 6, p: q('110', 'w5', .6), a: 1 - fade('110', 'w8') }); }
};
export const s1 = [{ n: 'cond', from: '101', f: cond }, { n: 'dancers', from: '102', f: dancers }, { n: 'strong', from: '103', f: strong }, { n: 'price', from: '104', f: price }, { n: 'who', from: '105', f: who }, { n: 'sister', from: '106', f: sister }, { n: 'arrowE', from: '107', f: arrowE }, { n: 'triangle', from: '108', f: triangle }, { n: 'down', from: '109', f: down }];
