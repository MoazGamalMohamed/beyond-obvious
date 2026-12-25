// s2c.js: lines 214-222, sixteen tiles, the method of 2005, three hundred thrown materials, the sum over the levels, Schroedinger's equation, the question, the bridge
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect } from 'board'; import sim from 'sim';
import { wr, pop, fade, page, under, view, solid3, football, CUBE, PYR, clock, deg, pageK, grid, roundR, dk, lower, ruled, RA, ca, card, FC, NC, KX, KY, SC, XC } from './kit.js';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), PH = sim.sixteen.phase, FL = sim.sixteen.flux, D1 = 1;
const CK = (i, j) => { const r = ruled(lower(dk(.4 + i * PI / 2, .5 + j * PI / 2, D1)), [[[.8, 0], [.6, 0]]][0]); return [r.a, r.b]; };      // state at a corner of the sixteen tiles

// ---- 214, 215: sixteen tiles ----
const sixteen = () => {
  const t = B.T, sum = on('215', -.02), P = pageK(500, 610, 740, { lab: 0 }), n = 4, s = 740 / n; page(1, sum ? A`نريد: مجموع الدرجات` : A`نريد: أقلّ عدد من البلاط`); P.back(); const g = q('214', 'w6', 1.2, x => x);
  for (let k = 0; k < 16; k++) { const i = k % 4, j = Math.floor(k / 4), c = P.p(i / n, (j + 1) / n), a = sum ? pop('215', .02 + .018 * k, .3) : 0; if (a > 0) { rrect(c[0], c[1], s, s, 0, PH[i][j] < 0 ? K.r : FC, { a: cl(Math.abs(PH[i][j]) / 120, .05, .65) * cl(a) }); deg(PH[i][j], c[0] + s / 2, c[1] + s / 2 + 18, 70 * Math.min(1.1, a), {}); const b = fade('215', 'w4', .5) * (1 - fade('215', 'w8', .4)); if (b > 0) deg(FL[i][j], c[0] + s / 2, c[1] + s / 2 + 72, 42, { c: K.s, a: b }); } } alpha(g, () => grid(P, n)); P.rim(); put(M`k_x`, 930, 1010, 66, { c: KX, al: 'l' }); put(M`k_y`, 82, 285, 66, { c: KY, al: 'r' });
  if (!sum) for (let i = 0; i <= n; i++) for (let j = 0; j <= n; j++) { const a = pop('214', 'w12', .4 + .02 * (i + j)); if (a > 0) { const p = P.p(i / n, j / n), h = CK(i % 4, j % 4); clock(p[0], p[1], 44 * Math.min(1, a), 1, ca(h[0]), K.w); } }
  if (!sum) { num('16', 1430, 560, 260, { al: 'c', c: K.y, p: q('214', 'w7', .7) }); wr(A`لا أكثر`, 1430, 700, 100, '214', 'w10', { al: 'c' }); wr(A`من الأركان وحدها`, 1430, 950, 100, '214', 'w13', { al: 'c', c: K.c }); }
  else { const T0 = w('215', 8), C = [0, 1, 2, 3].map(i => PH[i].reduce((a, b) => a + b)), u = Math.max(0, t - T0); let acc = 0; for (let i = 0; i < 4; i++) { const a = cl((u - i * .55) * 3); if (a > 0) { acc += C[i]; rrect(P.p(i / n, 1)[0] + 5, P.p(0, 1)[1] + 5, s - 10, 740 - 10, 0, null, { s: K.y, w: 7, a: .8 * a * (1 - cl((u - 3.2) * 2)) }); } } if (u > 0) deg(acc, 1430, 560, 230, { c: K.y }); wr(A`دورة واحدة`, 1430, 950, 112, '215', 'e', { al: 'c' }); wr(A`بالرماديّ: الطور الحقيقيّ`, 1430, 720, 66, '215', 'w4', { al: 'c', c: K.s, a: 1 - fade('215', 'w8', .4) }); }
};

// ---- 216: other pieces, the same sum ----
const pieces = () => {
  const t = B.T; page(1, A`نريد: لماذا يكفي هذا؟`); const X = [1560, 960, 360], Y = 470, S = [[FOOTB, 'w5'], [BOXB, 'w7'], [PYRB, 'w8']]; S.forEach(([f, c], i) => { const a = pop('216', c, .5); if (a <= 0) return; f(view(X[i], Y, 190 * Math.min(1, a), .5 * t + i, .38)); num('2', X[i], 800, 150, { al: 'c', c: K.y, p: q('216', i ? c : 'w5', .5) }); });
  card('fukui', 960, 930, 1180, fade('216', 'w12', .5), { rot: 0, sweep: q('216', 'w20', 1.2, x => x) }); put(M`\text{Fukui, Hatsugai, Suzuki 2005}`, 1850, 1062, 40, { al: 'r', c: K.s, a: fade('216', 'w14') });
};
const FOOTB = V => football(V), BOXB = V => solid3(V, CUBE, () => '#e4b85c', { ew: 6, s: .62 }), PYRB = V => solid3(V, PYR, () => '#c98be0', { ew: 6, s: .9 });

// ---- 217: thrown materials ----
const D9 = sim.dice.flatMap(r => r.slice(1).map(c => [r[0], Math.round(c)])), COLN = { 2: K.c, 3: '#86d98f', 4: K.o };
const dice = () => {
  const t = B.T; page(1, A`نريد: أن نختبر البرهان`); const x0 = 180, x1 = 1740, yb = 930, X = c => lerp(x0, x1, (c + 4.5) / 9), T0 = w('217', 2), rate = 105, a = fade('217', 'w1', .4), H = {}, n = Math.floor(Math.max(0, t - T0) * rate); if (a <= 0) return; alpha(a, () => { rrect(x0, 270, x1 - x0, yb - 270, 0, null, { s: '#cfe3ea', w: 5 }); for (let c = -4; c <= 4; c++) { line([[X(c), yb], [X(c), yb - 16]], { c: '#cfe3ea', w: 4 }); if (c < 0) put([M`-1`, M`-2`, M`-3`, M`-4`][-c - 1], X(c), yb + 72, 66, { al: 'c', c: K.y }); else num(String(c), X(c), yb + 72, 66, { al: 'c', c: K.y }); } put(M`\Y{C}`, x1 + 60, yb + 72, 90, { al: 'c' }); });
  const W = 17, r = 5.4; D9.forEach(([l, c], i) => { const h = H[c] = (H[c] || 0) + 1, col = (h - 1) % W, row = Math.floor((h - 1) / W), T = T0 + i / rate, u = (t - T) / .6; if (u < 0) return; const yE = yb - 14 - row * 19, y = u < 1 ? lerp(275, yE, u * u) : yE; dot(X(c) + (col - (W - 1) / 2) * 9.2, y, r, COLN[l]); });
  [[2, 'w8', 330], [3, 'w10', 420], [4, 'w12', 510]].forEach(([l, c, y]) => { const b = fade('217', c, .3); if (b > 0) alpha(b, () => { dot(1690, y - 20, 13, COLN[l]); num(String(l), 1655, y, 66, { al: 'r' }); put(A`مستويات`, 1600, y, 56, { c: K.s }); }); }); num(String(Math.min(900, n)), 250, 400, 120, { al: 'l', a: a }); wr(A`مستوى`, 640, 395, 72, '217', 'w14', { c: K.s });
};

// ---- 218: what one level wins the next one loses ----
const zeroSum = () => {
  const t = B.T; page(1, A`نريد: مجموع المستويات`); const f = (i, x, d) => lerp(830, 360, i / 2) + 46 * Math.sin(x / 900 * TAU + i * 1.5) * (i === 1 ? -1 : 1), x0 = 130, x1 = 1030, ev = [[w('218', 13), 0, 1], [w('218', 16) + .3, 1, 1]], C = [0, 0, 0]; if (t > w('218', 14)) { C[0] += 1; C[1] -= 1; } if (t > w('218', 17)) { C[1] -= 1; C[2] += 1; }
  const col = [K.w, K.c, K.o]; for (let i = 0; i < 3; i++) line(Array.from({ length: 81 }, (_, j) => [x0 + j / 80 * (x1 - x0), f(i, j / 80 * 900)]), { c: col[i], w: 11, p: q('218', .02 + .04 * i, .7) }); ev.forEach(([T, i], k) => { const u = (t - T) / .8; if (u < 0) return; const x = k ? 700 : 420, a = [x0 + x, f(i, x)], b = [x0 + x, f(i + 1, x)]; line([a, b], { c: K.y, w: 5, dash: [16, 12], a: .7 }); if (u < 1.2) { const s = io(cl(u)); dot(a[0], lerp((a[1] + b[1]) / 2, a[1], s), 24, K.y); dot(a[0], lerp((a[1] + b[1]) / 2, b[1], s), 24, K.r); } });
  const lab = C.map(v => v > 0 ? '+' + v : v), a = fade('218', 'w4', .4); C.forEach((v, i) => { const y = lerp(860, 390, i / 2); if (v < 0) put(v === -1 ? M`-1` : M`-2`, 1240, y, 130, { al: 'c', c: K.y, a }); else num(v ? '+' + v : '0', 1240, y, 130, { al: 'c', c: K.y, a }); }); line([[1150, 905], [1330, 905]], { c: K.s, w: 5, a }); num('0', 1240, 1030, 140, { al: 'c', c: K.w, a: fade('218', 'w7', .4) }); wr(A`المجموع`, 1100, 1020, 84, '218', 'w4', { c: K.s }); wr(A`الخلط بين جارين`, 1850, 480, 80, '218', 'w9', {}); wr(A`يربح واحد`, 1850, 640, 88, '218', 'w14', { c: K.y }); wr(A`ويخسر الآخر`, 1850, 765, 88, '218', 'w16', { c: K.r });
};

// ---- 219: only the equation of motion ----
const LP = sim.led.map(l => l.phases.flat().map(v => v * PI / 180));
const led = () => {
  const t = B.T, P = pageK(480, 610, 720), n = 8, s = 90, T0 = w('219', 6), T1 = w('219', 15), T2 = w('219', 19), k = 64 * cl((t - T0) / (T2 - .3 - T0)), K0 = Math.floor(k); page(1, A`نريد: أن نسأل المعادلة وحدها`); P.back(); for (let m = 0; m < Math.min(64, k); m++) { const j = Math.floor(m / n), i = j % 2 ? n - 1 - m % n : m % n, c = P.p(i / n, (j + 1) / n), v = LP[0][i * n + j]; rrect(c[0], c[1], s, s, 0, v < 0 ? K.r : FC, { a: cl(.12 + Math.abs(v) * 1.2, 0, .85) * cl(k - m) }); } grid(P, n, { a: .6 }); P.rim();
  if (K0 < 64 && t > T0 - .3) { const j = Math.floor(K0 / n), i = j % 2 ? n - 1 - K0 % n : K0 % n, c = P.p(i / n, (j + 1) / n), u = (k - K0) * 4, e = Math.floor(u), h = u - e, Q = [[0, s], [s, s], [s, 0], [0, 0], [0, s]]; rrect(c[0], c[1], s, s, 0, null, { s: K.w, w: 6 }); dot(c[0] + lerp(Q[e][0], Q[e + 1][0], h), c[1] + lerp(Q[e][1], Q[e + 1][1], h), 16, SC); }
  const ac = l => { let a = 0; for (let m = 0; m < Math.min(64, k); m++) { const j = Math.floor(m / n), i = j % 2 ? n - 1 - m % n : m % n; a += LP[l][i * n + j] * cl(k - m); } return a; }; [[1500, 0, 'w19', K.w], [1130, 1, 'w22', K.c]].forEach(([x, l, cc, col]) => { const f = ac(l), R = 165; clock(x, 560, R, .93, f, col, { a: fade('219', 'w6', .4) }); if (Math.abs(f) > .02) line(Array.from({ length: 121 }, (_, i) => { const g = f * i / 120, r = R * (.36 + .13 * Math.abs(g) / TAU); return [x - r * Math.sin(g), 560 - r * Math.cos(g)]; }), { c: FC, w: 12 }); put(l ? A`المستوى {m|2}` : A`المستوى {m|1}`, x, 830, 72, { al: 'c', c: col, a: fade('219', 'w6') }); if (l) put(M`-2`, x, 1000, 150, { al: 'c', c: K.y, p: q('219', cc, .5) }); else num('+1', x, 1000, 150, { al: 'c', c: K.y, p: q('219', cc, .5) }); });
  wr(A`معادلة شرودنغر`, 1850, 330, 84, '219', 'w3', { c: K.y });
};

// ---- 220, 221: the last tile ----
const ask14 = () => {
  const t = B.T, ans = on('221', -.02), P = pageK(500, 610, 740), n = 4, s = 740 / n; page(1, A`سؤال: وقفة قصيرة`); P.back(); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) { const last = i === 3 && j === 3, c = P.p(i / n, (j + 1) / n), v = PH[i][j]; if (!last) { rrect(c[0], c[1], s, s, 0, v < 0 ? K.r : FC, { a: cl(Math.abs(v) / 120, .05, .65) }); deg(v, c[0] + s / 2, c[1] + s / 2 + 24, 70, {}); } else { rrect(c[0] + 5, c[1] + 5, s - 10, s - 10, 0, ans ? K.r : null, { s: K.y, w: 9, a: ans ? .9 : .6 + .4 * Math.sin(t * 4) }); if (ans) deg(-14, c[0] + s / 2, c[1] + s / 2 + 24, 78 * Math.min(1.2, pop('221', 'w1')), { c: K.w }); else put(A`؟`, c[0] + s / 2, c[1] + s / 2 + 42, 130, { al: 'c', c: K.y, a: fade('220', 'w10') }); } } grid(P, n); P.rim();
  wr(A`خمس عشرة بلاطة`, 1430, 350, 88, '220', 'w2', { al: 'c' }); deg(374, 1430, 530, 180, { c: K.w, p: q('220', 'w6', .7) }); if (!ans) wr(A`كم الأخيرة؟`, 1430, 830, 130, '220', 'w12', { al: 'c', c: K.y }); else { deg(-14, 1430, 730, 180, { c: K.r, p: q('221', 'w1', .5) }); line([[1230, 775], [1630, 775]], { c: K.s, w: 6, p: q('221', 'w3', .3) }); deg(360, 1430, 945, 180, { c: K.y, p: q('221', 'w4', .4) }); }
  const a = at('220', 'e') + .1, b = at('221') - .1; if (t > a && t < b) arc(1430, 990, 40, PI / 2 - TAU * (1 - (t - a) / (b - a)), PI / 2, { c: K.s, w: 10 });
};

// ---- 222: where are they? ----
const bridge2 = () => {
  const t = B.T; page(2, A`نريد: أن نرى الدورات`); [1540, 960, 380].forEach((x, k) => { const f = k * TAU * io(linT(at('222') + .2, at('222') + 1.4 + .4 * k)), R = 165; clock(x, 500, R, .93, f, K.w); if (k) line(Array.from({ length: 121 }, (_, i) => { const g = f * i / 120, r = R * (.34 + .13 * g / TAU); return [x - r * Math.sin(g), 500 - r * Math.cos(g)]; }), { c: FC, w: 12 }); num(String(k), x, 790, 130, { al: 'c', c: NC }); }); wr(A`أين مكانها على الصفحة؟`, 960, 985, 130, '222', 'w7', { al: 'c', c: K.y });
};
export const s2c = [{ n: 'sixteen', from: '214', f: sixteen }, { n: 'pieces', from: '216', f: pieces }, { n: 'dice', from: '217', f: dice }, { n: 'zeroSum', from: '218', f: zeroSum }, { n: 'led', from: '219', f: led }, { n: 'ask14', from: '220', f: ask14 }, { n: 'bridge2', from: '222', f: bridge2 }];
