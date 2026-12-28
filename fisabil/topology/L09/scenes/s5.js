// s5.js: lines 501-509, step 5: how much charge? two rules, the count on one atom, half an electron that nobody broke, a family with two and a half children
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect, clip, wd, rng } from 'board';
import { paid, page, wr, pop, fade, term, tick, cross, hang, atom, bridge, dancer, clock, plotBox, card, electron, glow, debt, TM, IN, OUT, HC, AA, BB, WOOD, RS, DL, SEA, SKIN, gapBox, handOf, linT, w, seq, src } from './kit.js'; import { lonely } from './s4.js';
export const G5 = A`نريد: كم يحمل السوليتون من الشحنة؟`, UP = K.y;
// one atom as a glass for one electron: slices from below [share, colour, strength]; x = middle, y = floor, H = height of one electron
export const glass = (x, y, W, H, S, a = 1) => { if (a <= 0) return; alpha(a, () => { let v = 0; for (const [h, c, p] of S) { if (h * p > .002) rrect(x - W / 2, y - H * (v + h * p), W, H * h * p, 0, c); v += h * p; } line([[x - W / 2, y - H - 14], [x - W / 2, y], [x + W / 2, y], [x + W / 2, y - H - 14]], { c: '#cfe3ea', w: 6 }); }); };
const slices = (n, seed, c0, c1) => { const r = rng(seed), v = Array.from({ length: n }, () => .4 + r()), s = v.reduce((a, b) => a + b, 0); return v.map((x, i) => [x / s, i % 2 ? c0 : c1]); };
// ---- 501: one kind of electrons ----
const kind = () => { page(4, G5); const t = B.T, p = linT(w('501', 11), w('501', 18) + .2); for (let i = 0; i < 6; i++) { const x = 230 + i * 290, s = back(cl(p * 7 - i)); if (s <= 0) continue; const y = 730 - 12 * Math.abs(Math.sin(t * 1.6 + i)); electron(x, y, 92 * Math.min(s, 1.04), { look: [0, -.2], scarf: null }); arrow(x, y - 112, x, y - 262, { c: UP, w: 17, h: 50, p: cl(p * 7 - i - .3) }); } wr(A`نوع واحد: اللفّ إلى الأعلى`, 1850, 370, 104, '501', 'w13', { c: UP }); wr(A`كم شحنة حول السوليتون؟`, 1850, 1000, 104, '501', 'w6', { c: K.y }); };
// ---- 502: the first rule ----
const Fo = M`\sum_i\,|\psi_i(j)|^2=1`, SL = slices(9, 4, '#9cc3d3', '#d7e8ef');
const rule1 = () => {
  page(4, G5); const p = linT(w('502', 3), w('502', 12)), X = 330, Y = 930, H = 480; wr(A`القاعدة الأولى`, 1850, 340, 104, '502', .02, { c: K.y }); glass(X, Y, 200, H, SL.map(([h, c], i) => [h, c, cl(p * 9 - i)]), 1); atom(X, Y + 58, 34, 2); put(M`1`, X - 140, Y - H + 24, 90, { al: 'r', c: K.y, p: q('502', 'w12', .5) }); line([[X - 126, Y - H], [X + 126, Y - H]], { c: K.y, w: 6, dash: [16, 12], p: q('502', 'w12', .5) }); wr(A`جزء من كلّ مقعد`, 480, 440, 80, '502', 'w5', { al: 'l', c: SEA });
  wr(Fo, 1850, 650, 144, '502', 'w17', { al: 'r', d: 2 }); const x = 1850 - wd(Fo, 144); hang(Fo, x, 650, 144, [5, 7], A`المقعد {m|i} على الذرّة {m|j}`, '502', 'w18', { c: '#dfe9ed', dy: 92 }); wr(A`كلّ المقاعد ممتلئة: إلكترون على كلّ ذرّة`, 1850, 960, 74, '502', 'w3', {});
};
// ---- 503: the second rule ----
const rule2 = () => {
  page(4, G5); const t = B.T, f = io(linT(w('503', 14), w('503', 16) + .3)), X = [330, 560, 790, 1020], V = [.9, .62, .74, .5], Y0 = 640; wr(A`القاعدة الثانية: التناظر الكيراليّ`, 1850, 340, 100, '503', .02, { c: K.y }); line([[210, Y0], [1140, Y0]], { c: '#8fd0ff', w: 9, a: .8 }); const a1 = fade('503', 'w5', .4), a2 = fade('503', 'w7', .4); X.forEach((x, i) => { handOf(x, Y0 - 130, 84, V[i], i % 2 ? BB : K.w, { a: a1 }); if (a2 > 0) handOf(x, Y0 + 130, 84, i % 2 ? -V[i] : V[i], i % 2 ? BB : K.w, { a: a2 }); });
  put(A`حالة`, 150, Y0 - 104, 78, { al: 'c', a: a1 }); put(A`صورتها`, 140, Y0 + 156, 78, { al: 'c', c: '#8fd0ff', a: a2 }); const g = q('503', 'w9', 1); X.forEach((x, i) => { const h = 150 * V[i] ** 2 * g; if (h > 0) for (const k of [0, 1]) rrect(x - 44 + k * 48, 1010 - h, 40, h, 4, k ? '#8fd0ff' : SEA); }); put(A`الاحتمالات`, 140, 1005, 72, { al: 'c', c: K.s, p: g }); wr(M`(-a)^2=a^2`, 1850, 650, 122, '503', 'w14', { al: 'r' }); wr(A`الاحتمالان متساويان`, 1850, 850, 92, '503', 'w8', {});
};
// ---- 504: without a soliton ----
const half0 = () => {
  page(4, G5); const p = q('504', 'w6', 1.1), n = 6; for (let i = 0; i < n; i++) { const x = 210 + i * 200; glass(x, 880, 130, 430, [[.5, SEA, cl(p * 1.6 - i * .1)]], fade('504', .02)); atom(x, 930, 30, i % 2); } line([[110, 880 - 215], [1310, 880 - 215]], { c: K.y, w: 6, dash: [18, 12], p: q('504', 'w13', .9) }); put(M`\tfrac12`, 1350, 712, 130, { al: 'l', c: K.y, p: q('504', 'w16', .6) }); wr(A`لا سوليتون: على كلّ ذرّة نصف إلكترون`, 1850, 350, 84, '504', 'w13', {}); wr(A`التعادل`, 1850, 890, 116, '504', 'w20', { c: K.g });
};
// ---- 505-506: with the soliton, its level empty ----
const Fn = M`n_j+n_j+\Rd{p_j}=1`, F2 = M`n_j=\tfrac12-\tfrac12\,\Rd{p_j}`, F3 = M`\sum_j\Rd{p_j}=1`;
const count = () => {
  page(4, G5); const two = on('506', -.02), X = 270, Y = 930, H = 520, pj = .36, nj = (1 - pj) / 2, a = q('505', 'w10', .6), b = q('505', 'w14', .6), c = q('505', 'w17', .6); glass(X, Y, 200, H, [[nj, SEA, a], [pj, RS, c], [nj, '#f0cf6a', b]], 1); atom(X, Y + 56, 34, 0); put(M`n_j`, X + 130, Y - H * nj / 2 + 24, 92, { al: 'l', c: SEA, p: a }); put(M`\Rd{p_j}`, X + 130, Y - H * .5 + 24, 92, { al: 'l', p: c }); put(M`n_j`, X + 130, Y - H * (1 - nj / 2) + 24, 92, { al: 'l', c: '#f0cf6a', p: b }); put(M`1`, X - 130, Y - H + 24, 84, { al: 'r', c: K.y, p: q('505', 'w21', .5) });
  put(A`المقاعد الدنيا`, X + 230, Y - H * nj / 2 + 24, 70, { al: 'l', c: SEA, p: a }); put(A`حالة الوسط`, X + 230, Y - H * .5 + 24, 70, { al: 'l', c: RS, p: c }); put(A`صورها فوق`, X + 230, Y - H * (1 - nj / 2) + 24, 70, { al: 'l', c: '#f0cf6a', p: b });
  wr(Fn, 1850, 430, 128, '505', 'w10', { al: 'r', d: 4 }); if (!two) wr(A`مستواه فارغ`, 1850, 600, 88, '505', 'w4', { c: RS }); else { wr(F2, 1850, 610, 138, '506', 'w1', { al: 'r', d: 2 }); wr(F3, 1850, 780, 92, '506', 'w16', { al: 'r' }); wr(A`ينقص نصف إلكترون!`, 1850, 1030, 104, '506', 'w23', { c: K.y }); }
};
// ---- 507-508: nobody broke an electron ----
const sea = () => {
  page(4, G5); const t = B.T, two = on('508', -.02), p = linT(w('507', 6), w('507', 18) + .3), Y = gapBox(200, 310, 640, 620, [[0, 1, 0]], {}), x = 520, u1 = io(cl(p * 2)), u2 = io(cl(p * 2 - 1)); for (const [k, u, c] of [[-1, u1, SEA], [1, u2, '#f0cf6a']]) { const y0 = Y(k) - k * 46, y1 = Y(0) - k * 8; const xk = x + k * 88; rrect(xk - 78, k < 0 ? Y(-1) + 12 : Y(1) - 88, 156, 76, 8, '#0f1c23', { a: u }); if (u > 0) { const yk = lerp(y0, Y(0), u); rrect(xk - 78, yk - 38, 156, 76, 8, c); put(M`\tfrac12`, xk, yk + 22, 66, { al: 'c', c: '#16232b' }); } }
  if (!two) { wr(A`عددنا فقط!`, 1850, 390, 120, '507', 'w4', { c: K.y }); wr(A`نصف من المقاعد المشغولة تحتها`, 1850, 560, 66, '507', 'w8', { c: SEA }); wr(A`ونصف من المقاعد الفارغة فوقها`, 1850, 680, 66, '507', 'w14', { c: '#f0cf6a' }); term(A`الشحنة الكسريّة`, A`fractional charge`, 1850, 1020, 108, '507', 'w22', { id2: '9507', f2: 0 }); }
  else { const e = back(linT(w('508', 4), w('508', 5) + .2)); dot(x, lerp(230, Y(0), cl(e)), 30, '#5cc8ea', { glow: 1 }); wr(A`مستوى فارغ`, 1850, 430, 88, '508', .02, { c: K.s }); put(M`-\tfrac12`, 1250, 450, 150, { al: 'c', c: K.s }); wr(A`فيه إلكترون واحد`, 1850, 730, 88, '508', 'w4', { c: '#7fd6f2' }); put(M`+\tfrac12`, 1250, 750, 170, { al: 'c', c: K.y, p: q('508', 'w8', .6) }); arrow(1250, 500, 1250, 600, { c: K.w, w: 9, h: 28, p: q('508', 'w6', .5) }); }
};
// ---- 509: two and a half children ----
const family = () => {
  page(4, G5); const t = B.T, y = 960, half = q('509', 'w7', .6); const P = [[190, 2.7, '#7fb0c9', 0], [400, 2.55, '#e7b0c4', 1], [590, 1.7, '#f0cf6a', 0], [750, 1.55, '#a6d8a8', 1]]; P.forEach(([x, s, c, k], i) => { const p = pop('509', i < 2 ? 'w5' : 'w6', .4 + i * .05); if (p > 0) dancer(x, y, s * Math.min(1.03, p), { c, scarf: k ? '#d98aa6' : null, lean: .02 * Math.sin(t * 1.6 + i), look: [Math.sin(t + i), 0] }); }); if (half > 0) { B.g.save(); B.g.beginPath(); B.g.rect(800, 500, 104, 600); B.g.clip(); dancer(904, y, 1.5 * half, { c: '#c7a2ff' }); B.g.restore(); line([[904, 690], [904, 975]], { c: K.w, w: 6, dash: [14, 12], a: half }); }
  put(M`2\tfrac12`, 1500, 480, 200, { al: 'c', c: K.y, p: half }); wr(A`طفل في المتوسّط`, 1500, 690, 96, '509', 'w8', { al: 'c' }); cross(962, 800, 110, q('509', 'w10', .6)); wr(A`ونصفنا؟ متوسّط مثله؟`, 1850, 990, 108, '509', 'w15', { c: RS });
};
export const s5a = [{ n: 'kind', from: '501', f: kind }, { n: 'rule1', from: '502', f: rule1 }, { n: 'rule2', from: '503', f: rule2 }, { n: 'half0', from: '504', f: half0 }, { n: 'count', from: '505', f: count }, { n: 'sea', from: '507', f: sea }, { n: 'family', from: '509', f: family }];
