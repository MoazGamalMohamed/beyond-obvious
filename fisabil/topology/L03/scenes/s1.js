// s1.js: lines 101-116, the arrow leaves the plane: the hair that stands, the arrow of the Heisenberg magnet, the ball of directions, the rim that slides off, and the question that was never asked
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, clip, group, rng, back } from 'board';
import { wr, pop, fade, page, term, tick, cross, under, note, hang, view, mixV, sph, tint, arrow3, sheet3, plate3, ball3, curve3, paint, zero, cloth3, rope3 } from './kit.js'; import { hair } from 'parts'; import { card } from 'card';
const linT = (a, b) => lin(a, b, B.T), w = (id, n) => at(id, 'w' + n), P0 = 0;
// the vortex of Lecture 2, its arrows free to lift their heads: up(r) = share of the way from the plane to the vertical
const VX = (up, tw = PI / 2) => (x, y) => { const r = Math.hypot(x, y), f = Math.atan2(y, x) + tw, b = PI / 2 * (1 - up(r)); return [Math.sin(b) * Math.cos(f), Math.sin(b) * Math.sin(f), Math.cos(b)]; };
const sheet = (V, n, d, m, L, o = {}) => { plate3(V, n * d / 2 + .1, n * d / 2 + .1, -.02, { h: .22, n: 0, ...o.plate }); sheet3(V, n, n, d, m, L, { z: v => .32, ...o }); };

const goal = () => {                                                      // 101: arrows that lie flat, and then stir
  const t = B.T; page(P0, A`نريد: ماذا يحدث للدوّامة حين يخرج السهم من المستوى؟`); const k = io(linT(at('101') - .6, at('101', 'e'))), V = view(960, 625, 102, -.42 + .3 * k, lerp(.74, .60, k), .02), st = ss(w('101', 11), w('101', 13), t);
  alpha(fade('101', -.06), () => { sheet(V, 9, 1, VX(r => st * (.16 + .13 * Math.sin(t * 5 + r * 2.2)) * Math.exp(-r / 3)), .88, { a: (x, y) => Math.hypot(x, y) < .4 ? 0 : 1 }); const z = V.p([0, 0, .1]); zero(z[0], z[1], 24, { p: 1 + .1 * Math.sin(t * 3) }); });
};
const whorl = () => {                                                     // 102: one hair stands in the middle of the whorl
  const t = B.T; page(P0, null); hair(620, 500, fade('102', -.05), 0, true, { comb: false, ring: 0, stand: pop('102', 'w6', .7), sway: Math.sin(t * 2.3) * .06 }); wr(A`لم تختفِ`, 1850, 480, 130, '102', 'w10', { c: K.w }); wr(A`بل أشارت إلى الأعلى`, 1850, 680, 118, '102', 'w12', { c: K.y });
};
const rise = () => {                                                      // 103: the closer to the centre, the higher the head
  const t = B.T; page(P0, null); const u = io(linT(w('103', 6), w('103', 11))), c = io(linT(w('103', 12), w('103', 14))), V = view(960, lerp(640, 700, u), lerp(128, 190, u), -.15 - .3 * u, lerp(.62, .5, u), .03), up = r => u * Math.exp(-((r / 1.55) ** 2)) * (r < .3 ? c : 1);
  sheet(V, 9, 1, VX(up), .9, { a: (x, y) => Math.hypot(x, y) < .4 ? c : 1 }); const z = V.p([0, 0, .1]); if (c < .4) zero(z[0], z[1], 28, { a: 1 - c * 2.5 });
};
// 104: last time an arrow of the plane, today an arrow of space
const free = () => {
  const t = B.T; page(P0, null); const a = fade('104', -.05), VL = view(480, 590, 290, .3, .45), VR = view(1370, 590, 330, .3, .38), an = t * 1.4, f = s => sph(PI / 2 + 1.25 * Math.sin(s * .83), s * 1.9), k = pop('104', 'w4', .6);
  alpha(a * .8, () => { curve3(VL, Array.from({ length: 73 }, (_, i) => [Math.cos(i / 72 * TAU), Math.sin(i / 72 * TAU), 0]), { col: K.d, w: 4, back: 1 }); arrow3(VL, [0, 0, 0], [Math.cos(an), Math.sin(an), 0], 1, { foot: 1, w: .85 }); put(A`في لقائنا الماضي: في المستوى`, 480, 1000, 62, { al: 'c', c: K.s }); });
  if (k > 0) { const n = 90, s0 = w('104', 4); for (let i = 0; i < n; i++) { const s = t - (n - i) * .03; if (s < s0) continue; const p = VR.p(f(s)), r = VR.p(f(s + .03)), z = f(s)[2]; line([p, r], { c: tint(z), w: 7 * i / n + 1, a: .85 * i / n }); } arrow3(VR, [0, 0, 0], f(t), k, { foot: 1, w: .85 }); wr(A`اليوم: في كلّ الجهات`, 1370, 1000, 74, '104', 'w6', { al: 'c', c: K.w }); }
  term(A`مغناطيس هايزنبرغ`, A`the Heisenberg magnet`, 1850, 190, 84, '104', 'w11', { id2: '9104', f2: 0 });
};
const name = () => {                                                      // 105: the unit vector m
  const t = B.T; page(P0, null); const V = view(500, 720, 400, -.62, .36), b = .74 + .12 * Math.sin(t * .8), f = -.10 + .14 * Math.sin(t * .55), m = sph(b, f), O = [0, 0, 0]; alpha(fade('105', -.05), () => {
    for (const [v, l, d] of [[[1.2, 0, 0], M`x`, [22, 26]], [[0, 1.2, 0], M`y`, [20, 6]], [[0, 0, 1.25], M`z`, [24, 14]]]) { const p = V.p(O), e = V.p(v); arrow(p[0], p[1], e[0], e[1], { c: K.d, w: 5, h: 24 }); put(l, e[0] + d[0], e[1] + d[1], 62, { c: K.s }); }
    const g = V.p(O), G = B.g.createRadialGradient(g[0] - 16, g[1] - 18, 4, g[0], g[1], 46); G.addColorStop(0, '#dfe8ec'); G.addColorStop(1, '#5b6d77'); arrow3(V, O, m, 1, { foot: 1, w: .8 }); B.g.fillStyle = G; B.g.beginPath(); B.g.arc(g[0], g[1], 44, 0, TAU); B.g.fill(); const e = V.p(m); put(M`\mathbold{m}`, e[0] + 30, e[1] - 6, 120, { p: q('105', 'w5', .5) }); });
  wr(M`\mathbold{m}=(m_x,\,m_y,\,m_z)`, 1040, 390, 92, '105', 'w5', { d: .9 }); wr(M`|\mathbold{m}|=1`, 1040, 600, 124, '105', 'w6', { c: K.y }); wr(A`طوله واحد دائمًا`, 1850, 595, 76, '105', 'w7', { c: K.y }); wr(A`وجهته جهة العزم المغناطيسيّ للذرّة`, 1850, 810, 76, '105', 'w9');
};
// 106-107: all arrows move to one place; their heads draw the ball, and the ball gets its colours
const RN = (() => { const r = rng(4); return Array.from({ length: 200 }, () => [r(), r()]); })(), O0 = [0, 0, 0];
const gather = () => {
  const t = B.T; page(P0, null); const n = 11, d = .62, k7 = io(linT(at('107') - .5, at('107') + .5)), V = view(530, 640, 104, -.45, .56, .02), W2 = view(lerp(1370, 960, k7), lerp(590, 600, k7), lerp(330, 370, k7), -.45, .3), S = [], T0 = w('106', 1) - .2, T1 = w('106', 6), bl = ss(w('106', 7), w('106', 9), t), pl = 1 - k7;
  if (pl > 0) alpha(pl, () => plate3(V, n * d / 2 + .1, n * d / 2 + .1, -.02, { h: .2 })); const tips = [];
  if (k7 < 1) { for (let j = 0; j < n; j++) for (let i = 0; i < n; i++) { const x = (i - 5) * d, y = (j - 5) * d, r = Math.hypot(x, y), b = PI * ss(.0, 3.35, r), f = Math.atan2(y, x) + PI / 2, m = r < .01 ? [0, 0, 1] : sph(b, f), s = T0 + (T1 - T0) * RN[j * n + i][0], u = io(lin(s, s + 1.1, t)), p = V.p([x, y, .3]), e = W2.p(O0), Q = view(lerp(p[0], e[0], u), lerp(p[1], e[1], u) - Math.sin(u * PI) * 130, lerp(p[3], W2.s, u), -.45, lerp(.56, .3, u)); S.push([u > .98 ? 50 + W2.d(m)[2] : p[2] + u * 30, () => arrow3(Q, O0, m, lerp(.58, .97, u), { a0: lerp(-.5, 0, u), w: lerp(.58, .30, u), a: lerp(1, 1 - .72 * bl, u) * (1 - k7) })]); if (u >= 1) tips.push(m); }
    const [bk, fr] = [0, 1].map(s => () => tips.forEach(m => { const p = W2.p(m), z = W2.d(m)[2] >= 0; if (z === !!s) dot(p[0], p[1], 8, tint(m[2]), { glow: 2.4, a: bl * (s ? 1 : .45) * (1 - k7) }); })); paint(S); ball3(W2, O0, 1, { a: bl, back: bk, front: fr }); }
  else ball3(W2, O0, 1, { back: () => {} });
  wr(A`كرة الجهات`, 1370, 1015, 92, '106', 'w10', { al: 'c', c: K.y, p: 1 - k7 }); if (k7 <= 0) return;
  // 107: the arrow visits the poles and the equator
  const T = [[w('107', 1), .5, 0], [w('107', 5), 0.03, .5], [w('107', 9), .03, .5], [w('107', 11), PI - .03, .5], [w('107', 14), PI - .03, .5], [w('107', 15), PI / 2, -.4], [w('107', 17) + .6, PI / 2, 1.5]]; let i = 0; while (i < T.length - 2 && t > T[i + 1][0]) i++; const u = io(lin(T[i][0], T[i + 1][0], t)), b = lerp(T[i][1], T[i + 1][1], u), f = lerp(T[i][2], T[i + 1][2], u) - .9; ball3(W2, O0, 1, { grid: .5, skin: .85 * k7 }); arrow3(W2, O0, sph(b, f), 1, { foot: 1, w: .8 });
  const X = W2.X, Y = W2.Y, R = W2.s; wr(A`الشمال: إلى الأعلى`, 1850, Y - R * .78, 80, '107', 'w3', { c: tint(1) }); wr(A`الجنوب: إلى الأسفل`, 1850, Y + R * .96, 80, '107', 'w9', { c: tint(-1) }); wr(A`خطّ الاستواء:`, 540, Y - 30, 80, '107', 'w13', { c: tint(0) }); wr(A`في المستوى`, 540, Y + 80, 80, '107', 'w16', { c: tint(0) });
};
// 108: the rim of the vortex walks once round the equator
const RIM = 3.5, rimP = (u, n = 160) => Array.from({ length: n + 1 }, (_, i) => { const a = TAU * u * i / n; return [RIM * Math.cos(a), RIM * Math.sin(a), .06]; }), eq = (u, b = PI / 2, n = 120, f0 = PI / 2) => Array.from({ length: n + 1 }, (_, i) => sph(b, f0 + TAU * u * i / n, 1.012));
const once = () => {
  const t = B.T; page(P0, null); const a = fade('108', -.05), V = view(520, 550, 90, -.4, .66, .02), W2 = view(1410, 560, 340, -.4, .34), u = io(linT(w('108', 6), w('108', 13) + .3)), h = TAU * u, pt = [RIM * Math.cos(h), RIM * Math.sin(h), .32], f = h + PI / 2; alpha(a, () => {
    sheet(V, 9, 1, VX(() => 0), .86, { a: (x, y) => Math.hypot(x, y) < .4 ? 0 : u > 0 ? .55 : 1 }); const z = V.p([0, 0, .1]); zero(z[0], z[1], 20); if (u > 0) { line(rimP(u).map(p => V.p(p)), { c: K.y, w: 8, glow: 1 }); arrow3(V, pt, [Math.cos(f), Math.sin(f), 0], 1.25, { c: K.y, w: 1.25 }); }
    ball3(W2, O0, 1, { grid: .6, skin: .8 }); if (u > 0) { arrow3(W2, O0, sph(PI / 2, f), .97, { foot: 1, w: .42, c: K.y }); rope3(W2, eq(u)); const e = W2.p(sph(PI / 2, f, 1.01)); dot(e[0], e[1], 15, K.y, { glow: 2.4 }); } });
  wr(A`حافّة الدوّامة`, 500, 1010, 76, '108', 'w6', { al: 'c' }); wr(A`حبل حول خطّ الاستواء`, 1400, 1010, 76, '108', 'w7', { al: 'c', c: '#efe6d0' }); const k = pop('108', 'w12', .5); if (k > 0) num('1', 960, 360, 210 * k, { al: 'c', c: K.y });
};
// 111: the loop leaves the ball, and the number goes with it
const gone = () => {
  const t = B.T; page(P0, null); const u = io(linT(at('111') + .2, w('111', 11))), b = lerp(PI / 2, .0, u), W2 = view(480, 590, 370, -.4, .40); alpha(fade('111', -.05), () => { ball3(W2, O0, 1, { grid: .6, skin: .8 }); if (b > .012) rope3(W2, eq(1, b)); else { const p = W2.p([0, 0, 1.01]); dot(p[0], p[1], 13, '#efe6d0'); } });
  const row = (m, y, id, c) => { wr(m, 1720, y, 84, '111', c); tick(1800, y - 26, 62, q('111', c, .5)); }; row(A`الحبل لم ينقطع`, 290, '111', 'w2'); row(A`السهم لم يمرّ بالصفر`, 440, '111', 'w5'); wr(A`ومع ذلك اختفى العدد`, 1850, 640, 100, '111', 'w9', { c: K.y }); const fl = lin(w('111', 11) - .1, w('111', 11) + .5, t), x = 1320; if (on('111', 'w9')) { num('1', x, 930, 250, { al: 'c', c: K.y, a: 1 - fl }); if (fl > 0) num('0', x, 930, 250 * back(fl), { al: 'c', c: K.r }); }
};
// 112: the arrow of the rim lifts its head: its shadow shrinks, its length stays
const shadow = () => {
  const t = B.T; page(P0, null); const V = view(500, 760, 430, -.52, .34), two = fade('1121', -.02), f = .15 + 1.15 * io(linT(w('1121', 9), w('1121', 11))), b = lerp(PI / 2, .42, io(linT(w('112', 2), w('112', 7) + .3))) + .36 * io(linT(w('1121', 1), w('1121', 3))) + .16 * Math.sin(PI * linT(w('1121', 4), w('1121', 7) + .3)) + .03 * Math.sin(t * 1.5) * (1 - two), m = sph(b, f), a = fade('112', -.05); alpha(a, () => {
    plate3(V, 1.05, .8, -.03, { h: .08, n: 6 }); const g = V.p(O0), e = V.p([m[0], m[1], 0]), p = V.p(m); line([g, e], { c: '#081014', w: 26, a: .75 }); line([[p[0], p[1]], [e[0], e[1]]], { c: K.s, w: 3, dash: [12, 11] }); const z = V.p([0, 0, 1.2]); line([g, z], { c: K.s, w: 3, dash: [12, 11] });
    const A3 = Array.from({ length: 25 }, (_, i) => V.p(sph(b * i / 24, f, .34))); line(A3, { c: K.o, w: 4 + 4 * two }); const mid = V.p(sph(b * .5, f, .46)); put(M`\Or{\beta}`, mid[0], mid[1] + 14, 64, { al: 'c' }); if (two > 0) alpha(two, () => { const x1 = V.p([1.02, 0, 0]), k = q('1121', 'w8', .6); arrow(g[0], g[1], x1[0], x1[1], { c: K.s, w: 4, h: 20, p: k }); B.lab(M`x`, x1[0] + 26, x1[1] + 22, 52, { al: 'c', c: K.s, p: k }); if (on('1121', 'w9')) { line(Array.from({ length: 25 }, (_, i) => V.p([.5 * Math.cos(f * i / 24), .5 * Math.sin(f * i / 24), 0])), { c: K.y, w: 8 }); const n = V.p([.68 * Math.cos(f / 2), .68 * Math.sin(f / 2), 0]); B.lab(M`\Y{\theta}`, n[0], n[1] + 16, 62, { al: 'c' }); } }); arrow3(V, O0, m, 1, { foot: 1, w: .72 }); B.lab(M`\sin\beta`, (g[0] + e[0]) / 2 + 10, Math.max(g[1], e[1]) + 78, 66, { al: 'c', c: K.c, p: q('112', 'w6', .6) }); });
  wr(M`\mathbold{m}=\begin{pmatrix}\sin\Or{\beta}\,\cos\Y{\theta}\\ \sin\Or{\beta}\,\sin\Y{\theta}\\ \cos\Or{\beta}\end{pmatrix}`, 1190, 330, 74, '112', 'w1', { d: 1.6 }); wr(A`{m|\Or{\beta}}: ميله عن القطب`, 1850, 640, 80, '1121', 'w3'); wr(A`{m|\Y{\theta}}: اتّجاه مسقطه`, 1850, 800, 80, '1121', 'w8'); alpha(1 - fade('1121', -.03), () => { wr(A`المسقط`, 1850, 560, 84, '112', 'w6', { c: K.c }); wr(A`Projection`, 1590, 560, 68, '112', 'w7', { c: K.c }); wr(A`طوله {m|\Cy{\sin\beta}} ، وهو يقصر`, 1850, 665, 76, '112', 'w7'); wr(M`|\mathbold{m}|^2=\sin^2\!\beta+\cos^2\!\beta=\Y{1}`, 1080, 800, 70, '112', 'w10', { d: 1.2 }); wr(A`طول السهم يبقى واحدًا`, 1850, 965, 80, '112', 'w11', { c: K.y }); });
};
// 113: at the end all arrows look up
const allUp = () => {
  const t = B.T; page(P0, null); const V = view(760, 640, 112, -.42 + .02 * (t - at('113')), .60, .02), u = io(linT(at('113') + .1, w('113', 7) + .2)); alpha(fade('113', -.05), () => sheet(V, 9, 1, VX(r => cl(u * 1.6 - (4.6 - r) * .12)), .9));
  const X = 1640; put(A`عدد اللفّات`, X, 330, 76, { al: 'c', c: K.s, p: q('113', .05, .6) }); const s = lin(w('113', 9), w('113', 9) + .5, t); num('1', X, 620, 300, { al: 'c', c: K.y, a: (1 - s) * fade('113', 0) }); if (s > 0) num('0', X, 620, 300 * back(s), { al: 'c', c: K.r }); wr(A`لا دوّامة`, X, 830, 100, '113', 'w10', { al: 'c', c: K.r });
};
const reason = () => {                                                    // 114: the sentence of 1973 and the promise of the last lecture
  page(P0, null); card('ktnot', 960, 540, 1120, fade('114', -.05), { sweep: q('114', 'w9', 1.4, u => u) }); wr(A`السبب الثاني`, 1850, 210, 92, '114', 'w3', { c: K.y }); wr(A`في مغناطيس هايزنبرغ، لا شيء يحمي الدوّامة`, 960, 975, 98, '114', 'w10', { al: 'c' });
};
// 115-116: we asked the rim; nobody asked the sheet
const asked = () => {
  const t = B.T; page(P0, null); const V = view(620, 620, 112, -.42, .62, .02), g = B.g, r1 = q('115', 'w6', .9), s = ss(w('116', 1), w('116', 5), t); alpha(fade('115', -.05), () => { plate3(V, 4.6, 4.6, -.02, { h: .22 }); if (s > 0) for (let i = 0; i < 9; i++) for (let j = 0; j < 9; j++) { const k = ss(0, .25, s * 1.3 - Math.hypot(i - 4, j - 4) / 5.7 * 1.05); if (k <= 0) continue; const P = [[-.46, -.46], [.46, -.46], [.46, .46], [-.46, .46]].map(([a, b]) => V.p([i - 4 + a, j - 4 + b, 0])); poly(P.map(p => [p[0], p[1]]), K.y, .30 * k); } sheet3(V, 9, 9, 1, (x, y) => { const v = VX(r => Math.exp(-((r / 1.55) ** 2)))(x, y); return v; }, .88, { z: () => .32 }); });
  line(rimP(1).map(p => V.p(p)), { c: K.y, w: 9, glow: 1, p: r1, a: 1 - .6 * s });
  wr(A`هل انتهت الطوبولوجيا؟`, 1850, 330, 92, '115', 'w1'); wr(A`نظرنا إلى الحافّة وحدها`, 1850, 560, 92, '115', 'w6', { c: K.y }); wr(A`ولم ننظر إلى الصفحة كلّها!`, 1850, 790, 104, '116', 'w1', { c: K.y });
};
export const s1a = [{ n: 'goal1', from: '101', f: goal }, { n: 'whorl', from: '102', f: whorl }, { n: 'rise', from: '103', f: rise }, { n: 'free', from: '104', f: free }, { n: 'name', from: '105', f: name }, { n: 'gather', from: '106', f: gather }, { n: 'once', from: '108', f: once }];
export const s1b = [{ n: 'gone', from: '111', f: gone }, { n: 'shadow', from: '112', f: shadow }, { n: 'allUp', from: '113', f: allUp }, { n: 'reason', from: '114', f: reason }, { n: 'asked', from: '115', f: asked }];
