// s2b.js: lines 207-213, Chern and Yang, the same proof for the football, V - E + F, the goat of cubes, the trap of the doughnut
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect } from 'board';
import { wr, pop, fade, page, term, under, strike, electron, view, cloth3, solid3, football, FOOT, cubes3, GOAT, CUP, HANDLE, clock, knob, deg, roll, blend, card, dt, uni, crs, add, FC, NC, KX, KY, SC } from './kit.js';
import { geometer, bust } from 'people';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n);

// ---- 207: the man behind the name ----
const chernMan = () => {
  const t = B.T; page(1, A`نريد: صاحب الاسم`); const a = fade('207', -.02, .6), X = 590, Y = 480, R = 205, r = 108, ell = (p, q, f0, f1, dy = 0) => Array.from({ length: 49 }, (_, i) => { const f = lerp(f0, f1, i / 48); return [X + p * Math.cos(f), Y + dy - q * Math.sin(f)]; }), S = [ell(R, r, PI * .8, PI * 2.8), ell(96, 46, PI * 1.02, PI * 1.98, -16), ell(74, 34, PI * .06, PI * .94, 14)], u = lin(w('207', 1), at('207', 'e') - 1, t) * 3, k = Math.min(2, Math.floor(u)), v = cl(u - k), P = S[k], n = v * 48, i0 = Math.min(47, Math.floor(n)), tip = [lerp(P[i0][0], P[i0 + 1][0], n - i0), lerp(P[i0][1], P[i0 + 1][1], n - i0)]; alpha(a, () => { S.forEach((q, i) => { if (i <= k) line(q, { c: K.w, w: 9, p: i < k ? 1 : v }); }); geometer(410, 800, 1.3, { tip }); });
  wr(A`شينغ شن تشيرن`, 1850, 340, 124, '207', 'w3', { c: K.y }); wr(A`عالم هندسة`, 1850, 470, 84, '207', 'w7', {}); card('chern', 1310, 690, 960, fade('207', 'w9', .5), { rot: 0, sweep: q('207', 'w11', 1.0, x => x) }); wr(A`السطوح`, 1850, 1010, 84, '207', 'w18', {}); const e = fade('207', 'w19', .4); if (e > 0) { alpha(e, () => electron(1120, 975, 50, { look: [.3, 0] })); strike(1030, 1210, 975, 130, q('207', 'w20', .4)); }
  const s = fade('207', 'w16', .5); if (s > 0) { const V = view(1420, 980, 34, .5 + .25 * t, .55); alpha(s, () => cloth3(V, (u, v) => { const x = (u - .5) * 4, y = (v - .5) * 4; return [x, y, .22 * (x * x - y * y) + .15 * Math.sin(2 * x + t)]; }, 16, 16, (u, v) => (Math.floor(u * 8) + Math.floor(v * 8)) % 2 ? '#7fd189' : '#4fa36a', { amb: .2 })); }
};

// ---- 208: dreamed up? ----
const bubble = (x, y, bw, bh, tx, c, a) => { if (a <= 0) return; alpha(a, () => { rrect(x - bw / 2, y - bh / 2, bw, bh, 38, c); poly([[tx - 40, y + bh / 2 - 6], [tx + 40, y + bh / 2 - 6], [tx + 10, y + bh / 2 + 62]], c); }); };
const dreamed = () => {
  const t = B.T; page(1, A`نريد: هل حلم به من العدم؟`); num('1975', 110, 330, 110, { al: 'l', c: K.s, p: q('208', 'w2', .6) }); bubble(1290, 390, 1080, 190, 1650, '#24485a', fade('208', 'w8', .3)); wr(A`حلمتم بهذا كلّه من العدم!`, 1290, 425, 100, '208', 'w9', { al: 'c' }); wr(A`يانغ، فيزيائيّ`, 1660, 640, 72, '208', 'w7', { c: K.c });
  bubble(700, 690, 1140, 190, 330, '#28533a', fade('208', 'w14', .3)); wr(A`لم تكن أحلامًا، إنها طبيعيّة`, 700, 725, 100, '208', 'w17', { al: 'c' }); bust(1760, 610, .72, K.c, fade('208', 'w7', .4)); bust(210, 920, .95, K.y, fade('208', 'w14', .4)); put(M`\text{C. N. Yang, Ann. N. Y. Acad. Sci. 294, 86 (1977)}`, 1330, 1052, 36, { al: 'c', c: K.s, a: fade('208', 'w16', .5) }); wr(A`تشيرن`, 440, 950, 76, '208', 'w14', { al: 'c', c: K.y });
  card('yang', 1330, 930, 900, fade('208', 'w16', .5), { rot: 0, sweep: q('208', 'w20', .9, x => x) });
};

// ---- 209: the same proof ----
const ballProof = () => {
  const t = B.T, V = view(410, 610, 285, .35 * t, .35); page(1, A`نريد: البرهان نفسه للكرة`); football(V, { a: fade('209', -.02, .5) }); const L = fade('209', 'w5', .4); if (L <= 0) return; const P = [[1200, 590], [1580, 590]], E = [[[1200, 590], [1580, 590]], [[1200, 590], [1010, 330]], [[1200, 590], [1010, 850]], [[1580, 590], [1770, 330]], [[1580, 590], [1770, 850]]];
  alpha(L, () => { E.forEach((e, i) => line(e, { c: i ? '#8fa6b2' : K.w, w: i ? 11 : 17 })); P.forEach(p => { dot(...p, 24, K.y); }); }); const T0 = [w('209', 5) + .2, w('209', 11)], u = T0.map(T => linT(T, T + 2.5)), R = 165, out = fade('209', 'w18', .6);
  P.forEach(([x, y], i) => { if (u[i] <= 0) return; const f0 = i ? 0 : PI, f = f0 + u[i] * TAU; arc(x, y, R, f0, f, { c: FC, w: 7 }); const s = u[i] < 1 ? 1 : 1 - .6 * out, X = x + R * Math.cos(f), Y = y - R * Math.sin(f), d = .7 + (i ? .0 : 0); arrow(X - 46 * Math.cos(d), Y + 46 * Math.sin(d), X + 46 * Math.cos(d), Y - 46 * Math.sin(d), { c: SC, w: 13, h: 40, a: s }); });
  const c1 = cl((u[0] - .5) * 6) * (1 - out), c2 = cl((u[1] - .5) * 6) * (1 - out); if (c1 > 0) arrow(1365, 690, 1365, 490, { c: K.y, w: 14, h: 48, a: c1 }); if (c2 > 0) arrow(1415, 490, 1415, 690, { c: K.r, w: 14, h: 48, a: c2 }); wr(A`كلّ ضلع: مرّتان، جهتان`, 1390, 985, 88, '209', 'w10', { al: 'c' });
  if (out > 0) wr(A`تبقى الدورات الكاملة`, 1390, 300, 88, '209', 'w19', { al: 'c', c: K.y });
};

// ---- 210, 211: corners, edges, faces ----
const euler = () => {
  const t = B.T, two = on('211', -.02), V = view(380, 600, 265, .25 * t + .3, .35), hv = on('210', 'w13'), he = on('210', 'w15'), hf = on('210', 'w17'); page(1, A`نريد: عدد الدورات`); const { Q, seen } = football(V, { edge: he ? '#0c1216' : '#0c1216', c5: hf ? '#2f7d4a' : undefined, c6: hf ? '#bfe8c6' : undefined, after: he ? (i, P) => line([...P, P[0]].map(p => [p[0], p[1]]), { c: SC, w: 7 }) : undefined }); if (hv) Q.forEach((p, i) => { if (seen[i]) dot(p[0], p[1], 11 * fade('210', 'w13', .3), K.y); });
  const X = 1275; put(M`\sum_{\mathrm{V}}(360-\cdots)\;=\;360\,\Y{V}-\sum_{\mathrm{F}}180\,(n-2)`, X, 350, 62, { al: 'c', p: q('210', 'w3', 1.8) }); put(M`=\;360\,\Y{V}-360\,\Cy{E}+360\,\Gr{F}`, X, 495, 66, { al: 'c', p: q('210', 'w10', 1.0) }); put(M`=\;360\,(\Y{V}-\Cy{E}+\Gr{F})`, X, 640, 100, { al: 'c', p: q('210', 'w12', 1.0) });
  [[1750, 'w13', K.y, A`أركان`, M`V`, '60', 'w1'], [1330, 'w15', SC, A`أضلاع`, M`E`, '90', 'w3'], [910, 'w17', FC, A`وجوه`, M`F`, '32', 'w5']].forEach(([x, c, col, ar, m, n, c2]) => { wr(ar, x + 20, 775, 74, '210', c, { c: col, al: 'c' }); put(m, x - 130, 775, 74, { c: col, al: 'c', a: fade('210', c, .4) }); });
  if (two) { put(M`\Y{60}-\Cy{90}+\Gr{32}\;=\;\Y{2}`, X, 910, 124, { al: 'c', p: q('211', 'w1', 2.6, x => x) }); term(A`مميّز أويلر`, M`\text{Euler characteristic}`, 1850, 1040, 84, '211', 'w19', { id2: '9211', f2: 0 }); }
};

// ---- 212: the goat and the cup ----
const mid3 = C => { const m = [0, 0, 0]; C.forEach(c => c.forEach((v, i) => { m[i] += (v + .5) / C.length; })); return m; }, GM = mid3(GOAT), HM = mid3([...CUP, ...HANDLE]);
const goatCubes = () => {
  const t = B.T, cup = on('212', 'w19'), C = cup ? [...CUP, ...HANDLE] : GOAT, c0 = cup ? HM : GM, tt = t - at('212'), V = view(510, cup ? 610 : 640, cup ? 62 : 50, cup ? 2.4 + .45 * (t - w('212', 19)) : -.5 + .28 * tt, .42), n = cup ? cl((t - w('212', 19)) * 1.4) : q('212', 'w2', 1.6, x => x), D = C.slice().sort((a, b) => a[2] - b[2] || a[0] - b[0] || a[1] - b[1]).slice(0, Math.ceil(n * C.length)); page(1, A`نريد: أن نعدّ بأيدينا`);
  cubes3(V, D, c0, (c, ax) => cup ? '#8fb7d9' : c[2] >= 11 ? '#c9a56a' : c[2] < 1 ? '#6f5a45' : '#efe9dc', { marks: cup ? q('212', 'w22', .9, x => x) : on('212', 'w5') ? q('212', 'w5', 2.4, x => x) : 0, r: cup ? 14 : 12 }); const row = (y, a, n2, v, col) => { if (a <= 0) return; alpha(Math.min(1, a), () => { dot(1790, y - 28, 22, col); num(n2, 1650, y, 110, { al: 'c' }); put(A`مربّعات`, 1570, y, 72, { c: K.s }); num(v, 1190, y, 120, { al: 'c', c: col }); }); };
  row(380, pop('212', 'w10'), '3', '+1', K.y); row(530, pop('212', 'w13'), '5', '-1', K.r); wr(A`من أربعة: {m|0}، ومن ستّة: {m|-2}`, 1840, 640, 56, '212', 'w15', { c: K.s }); if (!cup) put(M`\Y{42}-\Rd{34}\;=\;8`, 1420, 860, 150, { al: 'c', p: q('212', 'w16', 1.2) }); else { put(M`\Y{16}-\Rd{16}\;=\;0`, 1420, 860, 150, { al: 'c', p: q('212', 'w23', .8) }); wr(A`كلّ ثقب: {m|-8}`, 1840, 1010, 84, '212', 'w22', { c: K.c }); }
  if (!cup) wr(A`دائمًا!`, 1840, 1010, 84, '212', 'w17', { c: K.y });
};

// ---- 213: the trap ----
const trap = () => {
  const t = B.T, V = view(520, 590, 285, .18 * t, .74), F = roll(1, 1), sf = fade('213', 'w12', .6), ck = fade('213', 'w17', .6); page(1, A`نريد: أن نتجنّب فخًّا`); const plain = (u, v) => (Math.floor(u * 8) + Math.floor(v * 8)) % 2 ? '#2d6f8a' : '#235a72'; cloth3(V, F, 56, 28, (u, v) => { const h = (v - .5) * TAU, k = -Math.sin(h) / (1 - .42 * Math.sin(h)) * 1, on7 = fade('213', 'w7', .5) * (1 - sf), c = k > 0 ? blend('#e9efe9', '#54c46a', Math.min(1, k * 1.3)) : blend('#e9efe9', '#ff5a4a', Math.min(1, -k * .9)); return on7 > .01 ? blend(plain(u, v), c, on7) : plain(u, v); }, { amb: .3 });
  if (sf < 1) alpha(1 - sf, () => { wr(A`خارجها: {m|+}`, 1850, 380, 92, '213', 'w7', { c: FC }); wr(A`داخلها: {m|-}`, 1850, 510, 92, '213', 'w8', { c: K.r }); wr(A`المجموع: {m|0}`, 1850, 715, 104, '213', 'w9', {}); });
  if (sf > 0) { wr(A`انحناء سطحها؟`, 1850, 380, 92, '213', 'w13', { c: K.s }); line([[1390, 352], [1860, 352]], { c: K.r, w: 9, p: q('213', 'w16', .5) }); wr(A`العقرب المحمول فوقها`, 1850, 575, 88, '213', 'w19', { c: K.w }); }
  if (ck > 0) { const L = []; for (let i = 0; i < 9; i++) for (let j = 0; j < 7; j++) { const u = (i + .5) / 9, v = (j + .5) / 7, e = .01, p = F(u, v), n = uni(crs(add(F(u + e, v), p, -1), add(F(u, v + e), p, -1))), d = V.d(n), z = d[2]; if (Math.abs(z) < .35) continue; const r = V.p(p), o = V.p([0, 0, 0]); if (z < 0) continue; L.push([r[2], r, z, i, j]); } L.sort((a, b) => a[0] - b[0]).forEach(([, r, z, i, j]) => clock(r[0], r[1], 27 * (.6 + .4 * z), 1, TAU * (i / 9) * Math.sin(j) + .8 * t, K.w, { a: ck * cl((z - .35) * 4) })); }
  const k = fade('213', 'w24', .5); if (k > 0) { knob(1500, 850, 105, .75 * Math.sin((t - w('213', 24)) * 1.3), { a: k }); wr(A`المادّة تجيب`, 1500, 1055, 88, '213', 'w24', { al: 'c', c: K.y }); }
};
export const s2b = [{ n: 'chernMan', from: '207', f: chernMan }, { n: 'dreamed', from: '208', f: dreamed }, { n: 'ballProof', from: '209', f: ballProof }, { n: 'euler', from: '210', f: euler }, { n: 'goatCubes', from: '212', f: goatCubes }, { n: 'trap', from: '213', f: trap }];
