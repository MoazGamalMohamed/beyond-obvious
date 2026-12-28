// s0.js: lines 001-007: four cones on the face of tin telluride, the same crystal with lead has none, the three questions of the table and the fourth that it does not ask, a file that enters a computer, the five steps
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, cl, lerp, io, line, arrow, dot, ring, poly, alpha, TAU, PI, num, group, rrect, clip } from 'board';
import { view, page, wr, pop, fade, road, cross, tick, linT, w, glow, src, SIM, INK, PANEL, PRIM, salt, faceMap, cone1, paper, tile, mid, SN, TE, PBM, SB, PB, GP, GM, ATOMS, KN, blend } from './kit.js';
const P0 = () => page(9, null), BROWN = '#b2402f';
// ---- 001: light on the face of a crystal, electrons fly out, the picture shows four cones ----
const cones = () => {
  const t = B.T; P0(); const a = fade('001', -.03, .5), V = view(400, 800, 130, .55, .42, .02), lit = fade('001', 'w7', .5), out = fade('001', 'w12', .5); salt(V, 5, { a, r: .17 }); const T = V.p([0, 0, 1.05]);
  if (lit > 0) { poly([[40, 300], [96, 262], [T[0] + 46, T[1] - 8], [T[0] - 40, T[1] + 22]], '#b48cff', .55 * lit); glow(T[0], T[1], 150, 80, .7 * lit, '190,150,255'); }
  if (out > 0) for (let i = 0; i < 9; i++) { const u = (t * .55 + i / 9) % 1, x = lerp(T[0], 830, u), y = lerp(T[1], 440 + 46 * Math.sin(i * 2.3), u); dot(x, y, 12, '#8fd0ec', { a: out * Math.sin(PI * u) }); }
  const s = fade('001', 'w15', .5); if (s > 0) { rrect(860, 300, 560, 640, 16, '#0a1319', { s: '#8fb3c4', w: 6, a: s }); alpha(s, () => faceMap(view(1140, 660, 220, .45, .42, .05), { lines: 0, on: [fade('001', 'w18', .5), fade('001', 'w22', .4), fade('001', 'w22', 1.0), fade('001', 'w23', 1.0)] })); }
  num('2012', 1850, 250, 100, { al: 'r', c: K.w, a: fade('001', 0, .5) }); wr(A`سطح بلّورة`, 1850, 410, 84, '001', 'w8', {}); wr(A`مخروط ديراك`, 1850, 560, 84, '001', 'w18', { c: K.y }); wr(M`\mathrm{Dirac\ cone}`, 1850, 650, 62, '001', 'w18', { al: 'r', c: K.c }); wr(A`وثلاثة مثله!`, 1850, 820, 92, '001', 'w21', { c: K.g }); src(M`\mathrm{Tanaka\ et\ al.,\ Nature\ Physics\ 8,\ 800\ (2012)}`, 960, 1050, fade('001', 'w5', .6), 46);
};
// ---- 002: the crystal; four inversions are an even number; the table says zero ----
const invert = (x, y, s, u, a = 1) => { if (a <= 0) return; alpha(a, () => { const up = k => .30 + .55 * k * k; for (const [g, c, d] of [[-1, PB, SB], [1, SB, PB]]) for (let i = 0; i < 40; i++) { const k = -1 + i / 20, h = k + .05, m = 1 - ss(.22, .5, Math.abs(k + .025)); line([[x + s * k, y + g * s * up(k)], [x + s * h, y + g * s * up(h)]], { c: blend(c, d, m * u), w: s * .1 }); } }); };
const even = () => {
  P0(); const V = view(440, 560, 205, .5, .4, .02); salt(V, 5, { a: fade('002', -.03, .4), r: .19 }); const c = fade('002', 'w4', .5); if (c > 0) { dot(150, 970, 26, SN, { a: c }); put(M`\mathrm{Sn}`, 196, 990, 70, { a: c }); dot(420, 970, 32, TE, { a: c }); put(M`\mathrm{Te}`, 470, 990, 70, { a: c }); }
  wr(A`تيلوريد القصدير`, 1850, 260, 92, '002', 'w2', { c: K.y }); wr(M`\mathrm{SnTe}`, 1120, 256, 84, '002', 'w3', { al: 'l', c: K.c });
  [0, 1, 2, 3].forEach(i => { const p = pop('002', i ? 'w12' : 'w9', .4 + i * .15); if (p > 0) group(1010 + i * 235, 470, p, () => { rrect(-100, -115, 200, 230, 14, PANEL, { s: PRIM, w: 4 }); invert(0, 0, 80, 1); }); });
  wr(A`أربعة انقلابات: عدد زوجيّ`, 1850, 710, 80, '002', 'w14', {}); const z = pop('002', 'w22', .5); if (z > 0) group(1340, 850, z, () => { rrect(-120, -82, 240, 164, 18, '#efe6d0', { s: '#b9a778', w: 5 }); mid(M`0`, 0, 0, 130, { c: INK }); }); wr(A`الجدول:`, 1850, 880, 88, '002', 'w20', { c: K.s }); wr(A`لا مخاريط محميّة!`, 1850, 1030, 88, '002', 'w23', { c: K.r });
};
// ---- 003: tin against lead ----
const lead = () => {
  P0(); [[480, M`\mathrm{SnTe}`, 1, 0], [1440, M`\mathrm{PbTe}`, 0, 'w5']].forEach(([x, m, inv, c], j) => { const a = fade('003', c, .5); if (a <= 0) return; alpha(a, () => { rrect(x - 440, 180, 880, 700, 26, PANEL, { s: PRIM, w: 4 }); put(m, x, 270, 88, { al: 'c', c: K.c }); salt(view(x - 260, 480, 88, .5, .4, .02), 4, { r: .23, k: [j ? PBM : SN, TE] }); const s = j ? fade('003', 'w14', .5) : fade('003', 'w3', .5); invert(x + 30, 480, 100, inv, s); const V = view(x + 290, 530, 92, .45, .42, .05); faceMap(V, { lines: 0, on: j ? 0 : 1 }); });
    if (j) cross(x + 290, 530, 110, q('003', 'w19', .6)); wr(j ? A`لا انقلاب، ولا مخاريط` : A`انقلاب، وأربعة مخاريط`, x, 810, 72, '003', j ? 'w16' : 'w3', { al: 'c', c: j ? K.s : K.y }); });
  wr(A`المخاريط حقيقيّة، وسببها الانقلاب`, 960, 1010, 96, '003', 'w22', { al: 'c', c: K.g });
};
// ---- 004: three questions, and the fourth ----
const asks = () => {
  P0(); const N = [A`عكس الزمن`, A`تبديل الجسيمات بالثقوب`, A`التناظر الكيراليّ`], C = ['w9', 'w11', 'w14'], G = [M`\mathcal{T}`, M`\mathcal{C}`, M`\mathcal{S}`]; const a = fade('004', -.03, .4); alpha(a, () => rrect(980, 210, 870, 590, 26, '#efe6d0', { s: '#b9a778', w: 5 })); put(A`الجدول يسأل عن:`, 1800, 310, 78, { c: '#6b5b34', a });
  N.forEach((m, i) => { const p = pop('004', C[i], .5); if (p > 0) group(1735, 420 + i * 140, p, () => { dot(0, 0, 54, ['#0b5fa5', '#c4470f', '#17845a'][i]); mid(G[i], 0, 0, 74, { c: '#ffffff' }); }); wr(m, 1650, 445 + i * 140, 70, '004', C[i], { c: INK }); });
  const b = fade('004', 'w18', .5); if (b > 0) { salt(view(450, 500, 200, .5 + .12 * Math.sin(B.T * .6), .4, .02), 5, { a: b, r: .19 }); }
  wr(A`ولم يسأل:`, 1850, 900, 84, '004', 'w16', { c: K.s }); wr(A`كيف تترتّب الذرّات؟`, 960, 1030, 116, '004', 'w19', { al: 'c', c: K.y });
};
// ---- 005: the name ----
const name = () => {
  P0(); const p = fade('005', 'w9', .8); salt(view(480, 580, 215, .5, .36, .02), 5, { r: .19, plane: p > 0 ? 1 : 0, pa: p }); if (p > 0) put(A`مستوى المرآة`, 480, 1040, 72, { al: 'c', c: '#bfe9ff', a: p });
  wr(A`سؤال اليوم`, 1850, 280, 84, '005', 'w7', { c: K.s }); wr(A`ترتيب الذرّات يحمي`, 1850, 470, 92, '005', 'w11', {}); wr(A`حالات السطح`, 1850, 590, 92, '005', 'w14', {}); wr(A`العازل الطوبولوجيّ البلّوريّ`, 1850, 800, 88, '005', 'w16', { c: K.y }); wr(M`\mathrm{Topological\ crystalline\ insulator}`, 1850, 910, 56, '005', 'w16', { al: 'r', c: K.c });
};
// ---- 006: a file goes into the computer ----
export const fileCard = (x, y, s, o = {}) => group(x, y, s, () => { poly([[-90, -120], [50, -120], [90, -80], [90, 120], [-90, 120]], '#f3ead3'); poly([[50, -120], [50, -80], [90, -80]], '#cdbf97'); if (o.name) put(o.name, 0, -34, 54, { al: 'c', c: INK }); [0, 1, 2, 3].forEach(i => line([[-64, 6 + i * 28], [i === 3 ? 10 : 60, 6 + i * 28]], { c: '#8a7d5c', w: 8 })); });
export const screenOf = (x, y, s, f) => group(x, y, s, () => { rrect(-260, -190, 520, 340, 24, '#c9d3da', { s: '#6f8290', w: 6 }); rrect(-232, -162, 464, 284, 12, '#0c1a21'); poly([[-60, 150], [60, 150], [90, 214], [-90, 214]], '#9fb0ba'); rrect(-150, 206, 300, 24, 10, '#c9d3da'); if (f) f(); });
const bulbs = (x, y, s, on1) => group(x, y, s, () => { if (on1 > 0) glow(0, 0, 120, 120, .9 * on1, '255,210,74'); dot(0, 0, 60, blend('#3d5a67', K.y, on1)); rrect(-26, 54, 52, 44, 8, '#9fb0ba'); });
const file = () => {
  const t = B.T; P0(); const u = ss(0, 1, linT(w('006', 7), w('006', 12) + .3)), X = 560, Y = 520; if (u < 1) group(lerp(150, X, u), lerp(700, Y, u), lerp(1.5, .35, u), () => fileCard(0, 0, 1, { name: M`\mathrm{CIF}` }));
  screenOf(X, Y, 1.35, () => { const k = fade('006', 'w12', .5); if (k > 0) alpha(k, () => { const V = view(-90, -20, 66, t * .6, .4, 0); salt(V, 3, { r: .30 }); }); }); bulbs(X + 190, Y - 40, 1.0, fade('006', 'w16', .5));
  wr(A`هل هي طوبولوجيّة؟`, 1850, 330, 88, '006', 'w14', { c: K.y }); wr(A`وقد جُرّب ذلك على`, 1850, 540, 76, '006', 'w18', {}); num('96 000'.replace(' ', ''), 1850, 730, 160, { al: 'r', c: K.g, a: fade('006', 'w21', .5) }); wr(A`ملفّ`, 1290, 725, 88, '006', 'w23', {}); wr(A`والنتيجة مفاجئة!`, 960, 1030, 96, '006', 'w25', { al: 'c', c: K.y });
};
// ---- 007: the five steps ----
const path = () => { page(9, null); road('007', A`الطريق خمس خطوات`, ['w5', 'w8', 'w14', 'w17', 'w22'], [
  () => paper(0, 0, 80, .32 + .2 * Math.sin(B.T * 1.5), { pts: 0 }), () => { line([[0, -92], [0, 82]], { c: '#b2402f', w: 6, dash: [16, 10] }); for (let i = 0; i < 6; i++) { const h = B.T * .8 + i * PI / 3; dot(72 * Math.cos(h), 26 * Math.sin(h), 13 + 4 * Math.sin(h), i % 2 ? '#0b5fa5' : '#c4470f'); } line(Array.from({ length: 41 }, (_, i) => [72 * Math.cos(i / 40 * TAU), 26 * Math.sin(i / 40 * TAU)]), { c: '#8a7d5c', w: 3 }); }, () => { rrect(-62, -76, 124, 124, 4, '#8fb3c4', { s: '#3d5a67', w: 4 }); [[-62, -76], [62, -76], [62, 48], [-62, 48]].forEach(([x, y]) => dot(x, y, 19 + 3 * Math.sin(B.T * 3), '#e0a21a')); }, () => tile(0, -12, 150, ATOMS[8] || [], {}), () => { fileCard(-34, -14, .62); ring(44, 10, 40, { c: '#0b5fa5', w: 11 }); line([[72, 40], [104, 74]], { c: '#0b5fa5', w: 16 }); }],
  [A`المرآة`, A`المحور`, A`الأركان`, A`بطاقة النطاق`, A`كلّ البلّورات`]); };
export { invert, bulbs };
export const s0 = [{ n: 'cones', from: '001', f: cones }, { n: 'even', from: '002', f: even }, { n: 'lead', from: '003', f: lead }, { n: 'asks', from: '004', f: asks }, { n: 'name', from: '005', f: name }, { n: 'file', from: '006', f: file }, { n: 'path', from: '007', f: path }];
