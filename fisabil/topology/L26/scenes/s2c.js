// s2c.js: lines 213-218: a superconductor that remembers its field, a trick with a topological insulator, an iron crystal and its vortices, the two measured ladders, a question about a disc with three vortices
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, cl, lerp, io, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { page, wr, pop, fade, cross, tick, linT, w, since, glow, electron, src, card, whirl, blend, shade, heatmap, view, plate3, arrow3, TM, hb, SIM, SC, PLUS, MINUS, PAIR, plotBox } from './kit.js';
const G8 = A`نريد: أين نجده في المختبر؟`, G9 = A`نريد: أين النصف الأخير؟`, KG = SIM.kong, V1 = SIM.vortex.one;
// ---- 213: graphene, 2025: the resistance of the superconductor remembers the field ----
const graphene = () => {
  page(1, G8, { goalAt: ['213', 'w1'] }); card('hanT', 600, 300, 800, fade('213', 'w5', .5)); card('hys', 600, 752, 610, fade('213', 'w19', .6)); src(M`\mathrm{Han\ et\ al.,\ Nature\ 643,\ 654\ (2025),\ Fig.\ 3(j)}`, 600, 1050, fade('213', 'w19', .6), 38);
  wr(A`الغرافين، 2025`, 1850, 300, 96, '213', 'w5', { c: K.y }); wr(A`موصل فائق`, 1850, 450, 84, '213', 'w17', {}); wr(A`مقاومته تتبع تاريخ المجال`, 1850, 590, 84, '213', 'w19', { c: '#ff8a7a' }); wr(A`كالمغناطيس`, 1850, 720, 84, '213', 'w29', {}); wr(A`الأنصاف لم تثبت فيه بعد`, 1850, 930, 78, '213', 'w30', { c: K.s });
};
// ---- 214: Fu and Kane, 2008: the surface already has the turn; an ordinary superconductor is laid on it ----
const trickPage = () => {
  const t = B.T; page(1, G8); card('fukT', 600, 300, 900, fade('214', 'w5', .5)); const V = view(610, 745, 215, .52, .50, .03), a = fade('214', 'w12', .6), z = ss(0, 1, q('214', 'w27', 1.1));
  if (a > 0) alpha(a, () => { plate3(V, 1.45, .95, 0, { c: '#2b6f8c', h: .46 }); });
  if (a > 0) { const S = [], n = 12, k = linT(w('214', 15), w('214', 20) + .4); for (let i = 0; i < n; i++) { const h = i / n * TAU, x = 1.0 * Math.cos(h), y = .62 * Math.sin(h), d = [-Math.sin(h), Math.cos(h), 0], u = cl(k * 1.7 - i / n * .7); if (u > 0) S.push([V.d([x, y, 0])[2], () => arrow3(V, [x, y, .10], d, .37 * u, { w: .8, c: '#ffb45e' })]); } S.sort((p, s) => p[0] - s[0]).forEach(e => e[1]()); }
  if (z > 0) alpha(z, () => { plate3(V, 1.45, .95, .30 + .5 * (1 - z), { c: '#6a5ab0', a: .72, h: .16 }); });
  put(A`عازل طوبولوجيّ`, 610, 1045, 72, { al: 'c', c: '#8fd0ec', a });
  wr(A`فو وكين، 2008`, 1850, 300, 92, '214', 'w5', { c: K.y }); wr(A`اللفّ يدور مع اتّجاهه`, 1850, 700, 80, '214', 'w15', { c: '#ffb45e' }); wr(A`الدورة التي تنقصنا!`, 1850, 840, 92, '214', 'w21', { c: K.y }); wr(A`وفوقه: موصل فائق عاديّ`, 1850, 980, 76, '214', 'w28', { c: PAIR });
};
// ---- 215: iron, tellurium, selenium: both in one crystal; a tip goes from vortex to vortex ----
const crystal = () => {
  const t = B.T; page(1, G8); const V = view(600, 760, 250, .5, .56, .03), a = fade('215', 'w1', .5), S = []; card('konT', 600, 290, 860, fade('215', 'w17', .5)); const P = []; for (let i = -2; i <= 2; i++) for (let j = -1; j <= 1; j++) P.push([.62 * i + (j % 2 ? .31 : 0), .56 * j]); const Q = P.filter(([x]) => Math.abs(x) < 1.42);
  alpha(a, () => { plate3(V, 1.62, 1.0, 0, { c: '#3a4f6e', h: .30 }); const v = fade('215', 'w11', .6); Q.forEach(([x, y]) => { const g = B.g, p = V.p([x, y, .005]), rx = 52, ry = 27; if (v > 0) { alpha(v, () => { g.fillStyle = '#c9b2ff'; g.beginPath(); g.ellipse(p[0], p[1], rx, ry, 0, 0, TAU); g.fill(); g.fillStyle = '#0a141a'; g.beginPath(); g.ellipse(p[0], p[1], rx * .55, ry * .55, 0, 0, TAU); g.fill(); }); } }); });
  if (on('215', 'w18')) { const s = (t - w('215', 18)) / .95, i = Math.floor(s) % Q.length, j = (i + 1) % Q.length, u = ss(.45, 1, s % 1), x = lerp(Q[i][0], Q[j][0], u), y = lerp(Q[i][1], Q[j][1], u), h = .10 + .22 * Math.sin(PI * u), p = V.p([x, y, h]), k = fade('215', 'w18', .4); alpha(k, () => { poly([[p[0], p[1]], [p[0] - 44, p[1] - 150], [p[0] - 44, p[1] - 270], [p[0] + 44, p[1] - 270], [p[0] + 44, p[1] - 150]], '#cfd8dc'); poly([[p[0], p[1]], [p[0] - 44, p[1] - 150], [p[0] - 8, p[1] - 150]], '#eef3f5'); if (u < .02) glow(p[0], p[1], 70, 50, .9, '255,210,74'); }); }
  wr(A`حديد وتيلوريوم وسيلينيوم`, 1850, 310, 72, '215', 'w2', {}); wr(A`سطح طوبولوجيّ`, 1850, 470, 84, '215', 'w9', { c: '#ffb45e' }); wr(A`وموصليّة فائقة`, 1850, 600, 84, '215', 'w11', { c: PAIR }); wr(A`بكين، 2019`, 1850, 780, 92, '215', 'w14', { c: K.y }); wr(A`دوّامة دوّامة`, 1850, 920, 84, '215', 'w22', {});
};
// ---- 216: the measured ladders ----
const two = () => {
  page(1, G8); const F = plotBox(250, 250, 1010, 690, [0, 2], [-.12, 2.6]), a = fade('216', 'w1', .5), row = (T, x, c, cue, J, u) => T.forEach((e, i) => { const b = fade('216', cue[Math.min(i, cue.length - 1)], .3 + .15 * Math.max(0, i - cue.length + 1)), y = F.y(e); line([[F.x(x) - 130, y], [F.x(x) + 70, y]], { c: i === 0 && x > 1 ? K.y : c, w: i === 0 && x > 1 ? 15 : 11, a: b }); put(J[i], F.x(x) + 130, y + 18, 56, { al: 'l', c: i === 0 && x > 1 ? K.y : c, a: b }); });
  alpha(a, () => { F.frame({ xt: [], yt: [0, 0.5, 1, 1.5, 2, 2.5], z: 52, xl: null, yl: null }); put(M`E\ \mathrm{(meV)}`, 250, 224, 62, { al: 'l' }); });
  row(KG.whole, 1.46, '#5cc8ea', ['w5', 'w6', 'w7'], [M`j=0`, M`1`, M`2`, M`3`]); row(KG.half, .46, '#ffb45e', ['w10', 'w11'], [M`j=\tfrac12`, M`\tfrac32`, M`\tfrac52`, M`\tfrac72`, M`\tfrac92`]);
  put(A`دوّامات`, F.x(1.46), 1010, 72, { al: 'c', c: '#5cc8ea', a: fade('216', 'w3', .4) }); put(A`ودوّامات`, F.x(.46), 1010, 72, { al: 'c', c: '#ffb45e', a: fade('216', 'w8', .4) }); src(M`\mathrm{Kong\ et\ al.,\ Nature\ Physics\ 15,\ 1181\ (2019)}`, 1484, 1050, a, 38);
  wr(A`سلّمان!`, 1850, 320, 110, '216', 'w2', { c: K.y }); wr(A`ليس في كلّ دوّامة`, 1850, 560, 80, '216', 'w14', {}); wr(A`مستوى عند الصفر`, 1850, 680, 80, '216', 'w18', {}); wr(A`النقاش مفتوح`, 1850, 850, 88, '216', 'w21', { c: MINUS });
};
// ---- 217, 218: three vortices in a disc: where is the fourth half? ----
const PL = [[-150, 120], [165, 85], [10, -170]];
const disc = (X, Y, R, a) => alpha(a, () => { const g = B.g; g.fillStyle = '#0c1d26'; g.beginPath(); g.arc(X, Y + 18, R, 0, TAU); g.fill(); g.fillStyle = '#2c2850'; g.beginPath(); g.arc(X, Y, R, 0, TAU); g.fill(); ring(X, Y, R, { c: '#7d6cb5', w: 8 }); });
const ask = () => {
  const t = B.T; page(1, G9, { goalAt: ['217', 'w19'] }); const X = 640, Y = 640, R = 360, a = fade('217', 'w2', .5); disc(X, Y, R, a); PL.forEach(([x, y], i) => { const b = fade('217', 'w7', .3 + .2 * i), c = pop('217', 'w12', .4 + .12 * i); whirl(X + x, Y + y, 104, { a: b, core: .55, rows: [[.80, 9]], L: .34 }); if (c > 0) hb(X + x, Y + y, 42 * c, i + 1, { n: 0, lit: .3 }); });
  wr(A`3 دوّامات، 3 أنصاف`, 1850, 330, 88, '217', 'w7', {}); wr(A`والأنصاف تأتي أزواجًا`, 1850, 500, 84, '217', 'w16', {}); const k = pop('217', 'w19', .5); if (k > 0) { put(A`والنصف الأخير؟`, 1850, 760, 116 * k, { al: 'r', c: K.y }); } TM(130, 220, at('217', 'e') - .1, at('218') - .1);
};
const M1 = V1.map.map(s => Array.from({ length: 36 }, (_, j) => Array.from({ length: 36 }, (_, i) => parseInt(s[i * 36 + j], 36) / 35)));
const edge = () => {
  const t = B.T; page(1, G9); const z = ss(0, 1, q('218', 'w8', .7)), X = 640, Y = 640, R = 360; if (z < 1) alpha(1 - z, () => { disc(X, Y, R, 1); PL.forEach(([x, y], i) => { whirl(X + x, Y + y, 104, { core: .55, rows: [[.80, 9]], L: .34 }); hb(X + x, Y + y, 42, i + 1, { n: 0, lit: .3 }); }); const u = fade('218', 'w1', .5), h = t * .9; ring(X, Y, R, { c: SC[3], w: 26, a: .85 * u }); for (let i = 0; i < 26; i++) { const v = h - i * .05; dot(X + R * Math.cos(v), Y - R * Math.sin(v), 15 * (1 - i / 30), '#e6dcff', { a: u * (1 - i / 26) }); } hb(X + R * Math.cos(h), Y - R * Math.sin(h), 54, 4, { n: 0, a: u, lit: .5 }); });
  if (z > 0) alpha(z, () => { const x = 250, y = 230, S = 780; rrect(x - 14, y - 14, S + 28, S + 28, 10, '#0d2029', { s: '#8fb3c4', w: 5 }); const c = (r, g, b) => v => [18, 32, 41].map((e, k) => Math.round(lerp(e, [r, g, b][k], Math.sqrt(v)))); heatmap('l26edge', M1[1], x, y, S, S, c(180, 140, 255), { a: 1, frame: 0 }); const b = fade('218', 'w14', .5); clip(x + S * .27, y + S * .27, S * .46, S * .46, () => heatmap('l26mid', M1[0], x, y, S, S, c(255, 255, 255), { a: b, frame: 0 })); hb(x + S / 2, y + S / 2 - 150, 52, 1, { n: 0, a: b, lit: .4 }); });
  wr(A`على الحافّة!`, 1850, 340, 124, '218', 'w1', { c: K.y }); wr(A`هكذا رآه الحاسوب:`, 1850, 560, 80, '218', 'w8', {}); wr(A`نصف مع الدوّامة`, 1850, 700, 84, '218', 'w14', { c: SC[0] }); wr(A`ونصف على الحافّة`, 1850, 840, 84, '218', 'w16', { c: SC[3] });
};
export const s2c = [{ n: 'graphene', from: '213', f: graphene }, { n: 'trick', from: '214', f: trickPage }, { n: 'crystal', from: '215', f: crystal }, { n: 'two', from: '216', f: two }, { n: 'ask2', from: '217', f: ask }, { n: 'edge', from: '218', f: edge }];
