// s3.js: lines 301-307: two halves changed places, only a sign may change, the witness that saw nobody come or go, the order of two fermions, the bill, the half phase of a half, the half that comes to the right pays
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, cl, lerp, io, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { page, wr, pop, fade, cross, tick, linT, w, since, glow, electron, src, whirl, sign, hb, clock, lampOf, blend, SC, PLUS, MINUS, PAIR } from './kit.js';
const G1 = A`نريد: ماذا صار كلّ منهما؟`, G2 = A`نريد: الإشارتين`, G3 = A`نريد: أيّهما تنقلب إشارته؟`;
export const vort = (x, y, R, o = {}) => whirl(x, y, R, { core: .55, rows: [[.80, 10]], L: .32, ...o });
// the places of the two halves on their way round the middle: h = angle that they have turned (counter-clockwise); 1 starts on the left, 2 on the right
export const orbit = (X, Y, R, k, h) => [[X + R * Math.cos(PI + h), Y - R * k * Math.sin(PI + h)], [X + R * Math.cos(h), Y - R * k * Math.sin(h)]];
const ell = (X, Y, R, k, a = 1) => { const g = B.g; g.save(); g.globalAlpha *= a; g.setLineDash([18, 14]); g.strokeStyle = '#5c7a88'; g.lineWidth = 5; g.beginPath(); g.ellipse(X, Y, R, R * k, 0, 0, TAU); g.stroke(); g.restore(); };
// ---- 301 ----
const swapped = () => {
  const t = B.T; page(2, G1, { goalAt: ['301', 'w7'] }); const X = 960, Y = 650, R = 380, k = .5, a = pop('301', 'w4', .5), u = ss(0, 1, linT(w('301', 5), w('301', 6) + .9)), P = orbit(X, Y, R, k, PI * u); if (u > 0) ell(X, Y, R, k);
  [1, 0].forEach(i => { vort(P[i][0], P[i][1], 150 * cl(a)); hb(P[i][0], P[i][1], 74 * a, i + 1, { ny: 2.55, lit: .3 }); }); const c = fade('301', 'w10', .4); [0, 1].forEach(i => put(M`?`, P[i][0] + 120, P[i][1] - 96, 130, { al: 'c', c: K.y, a: c }));
};
// ---- 302: a half is its own opposite: gamma squared is one, so only a sign is free ----
const signs = () => {
  page(2, G2); const X1 = 260, X2 = 860, Y = 600, u = ss(0, 1, linT(w('302', 17), w('302', 22) + .4)), v = ss(0, 1, linT(w('302', 30), w('302', 31) + .5)), a = fade('302', 'w1', .5);
  for (const [x, i] of [[X1, 0], [X2, 1]]) { ring(x, Y, 118, { c: SC[i], w: 6, dash: [18, 13], a }); num(String(i + 1), x, Y + 190, 84, { al: 'c', c: SC[i], a }); }
  const h1 = PI * u, h2 = PI * v, m = (X1 + X2) / 2, R = (X2 - X1) / 2; const E = (a0, h) => line(Array.from({ length: 41 }, (_, i) => [m + R * Math.cos(a0 + h * i / 40), Y - R * .62 * Math.sin(a0 + h * i / 40)]), { c: '#5c7a88', w: 5, dash: [16, 13] }); if (u > 0) E(PI, h1); if (v > 0) E(0, h2);
  hb(m + R * Math.cos(PI + h1), Y - R * Math.sin(PI + h1) * .62, 78, 1, { n: 0, a }); hb(m + R * Math.cos(h2), Y - R * Math.sin(h2) * .62, 78, 2, { n: 0, a });
  if (u >= 1) put(M`s_1`, X2 + 124, Y - 96, 100, { al: 'c', c: K.y, a: fade('302', 'w26', .4) }); if (v >= 1) put(M`s_2`, X1 - 124, Y - 96, 100, { al: 'c', c: K.y, a: fade('302', 'w32', .4) });
  wr(M`\gamma^{2}=1`, 1850, 320, 116, '302', 'w4', { al: 'r' }); const f = fade('302', 'w13', .4); if (f > 0) { put(A`إشارة فقط:`, 1850, 480, 84, { al: 'r', a: f }); sign(1390, 452, 42, 1, { a: fade('302', 'w14', .4) }); sign(1280, 452, 42, -1, { a: fade('302', 'w16', .4) }); }
  wr(M`\gamma_1\;\rightarrow\;\Y{s_1}\,\Pk{\gamma_2}`, 1850, 700, 124, '302', 'w23', { al: 'r' }); wr(M`\Pk{\gamma_2}\;\rightarrow\;\Y{s_2}\,\gamma_1`, 1850, 890, 124, '302', 'w30', { al: 'r' });
};
// ---- 303: the witness: the parity of the pair; the door was shut ----
const witness = () => {
  const t = B.T; page(2, G2); const a = fade('303', 'w4', .5), Y = 640, d = fade('303', 'w11', .6), go = on('303', 'w11') ? t - w('303', 11) : 0, h = PI * Math.min(1, go / 1.6) * 1, X = 640, S = 300;
  if (d < 1) alpha(a * (1 - d), () => { for (const [x, v, n, c] of [[900, 1, A`فيه إلكترون`, 'w6'], [380, 0, A`فارغ`, 'w9']]) { const b = fade('303', c, .4); lampOf(x, 560, 1.35, v, { a: b }); put(n, x, 850, 84, { al: 'c', c: v ? K.y : K.s, a: b }); } });
  if (d > 0) alpha(d, () => { rrect(X - S, Y - S, 2 * S, 2 * S, 30, '#12303c', { s: '#8fb3c4', w: 14 }); const P = orbit(X, Y + 20, 170, .8, h); [1, 0].forEach(i => { vort(P[i][0], P[i][1], 88); hb(P[i][0], P[i][1], 44, i + 1, { n: 0 }); }); rrect(X + S - 30, Y - 100, 46, 220, 8, '#7a4c30', { s: '#c98f5c', w: 6 }); dot(X + S - 14, Y + 14, 9, '#ffd24a');
    const e = fade('303', 'w14', .4); if (e > 0) { electron(X + S + 170, Y + 10, 46, { a: e, look: [-.6, 0] }); cross(X + S + 170, Y + 10, 92, q('303', 'w16', .4)); } });
  wr(A`ندّيّة الزوج {m|\mathcal{P}}`, 1850, 310, 92, '303', 'w4', { c: K.y }); wr(A`لم يدخل أحد`, 1850, 480, 80, '303', 'w14', {}); wr(A`ولم يخرج أحد`, 1850, 610, 80, '303', 'w17', {}); wr(A`بعد الرقصة = قبلها`, 1850, 830, 92, '303', 'w20', { c: K.g });
};
// ---- 304: the order is reversed, two fermions: the product of the signs is minus one ----
const orderPage = () => {
  page(2, G2); const Y = [330, 500, 670]; wr(M`\mathcal{P}=-\ii\,\gamma_1\Pk{\gamma_2}`, 960, Y[0], 116, '304', 'w1', { al: 'c' }); wr(M`\rightarrow\;-\ii\,(\Y{s_1}\Pk{\gamma_2})(\Y{s_2}\gamma_1)=-\ii\,\Y{s_1s_2}\,\Pk{\gamma_2}\gamma_1`, 960, Y[1], 104, '304', 'w8', { al: 'c' }); wr(M`\Pk{\gamma_2}\gamma_1=-\,\gamma_1\Pk{\gamma_2}`, 960, Y[2], 104, '304', 'w13', { al: 'c' });
  wr(A`فرميونان: عكس الترتيب يقلب الإشارة`, 1640, 790, 72, '304', 'w17', { c: K.s }); const z = pop('304', 'w27', .5); if (z > 0) { glow(960, 940, 420, 130, .5 * cl(z), '255,210,74'); } wr(M`\Y{s_1}\,\Y{s_2}=-1`, 960, 975, 160, '304', 'w27', { al: 'c' });
};
// ---- 305: the bill ----
const bill2 = (x, y, s, a) => { if (a <= 0) return; alpha(a, () => group(x, y, s, () => { const P = [[-86, -120], [86, -120], [86, 112]]; for (let i = 0; i < 6; i++) P.push([86 - 14.3 - 28.6 * i, i % 2 ? 112 : 130], [86 - 28.6 * (i + 1), 112]); poly(P.map(([u, v]) => [u + 8, v + 10]), 'rgba(3,8,11,.45)'); poly(P, '#f6f1e2'); for (let i = 0; i < 3; i++) line([[-60, -88 + 22 * i], [60 - 24 * (i % 2), -88 + 22 * i]], { c: '#b9b09a', w: 6 }); line([[-60, -20], [60, -20]], { c: '#8a8168', w: 4, dash: [9, 7] }); line([[-42, 42], [-2, 42]], { c: '#c4362c', w: 13 }); num('1', 32, 74, 96, { al: 'c', c: '#c4362c' }); })); };
const cafe = () => {
  const t = B.T; page(2, G3, { goalAt: ['305', 'w9'] }); const X = 800, Y = 760, g = B.g, e = (x, y, a, b, c) => { g.fillStyle = c; g.beginPath(); g.ellipse(x, y, a, b, 0, 0, TAU); g.fill(); }, a = fade('305', 'w1', .5), pay = fade('305', 'w4', .5), look = on('305', 'w5') ? .8 : 0;
  alpha(a, () => { hb(X - 370, Y - 250, 150, 1, { n: 0, look: [pay ? .7 : .2, .4] }); hb(X + 370, Y - 250, 150, 2, { n: 0, look: [look ? .9 : -.6, look ? -.6 : .3] }); rrect(X - 26, Y + 20, 52, 230, 10, '#5a3a24'); e(X, Y + 250, 150, 30, '#5a3a24'); e(X, Y + 22, 430, 104, '#5a3a24'); e(X, Y, 430, 104, '#a8713f'); e(X, Y - 4, 396, 90, '#bb8450'); for (const s of [-1, 1]) { const x = X + s * 230; e(x, Y + 22, 74, 20, '#e6edf0'); rrect(x - 44, Y - 58, 88, 78, 20, '#f4f6f5'); e(x, Y - 56, 44, 12, '#6b4a33'); ring(x + s * 56, Y - 22, 20, { c: '#f4f6f5', w: 9 }); for (let i = 0; i < 2; i++) { const v = (t * .5 + i * .5) % 1; line(Array.from({ length: 9 }, (_, j) => [x - 12 + 24 * i + 8 * Math.sin(j * .9 + t * 3), Y - 74 - 52 * v - j * 6]), { c: '#e6edf0', w: 4, a: .5 * (1 - v) }); } } });
  bill2(X, Y - 60 - 60 * (1 - pay), 1.0, pay); if (look) wr(A`يبقى كما هو`, X + 560, Y - 390, 92, '305', 'w6', { c: '#ff9fc6', al: 'c' }); if (on('305', 'w9')) put(A`أيّهما؟`, X, 330, 130 * pop('305', 'w9', .5), { al: 'c', c: K.y });
};
// ---- 306: the phase of a half is half the phase of the pairs at its place ----
const dial = (x, y, r, turn, c, a) => clock(x, y, r, 1, TAU * turn - PI / 2, c, { a });
const PH = { X: 640, Y: 430, R: 360 };
const phases = () => {
  page(2, G3); const { X, Y, R } = PH, a = fade('306', 'w1', .5), b = fade('306', 'w13', .5), c2 = fade('306', 'w25', .4), c1 = fade('306', 'w30', .4), L = [X - R, X + R];
  alpha(a, () => { vort(L[0], Y, 136); vort(L[1], Y, 136); hb(L[0], Y, 66, 1, { n: 0, lit: .3 }); hb(L[1], Y, 66, 2, { n: 0, lit: .3 }); }); const p1 = q('306', 'w20', .8);
  if (p1 > 0 && !on('306', 'w30')) arrow(L[0] + 160, Y, lerp(L[0] + 170, L[1] - 150, p1), Y, { c: PAIR, w: 14, h: 44 }); if (on('306', 'w30')) { const p = q('306', 'w30', .8); arrow(L[1] - 160, Y, lerp(L[1] - 170, L[0] + 150, p), Y, { c: PAIR, w: 14, h: 44 }); }
  const D = (x, tp, th, f) => { if (f <= 0) return; dial(x - 110, 750, 88, tp, PAIR, f); dial(x + 110, 750, 88, th, K.y, f); put(A`الأزواج`, x - 110, 910, 60, { al: 'c', c: PAIR, a: f }); put(A`النصف`, x + 110, 910, 60, { al: 'c', c: K.y, a: f }); }; D(L[1], 0, 0, c2); D(L[0], .5 * ss(0, 1, q('306', 'w33', .6)), .25 * ss(0, 1, q('306', 'w36', .6)), c1);
  put(M`0`, L[1], 1040, 92, { al: 'c', a: fade('306', 'w28', .4) }); put(A`ربع دورة`, L[0], 1040, 84, { al: 'c', a: fade('306', 'w36', .4) });
  wr(A`لكلّ نصف طور`, 1850, 310, 88, '306', 'w1', {}); wr(M`\Y{\tfrac{1}{2}}\,\Pu{\varphi}`, 1850, 480, 130, '306', 'w5', { al: 'r' }); wr(A`لأنّ الزوج إلكترونان`, 1850, 630, 76, '306', 'w10', { c: K.s }); wr(A`{m|\Pu{\varphi}}: زاوية السهم من الآخر`, 1850, 800, 72, '306', 'w13', { c: PAIR });
};
// ---- 307: both phases grow by a quarter turn on the way; who comes with the phase that the place asks for? ----
const who = () => {
  page(2, G3); const { X, Y, R } = PH, u = ss(0, 1, linT(w('307', 2), w('307', 10) + .4)), h = PI * u, yy = 500, P = orbit(X, yy, R, .62, h), L = [X - R, X + R], w2 = fade('307', 'w18', .4), w1 = fade('307', 'w29', .4); ell(X, yy, R, .62);
  const cu = .9; if (u < 1) for (const s of [0, 1]) { const v = PI * s + PI * .35; arrow(X + R * Math.cos(v - .1), yy - R * .62 * Math.sin(v - .1), X + R * Math.cos(v + .1), yy - R * .62 * Math.sin(v + .1), { c: '#8fb3c4', w: 8, h: 34, a: cu }); }
  [1, 0].forEach(i => { const [x, y] = P[i], T = (i ? 0 : .25) + .25 * u; vort(x, y, 128); hb(x, y, 60, i + 1, { n: 0, lit: .3 }); dial(x + 150 * (x < X ? -1 : 1) * 0, y - 192, 62, T, K.y, 1); });
  if (u >= 1) { for (const [x, tw, f, ok] of [[L[0], .25, w2, 1], [L[1], 0, w1, 0]]) { if (f <= 0) continue; put(A`طور المكان`, x, 760, 66, { al: 'c', c: K.s, a: f }); dial(x, 860, 66, tw, '#e6edf0', f); if (ok) tick(x + 150, 860, 84, q('307', 'w18', .5)); else sign(x + 150, 860, 52, -1, { a: fade('307', 'w34', .4) }); } }
  wr(A`كلّ طور يزيد ربع دورة`, 1850, 310, 80, '307', 'w6', { c: K.y }); wr(A`وصل اليسار ومعه ربع`, 1850, 480, 76, '307', 'w11', { c: SC[1] }); wr(A`وصل اليمين ومعه نصف`, 1850, 610, 76, '307', 'w22', {}); wr(A`وطور المكان {m|0}`, 1850, 740, 76, '307', 'w29', { c: K.s }); wr(M`\gamma_1\;\rightarrow\;-\,\Pk{\gamma_2}`, 1850, 900, 104, '307', 'w34', { al: 'r' }); wr(M`\Pk{\gamma_2}\;\rightarrow\;+\,\gamma_1`, 1850, 1040, 104, '307', 'w35', { al: 'r' });
};
export const s3 = [{ n: 'swapped', from: '301', f: swapped }, { n: 'signs', from: '302', f: signs }, { n: 'witness', from: '303', f: witness }, { n: 'order2', from: '304', f: orderPage }, { n: 'cafe', from: '305', f: cafe }, { n: 'phases', from: '306', f: phases }, { n: 'who', from: '307', f: who }];
