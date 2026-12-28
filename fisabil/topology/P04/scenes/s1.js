// s1.js: lines 101-113, problem 1: how many pentagons close a ball
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, rrect } from 'board';
import { pg, wr, pop, fade, term, think, answer, row, view, football, solid3, cloth3, linT, w, C5, C6, C7, blend } from './kit.js';
const G = A`نريد: عدد المخمّسات`, D = SIM.ball, SIMB = { P: D.corner, F: D.face };
const gon = (x, y, r, n, a0, c, o = {}) => { const P = Array.from({ length: n }, (_, i) => [x + r * Math.cos(a0 + i * TAU / n), y + r * Math.sin(a0 + i * TAU / n)]); poly(P, c); line([...P, P[0]], { c: o.e || '#0c1216', w: o.w ?? 7 }); return P; };
const askp = () => {
  pg(1, 1, G); football(view(480, 590, 350, B.T * .28, .32)); wr(A`مخمّسات ومسدّسات`, 1850, 360, 108, '101', 'w4', { c: K.c }); wr(A`عند كلّ ركن: ثلاثة وجوه`, 1850, 530, 100, '101', 'w7'); wr(A`فيها {m|\Y{12}} مخمّسًا`, 1850, 700, 108, '101', 'w13'); wr(A`هل نصنع كرة فيها {m|\Rd{11}}؟`, 1850, 890, 116, '101', 'w16', { c: K.y });
};
// ---- 102-104: what we know, two names, the question ----
const know = () => {
  const s4 = on('104', -.02), s3 = on('103', -.02); pg(s4 ? 1 : 0, 1, G); football(view(400, 500, 270, B.T * .22, .32)); put(M`V-E+F=2`, 1850, 330, 130, { al: 'r', c: K.y, p: q('102', 'w4', 1) });
  if (!s3) { wr(A`{m|V}: عدد الأركان`, 1850, 480, 88, '102', 'w4'); wr(A`{m|E}: عدد الأضلاع`, 1850, 610, 88, '102', 'w7'); wr(A`{m|F}: عدد الوجوه`, 1850, 740, 88, '102', 'w8'); wr(A`لكلّ سطح مغلق بلا ثقب`, 1850, 880, 84, '102', 'w13', { c: K.g }); wr(A`صيغة أويلر`, 1850, 1015, 92, '102', 'w19', { c: K.y }); wr(M`\text{Euler's formula}`, 110, 1015, 88, '9102', 0, { c: K.c }); return; }
  wr(A`{m|P}: عدد المخمّسات`, 1850, 520, 96, '103', 'w1'); wr(A`{m|X}: عدد المسدّسات`, 1850, 680, 96, '103', 'w5', { c: K.c }); wr(M`F=P+X`, 1850, 850, 116, '103', 'w8', { al: 'r', c: K.g }); if (s4) { wr(M`E=\,?\qquad V=\,?`, 110, 860, 112, '104', 'w1', { c: K.y }); think('104', 190, 985); }
};
// ---- 105-108: the count ----
const count = () => {
  const s6 = on('106', -.02), s7 = on('107', -.02), s8 = on('108', -.02), t = B.T; pg(2, 1, G);
  if (!s7) { const x = s6 ? 300 : 330, y = 470, r = 150, h = r * Math.sqrt(3) / 2; if (!s6) { gon(x + 20, y, r, 6, 0, C6); const R = r / 2 / Math.sin(PI / 5), ap = R * Math.cos(PI / 5); gon(x + 20, y - h - ap, R, 5, PI / 2 + PI / 5, C5, { e: '#9fb0b8' }); const p = pop('105', 'w10', .4); if (p > 0) line([[x + 20 - r / 2, y - h], [x + 20 + r / 2, y - h]], { c: K.y, w: 17 * p }); } else { const a = [-PI / 6, PI / 2, PI * 7 / 6]; a.forEach((f, i) => gon(x + 40 + r * Math.cos(f), y + r * Math.sin(f) - 30, r, 6, f + PI, i ? C6 : '#cfd8da')); const p = pop('106', 'w1', .4); if (p > 0) dot(x + 40, y - 30, 24 * p, K.y); } }
  if (!s7) { wr(A`كلّ مخمّس: 5 أضلاع`, 1850, 330, 88, '105', 'w4'); wr(A`كلّ مسدّس: 6 أضلاع`, 1850, 460, 88, '105', 'w7', { c: K.c }); wr(A`كلّ ضلع بين وجهين`, 1850, 600, 88, '105', 'w10', { c: K.y }); wr(M`2E=5P+6X`, 110, 850, 120, '105', 'w16'); if (s6) { wr(A`كلّ ركن بين ثلاثة وجوه`, 1850, 730, 88, '106', 'w1', { c: K.y }); wr(M`3V=5P+6X`, 110, 1020, 120, '106', 'w7'); } return; }
  wr(M`V-E+F=\frac{5P+6X}{3}-\frac{5P+6X}{2}+P+X`, 110, 330, 95, '107', 'w1'); wr(M`2X-3X+X=0`, 110, 545, 100, '107', 'w7', { c: K.c }); wr(A`يختفي عدد المسدّسات`, 1850, 545, 88, '107', 'w7', { c: K.c }); wr(M`\frac{P}{6}=2`, 110, 760, 120, '107', 'w10'); if (s8) { answer(M`P=12`, 700, 770, 180, '108', 'w1', { u: .35 }); wr(A`مهما كان عدد المسدّسات`, 1850, 770, 84, '108', 'w4'); wr(A`لا 11 ولا 13`, 1850, 960, 108, '108', 'w8', { c: K.r }); }
};
// ---- 109: what the number means ----
const mean = () => {
  pg(3, 1, A`نريد: معنى العدد 12`); const r = 120, a = [-PI / 6, PI / 2, PI * 7 / 6], X = 400, Y = 430; alpha(fade('109', 'w1'), () => { a.forEach(f => gon(X + r * Math.cos(f), Y + r * Math.sin(f), r, 6, f + PI, C6)); dot(X, Y, 16, K.y); put(M`3\times120^\circ=360^\circ`, X, 760, 88, { al: 'c' }); });
  wr(A`ركن فيه مسدّسات فقط`, 1850, 330, 92, '109', 'w4', { c: K.c }); wr(A`لا نقص فيه`, 1850, 470, 92, '109', 'w13', { c: K.c }); wr(A`كلّ مخمّس يُنقص {m|60^\circ}`, 1850, 660, 104, '109', 'w16', { c: K.y }); wr(A`نقص الكرة كلّه {m|720^\circ}`, 1850, 830, 104, '109', 'w19'); wr(M`12\times60^\circ=720^\circ`, 960, 1010, 124, '109', 'w22', { al: 'c', c: K.y });
};
// ---- 110: the torus ----
const edge = (x, y) => { let b = 9, d = 9; for (let i = -1; i <= 2; i++) for (let j = -2; j <= 3; j++) { const px = Math.floor(x) + i + (((Math.floor(y / .866) + j) % 2 + 2) % 2) * .5, py = (Math.floor(y / .866) + j) * .866, l = Math.hypot(x - px, y - py); if (l < b) { d = b; b = l; } else if (l < d) d = l; } return d - b < .16; };
const torus = () => { pg(3, 1, A`نشكّ: سطح مغلق فيه ثقب`); const V = view(520, 600, 250, B.T * .15, .75); cloth3(V, (u, v) => { const a = u * TAU, b = v * TAU; return [(1.05 + .46 * Math.cos(b)) * Math.cos(a), (1.05 + .46 * Math.cos(b)) * Math.sin(a), .46 * Math.sin(b)]; }, 168, 64, (u, v) => edge(u * 20, v * 10 * .866) ? '#18262d' : '#e9ecec', {}); wr(A`طارة من المسدّسات`, 1850, 400, 108, '110', 'w4', { c: K.c }); wr(M`V-E+F=0`, 1850, 580, 116, '110', 'w7', { al: 'r' }); wr(M`\frac P6=0`, 1850, 755, 100, '110', 'w10', { al: 'r', c: K.y }); wr(A`لا تحتاج إلى مخمّس`, 1850, 990, 108, '110', 'w13', { c: K.y }); };
// ---- 111-113: points that push each other apart ----
const test = () => {
  const s2 = on('112', -.02), s3 = on('113', -.02); pg(3, 1, A`نشكّ: نقاط تتنافر على كرة`); const V = view(400, 560, 290, B.T * .25, .3); solid3(V, SIMB, i => SIMB.F[i].length === 5 ? C5 : C6, { edge: '#0c1216', ew: 5, soft: 1 });
  if (!s2) { wr(A`نقاط تتنافر`, 1850, 400, 108, '111', 'w4'); wr(A`حول كلّ نقطة خليّة`, 1850, 570, 108, '111', 'w9', { c: K.c }); wr(A`ولا نعطيه أيّ عدد`, 1850, 740, 108, '111', 'w13', { c: K.y }); return; }
  const C = [1720, 1420, 1130, 850], y0 = 330; put(A`النقاط`, C[0], y0, 72, { al: 'c', c: K.s }); [5, 6, 7].forEach((n, i) => put([A`5 أضلاع`, A`6 أضلاع`, A`7 أضلاع`][i], C[i + 1], y0, 72, { al: 'c', c: [K.y, K.c, K.r][i] })); line([[740, y0 + 36], [1850, y0 + 36]], { c: K.d, w: 4 });
  [[0, 'w1'], [2, 'w7'], [4, 'w7']].forEach(([k, c], j) => { const r = D.rows[k], p = fade('112', c, .5); alpha(p, () => [r[0], r[2], r[3], r[4]].forEach((v, i) => num(v, C[i], y0 + 150 + j * 125, 96, { al: 'c', c: [K.w, K.y, K.c, K.r][i] }))); });
  if (!s3) { wr(A`هل أخطأنا؟`, 1300, 960, 130, '112', 'w12', { al: 'c', c: K.y }); return; } wr(A`كلّ مخمّس: نقص {m|60^\circ}، وكلّ خليّة سباعيّة: زيادة {m|60^\circ}`, 1850, 868, 66, '113', 'w7'); wr(M`19-7=12`, 1300, 1000, 124, '113', 'w16', { al: 'c', c: K.y });
};
export const s1 = [{ n: 'ask1', from: '101', f: askp }, { n: 'know1', from: '102', f: know }, { n: 'count1', from: '105', f: count }, { n: 'mean1', from: '109', f: mean }, { n: 'torus1', from: '110', f: torus }, { n: 'test1', from: '111', f: test }];
