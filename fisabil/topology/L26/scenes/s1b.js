// s1b.js: lines 107-113: two thousand trembling dances, one dance bent into its opposite, the phase of an exchange between boson and fermion, a matrix in place of a phase, sock and shoe, two braids and the pull that decides
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, cl, lerp, io, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { page, wr, pop, fade, tick, term, linT, w, since, glow, electron, pole, src, clock, plotBox, TM, SIM, SC, PLUS, MINUS, blend, shade } from './kit.js'; import { cord, spin2 } from './s1.js';
const G5 = A`نريد: أن نختبر العدد`, G6 = A`نريد: أين يُكتب العدد؟`, G7 = A`نريد: رقصة تحسب`, G8 = A`نريد: أيّ الضفيرتين تنحلّ؟`, DN = SIM.dance;
// ---- 107: two thousand random dances; the turn of the arrow comes out whole ----
const plane2 = (X, Y, R, a) => alpha(a, () => { rrect(X - R - 40, Y - R - 40, 2 * R + 80, 2 * R + 80, 22, 'rgba(18,48,60,.62)', { s: '#3d5a67', w: 4 }); line([[X - R, Y], [X + R, Y]], { c: K.d, w: 3 }); line([[X, Y - R], [X, Y + R]], { c: K.d, w: 3 }); });
const NS = [-3, -1, 1, 3];
const random = () => {
  const t = B.T; page(0, G5); const X = 560, Y = 596, R = 330, a = fade('107', 'w3', .5), t0 = w('107', 3), t1 = at('108', 'w5'), p = cl((t - t0) / (t1 - t0)), W = DN.ways, m = .55, k = Math.max(0, Math.floor((t - t0) / m)), u = cl(((t - t0) - k * m) / (m * .82)), d = W[k % W.length], S = 178;
  plane2(X, Y, R, a); alpha(a, () => { clip(X - R - 30, Y - R - 30, 2 * R + 60, 2 * R + 60, () => { for (let j = Math.max(0, k - 5); j < k; j++) { const e = W[j % W.length]; line(e.x.map((x, i) => [X + S * x, Y - S * e.y[i]]), { c: '#8fd0ec', w: 5, a: .10 + .05 * (j - k + 6) }); } if (p < 1) { const n = Math.max(2, Math.round(60 * u) + 1), L = d.x.slice(0, n).map((x, i) => [X + S * x, Y - S * d.y[i]]); line(L, { c: '#8fd0ec', w: 10 }); const e = L[L.length - 1]; arrow(X, Y, e[0], e[1], { c: K.y, w: 10, h: 34 }); } }); pole(X, Y, 1.7); });
  put(A`رأس السهم في السطح`, X, 1044, 64, { al: 'c', c: K.s, a });
  const F = plotBox(1130, 330, 700, 520, [-4, 4], [0, 1800]), tot = Object.values(DN.random).reduce((x, y) => x + y, 0), b = fade('107', 'w7', .5); alpha(b, () => { F.frame({ xt: [-3, -2, -1, 0, 1, 2, 3], yt: [0, 500, 1000, 1500], z: 48, xl: null, yl: null }); NS.forEach(n => { const v = DN.random[String(n)] * p, x = F.x(n), y = F.y(v); rrect(x - 34, y, 68, F.y(0) - y, 0, n > 0 ? '#ffc845' : '#5cc8ea'); if (v >= 1) num(String(Math.round(v)), x, y - 18, 50, { al: 'c', c: K.w }); }); });
  put(M`\Y{n}=\Delta\alpha/\pi`, 1480, 1000, 84, { al: 'c', a: b }); put(A`عدد الرقصات`, 1850, 290, 66, { al: 'r', c: K.s, a: b }); num(String(Math.round(tot * p)), 1500, 290, 80, { al: 'r', c: K.y, a: a });
  if (on('108', 'w3')) { const g = fade('108', 'w5', .5); NS.forEach(n => ring(F.x(n), F.y(0) + 46, 40, { c: K.y, w: 6, a: g })); }
};
// ---- 108: a dance with three half turns is bent slowly into its opposite ----
const wv = (n, b, k, v) => { const h = PI * n * v, r = 1 + b * Math.sin(k * PI * v); return [r * Math.cos(h), r * Math.sin(h)]; };
const bent = (s, N = 220) => Array.from({ length: N + 1 }, (_, i) => { const v = i / N, a = wv(3, .4, 2, v), b = wv(-3, -.4, 2, v); return [lerp(a[0], b[0], s), lerp(a[1], b[1], s)]; });
const bend = () => {
  const t = B.T; page(0, G5); const X = 560, Y = 640, R = 330, S = 232, s0 = w('108', 13), s1 = w('108', 24), s = cl((t - s0) / (s1 - s0)), P = bent(s), J = DN.jumps, hot = Math.max(...J.map(j => Math.exp(-(((s - j) / .035) ** 2)))), n = DN.n[Math.min(120, Math.round(120 * s))];
  plane2(X, Y, R, 1); clip(X - R - 36, Y - R - 36, 2 * R + 72, 2 * R + 72, () => { line(P.map(([x, y]) => [X + S * x, Y - S * y]), { c: '#8fd0ec', w: 9 }); [[0, K.w], [P.length - 1, K.w]].forEach(([i, c]) => dot(X + S * P[i][0], Y - S * P[i][1], 13, c)); }); if (hot > .02 && s > 0 && s < 1) glow(X, Y, 200, 200, .9 * hot, '255,111,97'); pole(X, Y, 1.7); if (hot > .3 && s > 0 && s < 1) ring(X, Y, 62, { c: MINUS, w: 8, a: hot });
  put(M`\Y{n}=`, X - R - 10, Y - R + 62, 92, { al: 'l' }); num(n > 0 ? '+' + n : '−' + -n, X - R + 14 + B.wd(M`\Y{n}=`, 92), Y - R + 62, 104, { al: 'l', c: K.y });
  const F = plotBox(1180, 236, 650, 300, [0, 1], [-4, 4]), H = plotBox(1180, 650, 650, 270, [0, 1], [0, 1.2]), i1 = Math.round(120 * s), seg = f => DN.s.slice(0, i1 + 1).map((x, i) => [F.x(x), f(i)]);
  F.frame({ xt: [], yt: [-3, -1, 1, 3], z: 46, xl: null, yl: null }); H.frame({ xt: [0, 1], yt: [0, 0.5, 1], z: 46, xl: null, yl: null });
  J.forEach((j, i) => { if (s >= j) { line([[F.x(j), F.y(-4)], [F.x(j), F.y(4)]], { c: MINUS, w: 4, dash: [12, 10], a: .8 }); line([[H.x(j), H.y(0)], [H.x(j), H.y(1.2)]], { c: MINUS, w: 4, dash: [12, 10], a: .8 }); ring(H.x(j), H.y(0), 17 + 10 * fade('108', 'w25', .5), { c: MINUS, w: 7 }); } });
  if (i1 > 0) { line(seg(i => F.y(DN.n[i])), { c: K.y, w: 11 }); line(DN.s.slice(0, i1 + 1).map((x, i) => [H.x(x), H.y(DN.d[i])]), { c: '#8fd0ec', w: 9 }); }
  put(M`\Y{n}`, 1212, 512, 76, { al: 'l' }); put(A`أقرب مسافة`, 1810, 718, 60, { al: 'r', c: '#8fd0ec' }); put(A`مقدار الثني`, 1505, 1034, 60, { al: 'c', c: K.s });
  if (on('108', 'w20')) wr(A`ثلاث قفزات`, 1810, 298, 66, '108', 'w21', { c: MINUS });
};
// ---- 109: with one state only the phase can change: theta for every exchange ----
const phase = () => {
  const t = B.T; page(0, G6, { goalAt: ['109', 'w1'] }); const X = 700, Y = 800, R = 440, a = fade('109', 'w5', .5), th = .62 * ss(0, 1, linT(w('109', 14), w('109', 18) + .4)), sw = on('109', 'w23') ? PI * .5 * (1 - Math.cos((t - w('109', 23)) * 1.25)) : null, u = sw ?? (on('109', 'w21') ? lerp(0, PI, io(q('109', 'w21', .7))) : on('109', 'w19') ? lerp(th, 0, io(q('109', 'w19', .6))) : th), g = B.g;
  if (a > 0) alpha(a, () => { if (sw != null) { const k = fade('109', 'w23', .6); g.fillStyle = 'rgba(180,140,255,.16)'; g.globalAlpha *= k; g.beginPath(); g.moveTo(X, Y); g.arc(X, Y, R, PI, TAU); g.fill(); } }); alpha(a, () => {
    arc(X, Y, R, 0, PI, { c: '#8fb3c4', w: 8 }); line([[X - R - 40, Y], [X + R + 40, Y]], { c: '#8fb3c4', w: 5 }); for (let i = 0; i <= 12; i++) { const h = PI * i / 12, l = i % 6 ? 22 : 40; line([[X + (R - l) * Math.cos(h), Y - (R - l) * Math.sin(h)], [X + R * Math.cos(h), Y - R * Math.sin(h)]], { c: '#8fb3c4', w: 5 }); }
    if (u > .02) { arc(X, Y, 150, 0, u, { c: K.o, w: 9 }); } arrow(X, Y, X + (R - 26) * Math.cos(u), Y - (R - 26) * Math.sin(u), { c: K.w, w: 14, h: 46 }); dot(X, Y, 16, K.w); if (u > .3) put(M`\Or{\theta}`, X + 208 * Math.cos(u / 2), Y - 208 * Math.sin(u / 2) + 26, 88, { al: 'c' }); });
  const b = pop('109', 'w19', .5), f = pop('109', 'w21', .5); if (b > 0) { put(M`0`, X + R + 62, Y + 24, 96, { al: 'l', c: '#7fe0a0', a: cl(b) }); put(A`البوزون`, X + R + 40, Y + 130, 80, { al: 'c', c: '#7fe0a0', a: cl(b) }); put(M`\mathrm{Boson}`, X + R + 40, Y + 214, 62, { al: 'c', c: K.c, a: cl(b) }); }
  if (f > 0) { put(M`\pi`, X - R - 62, Y + 24, 96, { al: 'r', c: '#5cc8ea', a: cl(f) }); put(A`الفرميون`, X - R - 30, Y + 130, 80, { al: 'c', c: '#5cc8ea', a: cl(f) }); put(M`\mathrm{Fermion}`, X - R - 30, Y + 214, 62, { al: 'c', c: K.c, a: cl(f) }); }
  wr(A`لا يتغيّر إلّا الطور`, 1850, 290, 88, '109', 'w10', {}); wr(M`\psi\;\rightarrow\;e^{\ii\Y{n}\Or{\theta}}\,\psi`, 1850, 470, 116, '109', 'w14', { al: 'r' }); wr(A`كلّ تبادل: {m|\Or{\theta}}`, 1850, 620, 84, '109', 'w16', { c: K.o }); wr(A`على السطح: كلّ زاوية!`, 1850, 780, 88, '109', 'w23', { c: PLUS }); wr(A`موعدها المحاضرة 30`, 1850, 930, 72, '109', 'w29', { c: K.s });
};
// ---- 110: more than one state at one energy: the dance leaves a matrix ----
const matrix = () => {
  const t = B.T; page(0, G7); const a = fade('110', 'w8', .5), Y = 700, L = [330, 760], u = ss(0, 1, linT(w('110', 18), w('110', 23) + .2)), P = [Math.cos(.61 * u) ** 2, Math.sin(.61 * u) ** 2], g = B.g;
  arrow(110, 960, 110, 330, { c: K.s, w: 7, h: 28, p: a }); put(A`الطاقة`, 110, 1040, 66, { al: 'c', c: K.s, a });
  alpha(a, () => { for (let i = 0; i < 5; i++) line([[190, 440 - 24 * i], [920, 440 - 24 * i]], { c: '#41718a', w: 7, a: .8 - .13 * i }); L.forEach((x, j) => { line([[x - 150, Y], [x + 150, Y]], { c: SC[j], w: 12 }); const h = 175 * P[j]; rrect(x - 52, Y - 12 - h, 104, h, 8, SC[j], { a: .82 }); }); line([[480, Y], [610, Y]], { c: K.y, w: 5, dash: [12, 10], a: fade('110', 'w14', .4) }); });
  put(M`\psi_1`, L[0], Y + 104, 92, { al: 'c', c: SC[0], a }); put(M`\psi_2`, L[1], Y + 104, 92, { al: 'c', c: SC[1], a }); put(A`طاقة واحدة`, 545, Y + 214, 76, { al: 'c', c: K.y, a: fade('110', 'w14', .4) });
  if (u > 0 && u < 1) for (let i = 0; i < 3; i++) { const v = (u * 1.4 + i * .18) % 1, x = lerp(L[0] + 60, L[1] - 60, v); glow(x, Y - 170 - 120 * Math.sin(PI * v), 44, 44, .5 * Math.sin(PI * v), '255,210,74'); dot(x, Y - 170 - 120 * Math.sin(PI * v), 14, K.y, { a: Math.sin(PI * v) }); }
  wr(A`الطور وحده لا يحسب`, 1850, 290, 88, '110', 'w2', {}); wr(A`من حالة إلى حالة`, 1850, 440, 88, '110', 'w20', { c: '#8fd0ec' }); wr(M`\begin{pmatrix}\psi_1\\ \psi_2\end{pmatrix}\;\rightarrow\;\Y{U}\begin{pmatrix}\psi_1\\ \psi_2\end{pmatrix}`, 1850, 660, 92, '110', 'w24', { al: 'r' }); wr(A`{m|\Y{U}} مصفوفة`, 1850, 850, 96, '110', 'w27', { c: K.y }); wr(A`مثل حلقة ويلسون، المحاضرة 21`, 1850, 990, 70, '110', 'w28', { c: K.s });
};
// ---- 111: first the sock, then the shoe; now the other way round ----
const FOOT = (g, k) => { g.beginPath(); g.moveTo(-46 - k, -210); g.lineTo(-46 - k, -10); g.bezierCurveTo(-62 - k, 50, -64 - k, 92 + k * .6, -30, 100 + k * .7); g.lineTo(118, 100 + k * .7); g.bezierCurveTo(186 + k, 100 + k * .7, 186 + k, 42 - k, 128, 30 - k); g.bezierCurveTo(82, 20 - k, 50 + k, -14 - k, 48 + k, -60); g.lineTo(48 + k, -210); g.closePath(); };
export const foot = (x, y, s, o) => group(x, y, s, () => {
  const g = B.g; g.fillStyle = '#d9a57c'; FOOT(g, 0); g.fill();
  const sock = (k, c, v) => { if (v <= 0) return; g.save(); g.globalAlpha *= v; g.beginPath(); g.rect(-160, -150, 420, 340); g.clip(); g.fillStyle = c; FOOT(g, k); g.fill(); g.strokeStyle = shade(c, .72); g.lineWidth = 6; for (let i = 0; i < 3; i++) { g.beginPath(); g.moveTo(-46 - k, -128 + 17 * i); g.lineTo(48 + k, -128 + 17 * i); g.stroke(); } g.restore(); };
  const shoe = (k, v) => { if (v <= 0) return; g.save(); g.globalAlpha *= v; g.beginPath(); g.moveTo(-58 - k, -34); g.bezierCurveTo(-76 - k, 40, -84 - k, 96, -72 - k, 122 + k); g.lineTo(166 + k, 122 + k); g.bezierCurveTo(200 + k, 116, 196 + k, 44 - k, 130, 26 - k); g.bezierCurveTo(92, 16 - k, 66 + k, -8 - k, 60 + k, -34); g.closePath(); g.fillStyle = '#2f77a8'; g.fill(); g.fillStyle = '#eef2f3'; rrect(-78 - k, 104 + k * .6, 262 + 2 * k, 26, 12, '#eef2f3'); for (let i = 0; i < 3; i++) line([[66 + 22 * i, -4 + 17 * i], [92 + 22 * i, -24 + 17 * i]], { c: '#f4efe0', w: 8 }); g.restore(); };
  if (o.first === 'sock') { sock(7, '#e0574f', o.a); shoe(0, o.b); } else { shoe(0, o.a); sock(22, '#e0574f', o.b); if (o.b > .5) line([[-70, 134], [188, 134]], { c: '#a83d37', w: 8 }); }
});
const order = () => {
  page(0, G7); const s1 = pop('111', 'w6', .5), h1 = pop('111', 'w8', .5), s2 = pop('111', 'w11', .5), h2 = fade('111', 'w12', .8), z = ss(0, 1, q('111', 'w13', .7)), k = lerp(1, .72, z), y = lerp(640, 440, z);
  foot(lerp(1330, 1420, z), y, 1.55 * k, { first: 'sock', a: cl(s1), b: cl(h1) }); if (on('111', 'w11')) foot(lerp(520, 500, z), y, 1.55 * k, { first: 'shoe', a: cl(s2), b: h2 });
  put(A`الجورب ثم الحذاء`, lerp(1370, 1450, z), lerp(960, 690, z), lerp(84, 70, z), { al: 'c', a: fade('111', 'w7', .4) }); put(A`الحذاء ثم الجورب!`, lerp(570, 530, z), lerp(960, 690, z), lerp(84, 70, z), { al: 'c', c: MINUS, a: fade('111', 'w12', .4) });
  wr(M`U_1U_2\;\neq\;U_2U_1`, 960, 850, 130, '111', 'w16', { al: 'c' }); wr(A`الإحصاء غير الآبيليّ`, 1850, 1020, 88, '111', 'w18', { c: K.y }); wr(M`\mathrm{Non\text{-}Abelian\ statistics}`, 90, 1016, 82, '9111', 0, { c: K.c, al: 'l' });
};
// ---- 112, 113: two braids; the front dancer goes to the right (+1) or to the left (-1); pull the ends ----
const T1 = u => ss(.12, .46, u) - ss(.54, .88, u), T2 = u => ss(.12, .46, u) + ss(.54, .88, u);
const pair = (z, p1, p2, o = {}) => {
  cord(1350, 940, 330, 560, .20, p1, { g: u => T1(u) * (1 - z), s: .60, w: 30 }); cord(540, 940, 330, 560, .20, p2, { g: z > 0 ? u => lerp(T2(u), 2 * ss(.5 - .23, .5 + .23, u), z) : T2, r: u => .5 * (1 - .56 * z * Math.exp(-(((u - .5) / .21) ** 2))), s: .60, w: 30, n: 150 });
  put(A`الأولى`, 1850, 330, 84, { al: 'r', a: fade('112', 'w3', .4) }); put(A`الثانية`, 990, 330, 84, { al: 'r', a: fade('112', 'w14', .4) });
};
const ask = () => {
  page(0, G8, { goalAt: ['112', 'w26'] }); const p1 = ss(0, 1, linT(w('112', 5), w('112', 13) + .4)), p2 = ss(0, 1, linT(w('112', 15), w('112', 18) + 1)); pair(0, p1, p2);
  const s = (x, y, d, a) => { arrow(x - 60 * d, y, x + 60 * d, y, { c: K.y, w: 11, h: 34, a }); }; s(1660, 800, 1, fade('112', 'w8', .4)); s(1660, 560, -1, fade('112', 'w13', .4)); s(850, 800, 1, fade('112', 'w16', .4)); s(850, 560, 1, fade('112', 'w18', .4)); TM(130, 220, at("112", "e") - .1, at('113') - .1);
};
const pull = () => {
  page(0, G8); const z = ss(0, 1, linT(w('113', 2), w('113', 4) + .8)); pair(z, 1, 1); const f = z * (1 - ss(0, 1, q('113', 'w12', .6)));
  if (f > 0) for (const x of [1350, 540]) { arrow(x, 250, x, 170, { c: K.g, w: 12, h: 36, a: f }); arrow(x, 1000, x, 1068, { c: K.g, w: 12, h: 36, a: f }); }
  const a = pop('113', 'w5', .5), b = pop('113', 'w9', .5); if (a > 0) { put(M`\Y{n}=0`, 1580, 620, 104 * a, { al: 'l' }); tick(1690, 740, 84, q('113', 'w7', .5)); } if (b > 0) { put(M`\Y{n}=2`, 780, 620, 104 * b, { al: 'l' }); wr(A`لا تنسى!`, 1050, 790, 92, '113', 'w17', { c: K.y }); }
};
export const s1b = [{ n: 'random', from: '107', f: random }, { n: 'bend', from: '108', cue: 'w7', f: bend }, { n: 'phase', from: '109', f: phase }, { n: 'matrix', from: '110', f: matrix }, { n: 'order', from: '111', f: order }, { n: 'ask', from: '112', f: ask }, { n: 'pull', from: '113', f: pull }];
