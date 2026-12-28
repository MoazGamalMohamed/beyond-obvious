// s1.js: lines 101-106: two identical particles change places, the twins and their two photographs, the strands behind the dancers, the arrow from the first to the second, a pole that nobody may cross, line - surface - space
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, cl, lerp, io, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { page, wr, pop, fade, cross, tick, linT, w, since, glow, electron, goat, pole, src, strands, floor, twins, photo, SC, MINUS } from './kit.js';
const G1 = A`نريد: هل يبقى من التبادل أثر؟`, G2 = A`نريد: أن نكتب التبادل`, G3 = A`نريد: عدد الضفيرة`, G4 = A`نريد: أين يوجد هذا العدد؟`;
// two dancers whose arrow (from the first to the second) has turned by PI g(u): the first starts on the left and passes in front when g grows
export const spin2 = (g, r = () => .5) => [0, 1].map(j => u => { const h = PI * (g(u) + (j ? 0 : 1)), l = r(u); return [l * Math.cos(h), -l * Math.sin(h)]; });
// ---- 101: two identical electrons change places ----
const swap = () => {
  const t = B.T; page(0, G1, { goalAt: ['101', 'w8'] }); const X = 960, Y = 640, R = 360, a = pop('101', 'w4', .5), u = ss(0, 1, linT(w('101', 6), w('101', 7) + .9)), h = PI * u;
  if (u > 0) { const g = B.g; g.save(); g.setLineDash([18, 14]); g.strokeStyle = '#5c7a88'; g.lineWidth = 5; g.beginPath(); g.ellipse(X, Y, R, R * .42, 0, 0, TAU); g.stroke(); g.restore(); }
  [0, 1].map(j => { const z = h + j * PI; return [X + R * Math.cos(z), Y - R * .42 * Math.sin(z), Math.sin(z)]; }).sort((p, s) => s[2] - p[2]).forEach(([x, y, d]) => electron(x, y, 118 * a * (1 - .12 * d), { look: [(X - x) / R * .6, 0] }));
  wr(A`جسيمان متطابقان`, 1850, 290, 92, '101', 'w4', {}); const k = fade('101', 'w15', .4); if (k > 0) put(A`أثر؟`, X, Y + 44, 150, { al: 'c', c: K.y, a: k });
};
// ---- 102: the twins; a photograph before and one after ----
const DANCE = u => PI * (.5 * 0 + 3 * u);
const shot = () => { floor(0, 60, 168, .36); twins(0, 60, 168, .36, PI, .56, .62); };
const album = () => {
  page(0, G1); const a = fade('102', 'w2', .5), t0 = w('102', 9), u = ss(0, 1, linT(t0, w('102', 11) + .2)), X = 960, Y = 700, one = on('102', 'w6') ? ss(0, 1, q('102', 'w7', .5)) : 0, two = ss(0, 1, q('102', 'w10', .6)), eqn = pop('102', 'w12', .5), q0 = fade('102', 'w14', .4);
  floor(X, Y, 330, .36, { a }); twins(X, Y, 330, .36, PI + DANCE(u), .56, 1.12, { a, up: u > 0 && u < 1 ? 1 : 0 });
  photo(1610, 560, 400, 330, .05, shot, { a: one, s: lerp(1.5, 1, one) }); put(A`قبل`, 1610, 890, 84, { al: 'c', a: one }); photo(310, 560, 400, 330, -.05, shot, { a: two, s: lerp(1.5, 1, two) }); put(A`بعد`, 310, 890, 84, { al: 'c', a: two });
  if (eqn > 0) { put(A`الصورتان واحدة!`, X, 330, 110 * eqn, { al: 'c', c: K.g }); } wr(A`فأين اختفت رقصتهما؟`, X + 360, 1020, 100, '102', 'w14', { c: K.y });
};
// ---- 103: time runs upwards, every dancer leaves a strand behind ----
const G = u => ss(.30, .62, u) + ss(.66, .98, u);
export const cord = (X, Y, S, H, k, p, o = {}) => { const F = spin2(o.g || G, o.r), a = o.a ?? 1, R = S * .92; floor(X, Y, R, k, { a }); const E = strands(F, X, Y, S, H, { p, k, w: o.w ?? 34, a, n: o.n ?? 90 }); if (o.top !== 0) { const y = Y - H * p, g = B.g; if (p > .02) alpha(a * .8, () => { g.fillStyle = 'rgba(120,190,215,.13)'; g.strokeStyle = '#6f9db0'; g.lineWidth = 3; g.beginPath(); g.ellipse(X, y, R, R * k, 0, 0, TAU); g.fill(); g.stroke(); }); twins(X, y, S, k, PI * (1 + (o.g || G)(p)), .5, o.s ?? .74, { a }); } return E; };
const strandsPage = () => {
  const t = B.T; page(0, G2); const p = lerp(0, .30, ss(0, 1, linT(w('103', 5), w('103', 9) + .3))) + .70 * linT(w('103', 10), w('103', 14) + .6), X = 760, Y = 930, up = q('103', 'w2', .8), old = fade('103', 'w15', .5);
  arrow(190, 960, 190, 960 - 640 * up, { c: K.s, w: 8, h: 30, p: up > 0 ? 1 : 0 }); put(A`الزمن`, 190, 1035, 72, { al: 'c', c: K.s, a: fade('103', 'w2', .4) });
  cord(X, Y, 420, 560, .24, p);
  if (old > 0) { photo(1690, 420, 250, 206, .04, () => group(0, 0, .62, shot), { a: old, s: .92 }); photo(1370, 420, 250, 206, -.04, () => group(0, 0, .62, shot), { a: old, s: .92 }); }
  wr(A`الصورتان لا تُظهرانها`, 1850, 700, 88, '103', 'w16', { c: K.s }); wr(A`الضفيرة تُظهرها`, 1850, 860, 108, '103', 'w19', { c: K.y });
};
// ---- 104: the arrow from the first to the second; its turn is counted in half turns ----
const top = (x, y, r, h, a = 1) => { if (a <= 0) return; alpha(a, () => { const g = B.g; g.save(); g.translate(x, y); g.rotate(-h); const e = (X, Y, a1, b1, c) => { g.fillStyle = c; g.beginPath(); g.ellipse(X, Y, a1, b1, 0, 0, TAU); g.fill(); }; e(5, 8, r * .62, r * 1.12, 'rgba(3,8,11,.45)'); for (const k of [-1, 1]) { e(r * .42, k * r * .86, r * .34, r * .19, '#e6edf0'); e(r * .74, k * r * .84, r * .15, r * .14, '#c98f66'); } e(0, 0, r * .50, r * 1.02, '#e6edf0'); e(r * .02, 0, r * .52, r * .50, '#c98f66'); e(r * .52, 0, r * .12, r * .10, '#c98f66'); e(-r * .06, 0, r * .50, r * .50, '#3d2a1e'); g.restore(); }); };
const count = () => {
  const t = B.T; page(0, G3); const X = 620, Y = 620, R = 330, a = fade('104', 'w1', .4), f = q('104', 'w4', .8), g = ss(0, 1, linT(w('104', 10), w('104', 16) + .3)) + ss(0, 1, linT(w('104', 17), w('104', 19) + .2)) + ss(0, 1, linT(w('104', 21), w('104', 23) + .3)), h = PI * (1 + g), C = B.g;
  alpha(a, () => { dot(X, Y + 14, R + 62, '#2c1a10'); dot(X, Y, R + 62, '#8a5a38'); dot(X, Y, R + 44, '#a8713f'); for (let i = -5; i <= 5; i++) { const l = Math.sqrt(Math.max(0, (R + 44) ** 2 - (i * 66) ** 2)); line([[X - l, Y + i * 66], [X + l, Y + i * 66]], { c: '#8a5a38', w: 4 }); } });
  const p1 = [X + R * Math.cos(h), Y - R * Math.sin(h)], p2 = [2 * X - p1[0], 2 * Y - p1[1]], n = Math.min(3, Math.floor(g + 1e-6));
  if (g > .01) { const m = 60, L = Array.from({ length: m + 1 }, (_, i) => { const v = PI * g * i / m, r = 118 + 15 * v; return [X + r * Math.cos(v), Y - r * Math.sin(v)]; }); line(L, { c: K.y, w: 11 }); const [x1, y1] = L[m], [x0, y0] = L[m - 2]; arrow(x0, y0, x1 + (x1 - x0) * 1.6, y1 + (y1 - y0) * 1.6, { c: K.y, w: 11, h: 34 }); line([[X, Y], [X + R * .8, Y]], { c: '#f4efe0', w: 4, dash: [14, 12] }); }
  if (f > 0) arrow(lerp(p1[0], X, .30), lerp(p1[1], Y, .30), lerp(p1[0], lerp(p2[0], X, .30), f), lerp(p1[1], lerp(p2[1], Y, .30), f), { c: '#17394a', w: 20, h: 52 });
  top(...p1, 74, h + PI, a); top(...p2, 74, h, a); const lb = fade('104', 'w5', .4); if (g < .02) { put(A`الأوّل`, p1[0], p1[1] - 104, 62, { al: 'c', a: lb }); put(A`الثاني`, p2[0], p2[1] - 104, 62, { al: 'c', a: fade('104', 'w8', .4) }); }
  wr(A`تبادل واحد: نصف دورة`, 1850, 300, 84, '104', 'w10', {}); if (g > .5) { put(A`عدد أنصاف الدورات`, 1850, 480, 72, { al: 'r', c: K.s }); num(String(n || 0), 1480, 660, 190, { al: 'c', c: K.y }); }
  wr(M`\Delta\alpha=\Y{n}\,\pi`, 1850, 850, 118, '104', 'w21', { al: 'r' }); wr(A`{m|\Y{n}} عدد صحيح`, 1850, 1010, 92, '104', 'w25', { c: K.y });
  if (fade('104', 'w18', .4) > 0) put(M`\alpha`, X, Y - 172, 88, { al: 'c', c: K.y, a: fade('104', 'w18', .4) });
};
// ---- 105: the way may wiggle; the number jumps only when the arrow shrinks to nothing ----
const way = (u, v, t, side) => { const z = PI * u, b = 1 + v * (.17 * Math.sin(4 * z + t * 1.2) + .07 * Math.sin(7 * z - t * .9)) * Math.sin(z); return [Math.cos(z) * b, side * Math.sin(z) * b * .78]; };
const guard = () => {
  const t = B.T; page(0, G3); const X = 640, Y = 690, R = 420, v = ss(0, 1, q('105', 'w5', .9)), no = on('105', 'w8'), z = ss(0, 1, linT(w('105', 9), w('105', 16) + .2)) * (1 - ss(0, 1, q('105', 'w23', .8))), P = Array.from({ length: 91 }, (_, i) => { const [x, y] = way(i / 90, v, t, 1), c = Math.exp(-(((i / 90 - .5) / .2) ** 2)); return [X + R * x, Y - R * lerp(y, y * (1 - c) + .03 * c, z)]; });
  line([[X - R - 70, Y], [X + R + 70, Y]], { c: K.d, w: 3 }); line(P, { c: '#8fd0ec', w: 11 }); const k = no ? .5 : cl(linT(at('105', .05), w('105', 7))), i = Math.min(90, Math.max(0, Math.round(90 * k))), [gx, gy] = P[i];
  const L0 = Math.hypot(gx - X, gy - Y); if (L0 > 60) arrow(X, Y, lerp(X, gx, 1 - 14 / L0), lerp(Y, gy, 1 - 14 / L0), { c: K.y, w: 11, h: 38 }); pole(X, Y, 2.3); goat(gx, gy - 6, 1.45, -1, no ? 0 : t * 5, { still: no });
  if (z > .75) { const f = cl((z - .75) * 4); ring(X, Y, 96, { c: MINUS, w: 9, a: f }); }
  put(A`السهم من الأوّل`, X, Y + 150, 66, { al: 'c', c: K.s, a: fade('105', 'w6', .5) }); put(A`إلى الثاني`, X, Y + 246, 66, { al: 'c', c: K.s, a: fade('105', 'w6', .5) });
  if (no) { const b = pop('105', 'w8', .4); put(A`لا!`, 1850, 300, 130 * b, { al: 'r', c: MINUS }); wr(A`{m|\Y{n}} لا يتغيّر`, 1610, 300, 100, '105', 'w8', {}); } wr(A`إلّا إذا صار طول السهم`, 1850, 480, 80, '105', 'w11', {}); wr(M`0`, 1210, 482, 104, '105', 'w16', { c: MINUS, al: 'c' });
  wr(A`أي يلتقيان`, 1850, 620, 84, '105', 'w18', { c: MINUS }); wr(A`ولا نسمح بذلك`, 1850, 772, 84, '105', 'w23', { c: K.g }); wr(A`العنزة والعمود، المحاضرة 1`, 1850, 960, 76, '105', 'w28', { c: K.y });
};
// ---- 106: a line, a space, a surface ----
export const rope = (x, y, rx, ry, half, o = {}) => { const P = Array.from({ length: 41 }, (_, i) => { const h = PI * i / 40; return [x + rx * Math.cos(h), y + (half ? 1 : -1) * ry * Math.sin(h)]; }); line(P, { c: '#3a2a16', w: 23 }); line(P, { c: '#e2b765', w: 15 }); line(P, { c: '#a8792e', w: 3, dash: [8, 9] }); };
export const post = (x, y0, h, r) => { const g = B.g, L = g.createLinearGradient(x - r, 0, x + r, 0); L.addColorStop(0, '#8f6239'); L.addColorStop(.4, '#c99561'); L.addColorStop(1, '#6d4526'); g.fillStyle = 'rgba(3,8,11,.4)'; g.beginPath(); g.ellipse(x + 14, y0 + 6, r * 1.7, r * .55, 0, 0, TAU); g.fill(); g.fillStyle = L; g.beginPath(); g.ellipse(x, y0, r, r * .34, 0, 0, PI); g.lineTo(x - r, y0 - h); g.lineTo(x + r, y0 - h); g.closePath(); g.fill(); g.fillStyle = '#e0b07c'; g.beginPath(); g.ellipse(x, y0 - h, r, r * .34, 0, 0, TAU); g.fill(); };
const three = () => {
  const t = B.T; page(0, G4, { goalAt: ['106', 'w1'] }); const XS = [1600, 960, 320], Y = 660, sh = [fade('106', 'w5', .5), fade('106', 'w12', .5), fade('106', 'w3', .5)], N3 = [A`الخطّ`, A`الفضاء`, A`السطح`], D = [M`d=1`, M`d=3`, M`d=2`], V = [[A`يصطدمان`, 'w11', K.s], [A`تنحلّ`, 'w20', K.s], [A`تبقى!`, 'w23', K.y]];
  XS.forEach((x, i) => { if (sh[i] <= 0) return; rrect(x - 290, 220, 580, 660, 26, 'rgba(18,48,60,.62)', { s: i === 2 && on('106', 'w27') ? K.y : '#3d5a67', w: i === 2 && on('106', 'w27') ? 7 : 4, a: sh[i] }); put(N3[i], x + 250, 332, 86, { al: 'r', a: sh[i] }); put(D[i], x - 250, 328, 66, { al: 'l', c: K.s, a: sh[i] }); wr(V[i][0], x, 1006, 104, '106', V[i][1], { al: 'c', c: V[i][2] }); });
  alpha(sh[0], () => { const x = XS[0], h = on('106', 'w7') ? cl(linT(w('106', 7), w('106', 11))) : 0, d = 180 - 122 * ss(0, 1, h) + (h >= 1 ? 26 * Math.abs(Math.sin((t - w('106', 11)) * 2.4)) * Math.exp(-(t - w('106', 11)) * .5) : 0); line([[x - 262, Y + 64], [x + 262, Y + 64]], { c: '#8fb3c4', w: 10 }); electron(x - d, Y, 56, { look: [.6, 0] }); electron(x + d, Y, 56, { look: [-.6, 0] }); if (h >= 1) { const b = cl(1 - (t - w('106', 11)) * .55); for (let i = 0; i < 6; i++) { const z = -PI / 2 + (i - 2.5) * .42; line([[x + 74 * Math.cos(z), Y - 26 + 74 * Math.sin(z)], [x + 120 * Math.cos(z), Y - 26 + 120 * Math.sin(z)]], { c: K.y, w: 8, a: b }); } cross(x, Y + 160, 84, q('106', 'w11', .4)); } });
  alpha(sh[1], () => { const x = XS[1], y0 = 830, H = 330, u = ss(0, 1, linT(w('106', 15), w('106', 19) + .3)), v = ss(0, 1, linT(w('106', 20), w('106', 21) + .5)), y = lerp(770, 430, u) + 330 * v, rx = lerp(178, 52, v), ry = lerp(48, 20, v), X = x + 175 * v; if (y > y0 - H - 4 && v < .02) rope(X, y, rx, ry, 0); post(x, y0, H, 44); if (v >= .02 || y <= y0 - H - 4) rope(X, y, rx, ry, 0); rope(X, y, rx, ry, 1); });
  alpha(sh[2], () => { const x = XS[2], z = t * .55, rx = 196, ry = 118, gx = x + rx * Math.cos(z), gy = Y + 40 - ry * Math.sin(z), far = Math.sin(z) > 0; B.g.fillStyle = '#2f7a4c'; B.g.beginPath(); B.g.ellipse(x, Y + 50, 262, 172, 0, 0, TAU); B.g.fill(); const P = [[x, Y + 6], [lerp(x, gx, .5), lerp(Y + 6, gy - 30, .5) + 16], [gx, gy - 34]]; const G0 = () => goat(gx, gy, 1.12, Math.sin(z) > 0 ? -1 : 1, t * 4); if (far) G0(); line(P, { c: '#e2b765', w: 8 }); post(x, Y + 56, 96, 20); if (!far) G0(); });
};
export const s1 = [{ n: 'swap', from: '101', f: swap }, { n: 'album', from: '102', f: album }, { n: 'strands', from: '103', f: strandsPage }, { n: 'count', from: '104', f: count }, { n: 'guard', from: '105', f: guard }, { n: 'three', from: '106', f: three }];
