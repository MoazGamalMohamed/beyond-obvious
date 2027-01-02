// s0.js: lines 001-019: the reactor in 1975, the neutron, the crystal with its three slabs, the two roads, the tilt, the clicks that go up and down; the riddle; the road of the lecture
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, alpha, group, num, rrect, rng, TAU, PI } from 'board';
import { wr, pop, fade, page, road, debt, tick, palm, bl, plane2, meter, dial, boxed, R1, R2, NE, CS, CT, CU, yTrue } from './kit.js'; import { p2 } from 'film/stage.js';
import { shotPool, shotNuc, shot, flow, rnd, ST, P, Y0, tilted, way, over, cap, f1, veil, dim, mix3, w } from './lab3d.js'; import SIM from 'sim';
const EN = { al: 'r', c: K.c }, D30 = PI / 6, linT = (a, b) => lin(a, b, B.T), N = SIM.neutron;
// ---- 001: the pool of the reactor, then the beam that reaches the crystal ----
const reactor = () => {
  const k = io(linT(-.5, w('001', 12) + .2)); shotPool({ cam: mix3([2.5, 4.9, 3.0], [.55, 2.1, 1.15], k), look: mix3([.05, -1.6, -.2], [0, -6.0, -.05], k), fov: 42, ex: 1.35 }); veil(f1('001', 1)); cap(f1('001', 3), M`1975`, 1810, 915, 170, { al: 'r', c: K.y }); cap(f1('001', 8), A`مفاعل جامعة ميشيغان`, 1810, 1030, 84);
};
const WIDE = [[-1.35, Y0 + 1.15, 3.15], [.55, Y0 - .22, -.35]], FRONT = [[.55, Y0 + 1.5, 3.05], [.95, Y0 - .12, -.42]];
const beam = () => {
  const t = B.T, a = w('001', 12) - .5, k = linT(a, at('002') - .5), F = flow(a - .4, 1.5, 1.9, i => (rnd(i) < .5 ? 1 : 2)); shot({ cam: mix3([-2.3, Y0 + .75, 2.3], WIDE[0], io(k)), look: mix3([-1.2, Y0 - .05, -.1], WIDE[1], io(k)), fov: 38, st: ST(.35, .25), ...F });
  veil(1); cap(f1('001', 15), A`نيوترونات نحو بلّورة من السيليكون`, 1810, 915, 84); cap(f1('001', 14), M`\mathrm{Colella},\ \mathrm{Overhauser},\ \mathrm{Werner}`, 1810, 1020, 62, { al: 'r', c: K.s });
};
// ---- 002: the neutron ----
const neutron = () => {
  const t = B.T, s = at('002') - .5, a = w('002', 7) - .3, go = io(lin(s + .6, a, t)), out = io(lin(a, a + 1.6, t)), b = io(lin(w('002', 14) - .5, w('002', 17), t)), dr = lin(w('002', 15), at('9002', 'e') + .6, t), y = .95 - .62 * dr * dr;
  const n = [lerp(-1.1, .35, go) - 1.35 * b, lerp(lerp(.1, .45, go), y, b), lerp(.1, 1.1, go)], ba = [lerp(4.6, 1.55, b), y, 1.0], nu = [lerp(-1.25, -1.75, go) - 3.2 * out, .05, -.3]; shotNuc({ n, nuc: out < .98 ? nu : null, ball: b > 0 ? ba : null, cam: [.15 + .2 * Math.sin(t * .2), .55, 5.6], look: [.15, .12, 0], fov: 34, dof: { f: 4.6, a: 4, m: 7 } });
  const ar = f1('002', 14); if (ar > 0) { for (const [v, h] of [[n, 88], [ba, 168]]) { const [X, Y] = p2(v); over(() => arrow(X, Y + h, X, Y + h + 150 * ar, { c: K.r, w: 11, h: 40 })); } }
  veil(1, 700); cap(f1('002', 6) * (1 - f1('002', 13, .4)), A`جسيم من نواة الذرّة`, 1810, 930, 84); cap(f1('002', 9) * (1 - f1('002', 13, .4)), A`شحنته صفر`, 1810, 1030, 76, { c: K.s }); cap(f1('002', 11) * (1 - f1('002', 13, .4)), A`وله كتلة`, 1290, 1030, 76, { c: K.y }); cap(f1('002', 1) * (1 - f1('002', 5, .4)), A`النيوترون`, 1810, 960, 120, { c: K.y });
  cap(f1('002', 14), A`الأرض تجذب الاثنين`, 1810, 940, 92, { c: K.r }); cap(f1('9002', 1, .4), M`\mathrm{neutron}`, 1810, 1040, 84, EN);
};
// ---- 003: one piece of silicon, three slabs ----
const crystal = () => {
  const t = B.T, s = at('003') - .5, k = linT(s, at('004') - .4), c = lin(w('003', 1) + .1, w('003', 6) + .5, t), h = f1('003', 7); shot({ cut: c, st: {}, hot: [h, f1('003', 7, .6, .25), f1('003', 7, .6, .5)].map(v => 1.5 * v), cam: mix3([-1.15, Y0 + 1.0, 1.95], [-.25, Y0 + 1.2, 2.2], io(k)), look: [.78, Y0 - .22, -.33], fov: 35 });
  veil(1); cap(f1('003', 2) * (1 - f1('003', 5, .4)), A`بلّورة سيليكون واحدة`, 1810, 960, 100); cap(f1('003', 6), A`ثلاثة ألواح متوازية`, 1810, 920, 100, { c: K.y }); cap(f1('003', 9), A`على قاعدة واحدة`, 1810, 1030, 80);
};
// ---- 004: one beam, two roads ----
const top3 = i => [i * .875 * Math.cos(22.1 * PI / 180), Y0 + .36, -i * .875 * Math.sin(22.1 * PI / 180)];
const roads = () => {
  const t = B.T, s = at('004') - .5, a = w('004', 3) - .2, b = w('004', 10) - .1, c = w('004', 18) - .1, g = (p, d) => lin(p, p + d, t), k = io(linT(s, at('004', 'e')));
  shot({ st: { in: [.75, g(s + .1, .9)], a1: [.8, g(a, 1.1)], b1: [.8, g(a, 1.1)], a2: [.8, g(b, 1.1)], b2: [.8, g(b, 1.1)], o1: [.7, g(c, .8)], o2: [.7, g(c, .8)] }, hot: [f1('004', 2) * (1 - .7 * f1('004', 9)), f1('004', 9) * (1 - .7 * f1('004', 17)), f1('004', 17)].map(v => 1.6 * v), cam: mix3([-.1, Y0 + 1.75, 2.05], [.45, Y0 + 2.15, 2.05], k), look: [.92, Y0 - .1, -.42], fov: 36 });
  [[2, 1], [9, 2], [17, 3]].forEach(([c0, n], i) => { const v = f1('004', c0); if (v > 0) { const [X, Y] = p2(top3(i)); over(() => num(n, X + 10, Y - 42, 88, { al: 'c', c: K.w, a: v })); } });
  veil(1); const o = 1 - f1('004', 19, .4); cap(f1('004', 3) * (1 - f1('004', 8, .4)), A`حزمة واحدة، وطريقان`, 1810, 975, 96); cap(f1('004', 10) * (1 - f1('004', 15, .4)), A`كلّ طريق يعود نحو الآخر`, 1810, 975, 96); cap(f1('004', 18) * o, A`الطريقان يلتقيان`, 1810, 975, 96, { c: K.y }); cap(f1('004', 21), A`مقياس التداخل النيوترونيّ`, 1810, 920, 100, { c: K.y }); cap(f1('9004', 1, .5), M`\mathrm{neutron\ interferometer}`, 1810, 1030, 84, EN);
};
// ---- 005: two counters ----
const counters = () => {
  const t = B.T, s = at('005') - .5, k = io(linT(s, at('005', 'e'))), F = flow(s - .6, 1.25, 1.5, i => (rnd(i + 7) < .5 ? 1 : 2), { until: at('006') - .4 }), n0 = Math.floor((t - s + .6 - 1.5) / 1.25) + 1; let n1 = 0, n2 = 0; for (let i = 0; i < n0; i++) rnd(i + 7) < .5 ? n1++ : n2++;
  shot({ ...F, st: ST(.35, .45), cam: mix3([1.75, Y0 + 1.25, 1.55], [1.55, Y0 + 1.15, 1.75], k), look: [1.95, Y0 + .10, -.78], fov: 36, dof: { f: 2.4, a: 3, m: 6 } });
  [['E1', n1], ['E2', n2]].forEach(([e, n]) => { const v = f1('005', 10), d = [P[e][0] - P.D[0], P[e][1] - P.D[1]], m = Math.hypot(...d); if (v > 0) { const [X, Y] = p2([P[e][0] + d[0] / m * .16, Y0 + .62, P[e][1] + d[1] / m * .16]); over(() => num(40 + n, X, Y, 92, { al: 'c', c: K.g, a: v })); } });
  veil(1); cap(f1('005', 4), A`كاشفان`, 1810, 930, 110, { c: K.g }); cap(f1('005', 11), A`نقرة واحدة لكلّ نيوترون`, 1810, 1030, 78);
};
// ---- 006: level: same length, same height ----
const STR = (v, a = .8) => ({ in: [.5, 1], a1: [a, v], a2: [a, v], b1: [a, v], b2: [a, v], o1: [.4, 1], o2: [.4, 1] });
const level = () => {
  const t = B.T, s = at('006') - .5, k = io(linT(s, at('006') + 2)), F = flow(s, 1.7, 2.0, i => (rnd(i + 20) < .5 ? 1 : 2)); shot({ ...F, st: STR(1, .55), cam: mix3([1.55, Y0 + 1.15, 1.75], FRONT[0], k), look: mix3([1.95, Y0 - .03, -.78], FRONT[1], k), fov: 36 });
  veil(1); cap(f1('006', 6), A`الجهاز أفقيّ`, 1810, 920, 92); const a = f1('006', 7), b = f1('006', 10); cap(a, A`الطول واحد`, 1810, 1030, 78, { c: K.y }); cap(b, A`والارتفاع واحد`, 1270, 1030, 78, { c: K.y });
};
// ---- 007-008: the cradle turns round the beam: road 1 climbs first, road 2 runs level first ----
const SIDE = [[.55, Y0 + .62, 3.35], [.98, Y0 + .02, -.30]], lab3 = (m, p, a, o = {}) => { if (a > 0) { const [X, Y] = p2(p); over(() => put(m, X + (o.dx ?? 0), Y + (o.dy ?? 0), o.z ?? 60, { al: o.al || 'c', c: o.c, a })); } };
const mid = (u, v, a) => { const p = P[u], r = P[v]; return tilted([(p[0] + r[0]) / 2, (p[1] + r[1]) / 2], a); };
const tilt = () => {
  const t = B.T, s = at('007') - .5, a = D30 * io(lin(w('007', 2) - .1, w('007', 6), t)), k = io(linT(s, at('007') + 1.8)), on1 = f1('007', 6) * (1 - .75 * f1('007', 13)), on2 = f1('007', 13); shot({ tilt: a, ...flow(s + .1, 1.7, 2.0, i => (rnd(i + 40) < .5 ? 1 : 2)), st: { in: [.5, 1], a1: [.35 + .6 * on1, 1], a2: [.35 + .6 * on1, 1], b1: [.35 + .6 * on2, 1], b2: [.35 + .6 * on2, 1], o1: [.3, 1], o2: [.3, 1] }, cam: mix3(FRONT[0], SIDE[0], k), look: mix3(FRONT[1], SIDE[1], k), fov: 36 });
  lab3(A`يصعد`, mid('A', 'C', a), f1('007', 9), { dx: -70, dy: -26, c: R1, z: 66, al: 'r' }); lab3(A`أفقيّ`, mid('C', 'D', a), f1('007', 12), { dy: -34, c: R1, z: 66 }); lab3(A`أفقيّ`, mid('A', 'B', a), f1('007', 16), { dy: 78, c: R2, z: 66 }); lab3(A`يصعد`, mid('B', 'D', a), f1('007', 18), { dx: 60, dy: 52, c: R2, z: 66, al: 'l' });
  veil(1, 720); cap(f1('007', 2) * (1 - f1('007', 6, .4)), A`نُميل الجهاز قليلًا قليلًا`, 1810, 990, 96, { c: K.y }); cap(f1('007', 7), A`الطريق الأوّل: يصعد ثمّ يسير أفقيًّا`, 1810, 930, 74, { c: R1 }); cap(f1('007', 13), A`الطريق الثاني: يسير أفقيًّا ثمّ يصعد`, 1810, 1030, 74, { c: R2 });
};
const order = () => {
  const t = B.T; shot({ tilt: D30, ...flow(at('008') - .5, 1.7, 2.0, i => (rnd(i + 60) < .5 ? 1 : 2)), st: STR(1, .7), cam: SIDE[0], look: SIDE[1], fov: 36 }); dim(.66 * f1('008', 1)); alpha(f1('008', 1), () => {
    const X = x => 170 + 760 * x, Y = (y, i) => [430, 860][i] - 230 * y; [[R1, [[0, 0], [.42, 1], [1, 1]]], [R2, [[0, 0], [.58, 0], [1, 1]]]].forEach(([c, Q], i) => { line([[X(-.06), Y(0, i)], [X(1.06), Y(0, i)]], { c: '#5d707b', w: 3, dash: [14, 12] }); line(Q.map(([a, b]) => [X(a), Y(b, i)]), { c, w: 13 }); dot(X(0), Y(0, i), 15, K.w); dot(X(1), Y(1, i), 15, K.w); const u = ((t - at('008')) * .28) % 1, T = [[0, 0], ...Q.slice(1)], L = T.slice(1).map((r, j) => Math.hypot((r[0] - T[j][0]) * 760, (r[1] - T[j][1]) * 230)); let e = u * (L[0] + L[1]), j = e > L[0] ? 1 : 0; if (j) e -= L[0]; const k = e / L[j]; dot(X(lerp(T[j][0], T[j + 1][0], k)), Y(lerp(T[j][1], T[j + 1][1], k), i), 19, NE, { glow: 2.6 }); });
  }); const row = (id, n, m, y) => { const a = f1(id, n); cap(a, m, 1700, y, 92); tick(1770, y - 26, 44, a); }; row('008', 2, A`الطول واحد`, 330); row('008', 4, A`والصعود واحد`, 470); row('008', 6, A`ونقطة اللقاء واحدة`, 610); cap(f1('008', 11), A`لا يختلف إلّا الترتيب`, 1810, 830, 108, { c: K.y });
};
// ---- 009: the clicks go up and down as the cradle turns ----
const share = d => { const L = N.tilt, x = (d + 30) * 2, i = Math.min(L.length - 2, Math.max(0, Math.floor(x))); const u = x - i, a = L[Math.max(0, i - 1)][1], b = L[i][1], c = L[i + 1][1], e = L[Math.min(L.length - 1, i + 2)][1]; return b + u * (c - a + u * (2 * a - 5 * b + 4 * c - e + u * (3 * (b - c) + e - a))) / 2; };
const swing = () => {
  const t = B.T, s = at('009') - .5, d = 30 * lin(w('009', 3) - .4, at('009', 'e') + .8, t), F = flow(s, .62, .8, i => (rnd(i + 80) < .5 + .8 * (share(30 * lin(w('009', 3) - .4, at('009', 'e') + .8, s + i * .62 + .8)) - .5) ? 1 : 2)); shot({ tilt: d * PI / 180, ...F, st: STR(1, .5), cam: mix3(SIDE[0], [.9, Y0 + .75, 3.5], .8), look: [1.35, Y0 - .18, -.30], fov: 38 });
  const a = f1('009', 3, .7); if (a <= 0) return; const X0 = 130, Y1 = 560, W = 820, H = 350, X = v => X0 + W * v / 30, Y = p => Y1 - H * (.5 + .8 * (p - .5)); boxed(50, 110, 1010, 590, '#9fb4bf', a, 'rgba(6,14,19,.80)'); alpha(a, () => { arrow(X0, Y1, X0 + W + 60, Y1, { c: '#9fb4bf', w: 4, h: 22 }); arrow(X0, Y1, X0, Y1 - H - 60, { c: '#9fb4bf', w: 4, h: 22 }); for (const v of [0, 10, 20, 30]) { line([[X(v), Y1 - 9], [X(v), Y1 + 9]], { c: '#9fb4bf', w: 4 }); put([M`0^\circ`, M`10^\circ`, M`20^\circ`, M`30^\circ`][v / 10], X(v), Y1 + 62, 52, { al: 'c', c: K.s }); } put(A`زاوية الميل`, 620, Y1 + 122, 54, { al: 'c', c: K.s }); put(A`عدد النقرات`, 1030, 190, 60, { c: K.g }); put(A`رسم توضيحيّ`, 1030, Y1 + 122, 42, { c: K.d }); line(Array.from({ length: 200 }, (_, i) => { const v = d * i / 199; return [X(v), Y(share(v))]; }), { c: K.g, w: 8 }); dot(X(d), Y(share(d)), 15, K.g, { glow: 2.4 }); });
  veil(1, 760); cap(f1('009', 8) * (1 - f1('009', 14, .4)), A`يزيد ثمّ ينقص، مرّة بعد مرّة`, 1810, 1000, 96, { c: K.y }); cap(f1('009', 14), A`كلّما زاد الميل!`, 1810, 1000, 108, { c: K.y });
};
// ---- 010-012: did gravity change the motion? ----
const numbers = () => {
  const t = B.T; shot({ tilt: D30, ...flow(at('010') - .5, 1.5, 1.8, i => (rnd(i + 120) < .5 ? 1 : 2)), st: STR(1, .35), cam: mix3([.9, Y0 + .75, 3.5], [1.3, Y0 + .85, 3.3], linT(at('010'), at('013'))), look: [1.35, Y0 - .18, -.30], fov: 38 }); dim(.74 * f1('010', 1)); cap(f1('010', 1), A`هل غيّرت الجاذبيّة حركة النيوترون؟`, 1810, 190, 92, { c: K.y });
  const row = (id, n, n2, a, m, y, c = K.w) => { cap(f1(id, n), a, 1810, y, 78); cap(f1(id, n2), m, 760, y, 104, { al: 'r', c }); }; row('010', 7, 11, A`سرعته`, M`2.7\times10^{3}\ \mathrm{m/s}`, 380); row('010', 14, 17, A`أكبر ارتفاع يصعده`, M`<1.5\ \mathrm{cm}`, 540); row('011', 3, 6, A`ما يفقده من سرعته: أقلّ من جزء من`, M`10^{7}`, 700, K.o); row('012', 4, 7, A`ما يسقطه في الرحلة: أقلّ من`, M`10^{-5}\ \mathrm{mm}`, 860, K.o);
};
// ---- 013: the riddle ----
const riddle = () => {
  const t = B.T; shot({ tilt: D30, ...flow(at('013') - .5, 1.5, 1.8, i => (rnd(i + 160) < .5 ? 1 : 2)), st: STR(1, .55), cam: mix3([1.3, Y0 + .85, 3.3], [1.05, Y0 + .95, 3.0], linT(at('013'), at('014'))), look: [1.2, Y0 - .12, -.35], fov: 38 }); dim(.60 * f1('013', 1)); cap(f1('013', 3), A`لغز اليوم`, 960, 210, 100, { al: 'c', c: K.y });
  cap(f1('013', 5), A`البداية واحدة`, 1700, 400, 88); cap(f1('013', 7), A`والنهاية واحدة`, 1120, 400, 88); cap(f1('013', 9), A`والسرعة واحدة تقريبًا`, 1700, 560, 88); cap(f1('013', 13), A`فما الذي اختلف بين الطريقين؟`, 960, 830, 128, { al: 'c', c: K.c });
};
// ---- 014: a number that is gathered along the whole road ----
const gather = () => {
  const t = B.T, s = at('014') - .5, T = 5.2, u = ((t - w('014', 3) + .6) / T), v = cl(u), a = seg4(), F = []; for (const m of [1, 2]) F.push({ w: ['S', 'A', m === 1 ? 'C' : 'B', 'D', 'E1'], u: lerp(a.u1, a.u2, v), k: 1.5, a: v < 1 ? .9 : 0, d: .006, from: a.u1 }); shot({ tilt: D30, grains: F, st: STR(1, .45), cam: [1.05, Y0 + .95, 3.0], look: [1.2, Y0 - .12, -.35], fov: 38 }); dim(.34);
  const part = (r, x) => (r === 1 ? (x < .5 ? x - .9 * x * x : .275 + (x - .5) * .1) : x < .5 ? x : .5 + (x - .5) - .9 * (x - .5) ** 2), g = (x, r, c, m) => { const H = 560, h = H * part(r, v) * 1.06; boxed(x - 60, 190, 120, H + 20, '#9fb4bf', f1('014', 3)); rrect(x - 50, 760 - h, 100, h, 8, c); cap(f1('014', 3), m, x, 850, 62, { al: 'c', c }); }; g(170, 1, R1, A`الأوّل`); g(400, 2, R2, A`الثاني`); if (v >= 1) { const k = f1('014', 14), h1 = 760 - 560 * part(1, 1) * 1.06, h2 = 760 - 560 * part(2, 1) * 1.06; if (k > 0) { line([[225, h1], [520, h1]], { c: K.y, w: 4, dash: [12, 10], a: k }); line([[455, h2], [520, h2]], { c: K.y, w: 4, dash: [12, 10], a: k }); arrow(505, (h1 + h2) / 2, 505, h1, { c: K.y, w: 7, h: 26, a: k }); arrow(505, (h1 + h2) / 2, 505, h2, { c: K.y, w: 7, h: 26, a: k }); cap(k, A`الفرق`, 560, (h1 + h2) / 2 + 20, 72, { al: 'l', c: K.y }); } }
  veil(1, 800); cap(f1('014', 3) * (1 - f1('014', 10, .4)), A`عدد لا يظهر في أيّ لحظة وحدها`, 1810, 1000, 92, { c: K.y }); cap(f1('014', 11), A`نجمعه على طول المسار كلّه`, 1810, 1000, 100, { c: K.y });
};
const seg4 = () => { const d = (p, r) => Math.hypot(P[p][0] - P[r][0], P[p][1] - P[r][1]), a = d('S', 'A'), b = 2 * d('A', 'B'), T = a + b + d('D', 'E1'); return { u1: a / T, u2: (a + b) / T }; };
export const scenes = [{ n: 'reactor', from: '001', f: reactor }, { n: 'beam', from: '001', cue: 'w12', f: beam }, { n: 'neutron', from: '002', f: neutron }, { n: 'crystal', from: '003', f: crystal }, { n: 'roads', from: '004', f: roads }, { n: 'counters', from: '005', f: counters }, { n: 'level', from: '006', f: level }, { n: 'tilt', from: '007', f: tilt }, { n: 'order', from: '008', f: order }, { n: 'swing', from: '009', f: swing }, { n: 'numbers', from: '010', f: numbers }, { n: 'riddle', from: '013', f: riddle }, { n: 'gather', from: '014', f: gather }];
