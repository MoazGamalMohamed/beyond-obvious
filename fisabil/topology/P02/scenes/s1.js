// s1.js: lines 101-116, problem 1: four shapes, counted by the short way, then by the triangles
import * as B from 'board'; import SIM from 'sim'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, alpha, TAU, PI, num, group, rrect } from 'board';
import { pg, wr, pop, fade, term, tick, think, answer, hang, flat, sheetOf, SH, COUNT, turn, view, ball3, arrow3, curve3, cloth3, sph, sg, crs, dt, badge, linT, w } from './kit.js';
const X4 = [1640, 1210, 780, 350], O = [0, 0, 0], G1 = A`نريد: عدد التغطيات {m|\Y{Q}} لكلّ شكل`, QF = M`\Y{Q}=\frac{n}{2}\,\bigl[\,m_z(0)-m_z(\infty)\,\bigr]`;
// ---- 101-104: the four shapes, the definition, the short way ----
const ask = () => {
  const s2 = on('102', -.02), s3 = on('103', -.02), t = B.T; pg(s3 ? 0 : s2 ? 0 : 1, 1, G1); SH.forEach((s, i) => { const p = pop('101', `w${4 + i}`, .5); if (p > 0) group(X4[i], 400, p, () => { flat(0, 0, 320, s); badge(i + 1, 150, -150, 30); }); });
  if (!s3) { const f = fade('102', -.02); alpha(f, () => { const V = view(480, 850, 185, .25 * t, .3); ball3(V, O, 1, { grid: .5, front: () => { const L = []; const u = linT(w('102', 4), w('102', 16)); for (let k = 0; k < 40 * u; k++) { const a = Math.sqrt((k + .5) / 40) * PI, b = k * 2.39996, m = sph(PI - a, b); L.push([V.d(m)[2], m]); } L.sort((a, b) => a[0] - b[0]).forEach(([z, m]) => arrow3(V, O, m, 1, { foot: 1, w: .15, n: 8, a: z < 0 ? .35 : 1 })); } }); });
    wr(A`ننقل المتّجهات إلى مركز واحد`, 1850, 730, 84, '102', 'w3', {}); wr(A`كم مرّة تغطّي أطرافها الكرة؟`, 1850, 865, 84, '102', 'w11', { c: K.y }); term(A`عدد السكيرميون {m|\Y{Q}}`, M`\text{skyrmion number}`, 1850, 1010, 80, '102', 'w23', { id2: '9102', f2: 0 }); return; }
  wr(QF, 960, 730, 124, '103', 'w4', { d: 2.4, al: 'c' }); wr(A`{m|n}: عدد لفّات المسقط حول المركز`, 1850, 860, 70, '103', 'w5', { c: K.s }); wr(A`{m|m_z(0)}: الارتفاع في المركز`, 1850, 950, 70, '103', 'w12', { c: K.s }); wr(A`{m|m_z(\infty)}: الارتفاع في البعيد`, 1850, 1040, 70, '103', 'w16', { c: K.s }); think('104', 150, 960);
};
// ---- 105-109: one after the other ----
const RES = [M`\frac12\,(-1-1)=\Y{-1}`, M`\frac22\,(-1-1)=\Y{-2}`, M`\frac{-1}2\,(-1-1)=\Y{+1}`, M`\frac12\,(-1-0)=\Y{-\frac12}`], AN = [M`\Y{-1}`, M`\Y{-2}`, M`\Y{+1}`, M`\Y{-\frac12}`], ID = ['105', '106', '107', '109'], CUE = ['w15', 'w10', 'w8', 'w10'], END = ['w20', 'w13', 'w12', 'w14'];
const NM = [A`لفّة واحدة`, A`لفّتان`, A`لفّة عكس سيرنا`, A`لفّة، وحافّة في المستوى`];
const solve = () => {
  const c8 = on('108', -.02) && !on('109', -.02), k = on('109', -.02) ? 3 : on('107', -.02) ? 2 : on('106', -.02) ? 1 : 0, t = B.T; pg(2, 1, G1);
  SH.forEach((s, i) => { flat(X4[i] + 55, 300, 200, s, { hot: c8 ? i === 0 || i === 2 : i === k }); if (i < k || (i === k && on(ID[i], END[i]))) put(AN[i], X4[i] - 135, 335, 92, { al: 'c', p: i === k ? q(ID[i], END[i], .4) : 1 }); });
  if (c8) { [[1450, 0], [450, 2]].forEach(([X, i]) => { const V = view(X, 740, 190, .12 * Math.sin(.6 * t), .62); sheetOf(V, SH[i]); }); wr(A`السكيرميون`, 1450, 1040, 80, '108', 'w1', { al: 'c', c: K.c }); wr(A`السكيرميون المضادّ`, 450, 1040, 80, '108', 'w3', { al: 'c', c: K.o }); wr(A`المركز واحد`, 950, 590, 68, '108', 'w4', { al: 'c' }); wr(A`والحافّة واحدة`, 950, 690, 68, '108', 'w6', { al: 'c' }); wr(A`اللفّ مختلف`, 950, 830, 72, '108', 'w12', { al: 'c', c: K.y }); return; }
  alpha(fade(ID[k], -.02), () => { const V = view(480, 760, 235, .16 * Math.sin(.5 * t), .62); sheetOf(V, SH[k]); }); wr(NM[k], 1850, 560, 84, ID[k], k === 0 ? 'w1' : 'w3', { c: K.s }); wr(M`\Y{Q}=`, 950, 780, 100, ID[k], CUE[k], {}); wr(RES[k], 1150, 780, k === 2 ? 82 : 96, ID[k], CUE[k], { d: 1.6 });
  if (k === 2) term(A`السكيرميون المضادّ`, M`\text{antiskyrmion}`, 1850, 1010, 78, '107', 'w16', { id2: '9107', f2: 0 }); if (k === 3) term(A`الميرون`, M`\text{meron}`, 1850, 1010, 78, '109', 'w3', {});
};
// ---- 110: half a ball, and the edge of the cloth ----
const half = () => {
  const t = B.T; pg(3, 1, A`نشكّ: كيف يكون العدد نصفًا؟`); const V = view(560, 600, 350, .3 * t, .22), u = io(linT(at('110'), w('110', 12))); ball3(V, O, 1, { grid: .55, shadow: 1, front: () => { cloth3(V, (a, b) => sph(PI - PI / 2 * u * b, a * TAU, 1.012), 48, 12, () => '#d98a5c', { a: .92, amb: .45 }); } }); const e = fade('110', 'w14'); if (e > 0) curve3(V, Array.from({ length: 97 }, (_, i) => sph(PI / 2, i / 96 * TAU, 1.02)), { col: K.y, w: 12, back: .35, p: q('110', 'w14', 1.6) });
  wr(M`\Y{Q}=-\frac12`, 1850, 400, 130, '110', 'w3', { al: 'r' }); wr(A`الحافّة لا تجتمع في نقطة`, 1850, 620, 84, '110', 'w6', {}); wr(A`للقماش طرف`, 1850, 780, 96, '110', 'w13', { c: K.y }); wr(A`يدور مع خطّ الاستواء`, 1850, 910, 84, '110', 'w15', { c: K.y });
};
// ---- 111-113: the box in the definition ----
const DEF = M`\Y{Q}=\frac{1}{4\pi}\int\Cy{\mathbf m}\cdot\bigl(\Or{\partial_x\mathbf m}\times\Gr{\partial_y\mathbf m}\bigr)\,\dd x\,\dd y`;
const rot = (v, a) => { const c = Math.cos(a), s = Math.sin(a), u = [.36, .48, .8], k = dt(u, v) * (1 - c), n = crs(u, v); return [0, 1, 2].map(i => v[i] * c + n[i] * s + u[i] * k); };
const box = () => {
  const t = B.T, s2 = on('112', -.02), s3 = on('113', -.02); pg(3, 1, s3 ? A`نشكّ: ماذا لو عكسنا كلّ متّجه؟` : A`نشكّ: ماذا لو أدرنا كلّ المتّجهات معًا؟`); const a = .9 * Math.max(0, Math.min(t, at('113')) - w('111', 3)), k = s3 ? lerp(1, -1, io(linT(w('113', 2), w('113', 5)))) : 1, V = view(420, 620, 270, .5, .38), E = [[0, 0, 1], [.8, .1, 0], [-.05, .8, 0]].map(v => rot(v, a).map(x => x * k)), C = [K.c, K.o, K.g];
  const P = (i, j, l) => { const p = [0, 1, 2].map(d => i * E[0][d] + j * E[1][d] + l * E[2][d]); return V.p(p).slice(0, 2); }, f = fade('112', 'w4'); if (!s2) { alpha(1 - f, () => flat(480, 660, 520, SH[0], { rot: turn(0, 0, 0).map((r, i) => rot([+(i === 0), +(i === 1), +(i === 2)], -a)) })); }
  else alpha(f, () => { for (const [p, q2] of [[[0, 1, 0], [1, 1, 0]], [[0, 0, 1], [1, 0, 1]], [[0, 1, 1], [1, 1, 1]], [[1, 0, 0], [1, 1, 0]], [[0, 0, 1], [0, 1, 1]], [[1, 0, 1], [1, 1, 1]], [[1, 0, 0], [1, 0, 1]], [[0, 1, 0], [0, 1, 1]], [[1, 1, 0], [1, 1, 1]]]) line([P(...p), P(...q2)], { c: K.s, w: 4, dash: [12, 10], a: .8 }); E.map((e, i) => [V.d(e)[2], i]).sort((x, y) => x[0] - y[0]).forEach(([, i]) => arrow3(V, O, E[i], 1, { foot: 1, w: .55, c: C[i] })); });
  if (!s2) { wr(A`كلّ المتّجهات`, 1850, 480, 96, '111', 'w4', {}); wr(A`بزاوية واحدة`, 1850, 620, 96, '111', 'w7', { c: K.c }); wr(M`\Y{Q}=\,?`, 1850, 820, 130, '111', 'w9', { al: 'r' }); return; }
  wr(DEF, 800, 360, 72, '112', 'w2', { d: 1.8 }); if (!s3) { wr(A`حجم صندوق`, 1850, 600, 96, '112', 'w4', {}); wr(A`أضلاعه ثلاثة متّجهات`, 1850, 730, 84, '112', 'w6', { c: K.s }); wr(A`ندير الصندوق: الحجم لا يتغيّر`, 1850, 920, 78, '112', 'w9', { c: K.g }); }
  else { wr(M`(-1)(-1)(-1)=\Rd{-1}`, 1850, 640, 116, '113', 'w7', { al: 'r' }); wr(M`\mathbf m\to-\mathbf m:\quad\Y{Q}\to\Rd{-Q}`, 1850, 870, 116, '113', 'w14', { al: 'r' }); }
};
// ---- 114-115: the computer ----
const comp = () => {
  const t = B.T, s5 = on('115', -.02); pg(3, 1, A`نشكّ: ماذا يقول الحاسوب؟`); const u = linT(w('114', 10), at('114', 'e') + 2.4), a = Math.max(0, t - w('115', 5)); SH.forEach((s, i) => { const S = 360, y = 450; flat(X4[i], y, S, s, { rot: s5 && a > 0 ? turn(.8 * a * (1 + i * .13), .6 * a, .7 * a * (1 - .1 * i)) : null }); if (!s5 && u > 0 && u < 1) { const Y = y - S / 2 + S * u; rrect(X4[i] - S / 2, Y - 5, S, 10, 3, K.y); }
    const n = Math.floor(40 * u), v = COUNT[i][n]; if (u > 0) sg(Math.abs(v) < .005 ? 0 : Math.round(v * 100) / 100, X4[i], 790, 118, 'c', { c: u >= 1 ? K.y : K.w }); });
  wr(A`مجموع مساحات المثلّثات على الكرة، على {m|4\pi}`, 960, 930, 74, '114', 'w10', { al: 'c', c: K.s }); wr(A`ندير العزوم كيف شئنا: الأعداد ثابتة`, 960, 1035, 80, '115', 'w5', { al: 'c', c: K.g });
};
// ---- 116: seen under the microscope ----
const seen = () => {
  const t = B.T; pg(4, 1, A`السكيرميون المضادّ في المادّة`); const V = view(420, 540, 235, .14 * Math.sin(.5 * t), .72); sheetOf(V, SH[2], { n: 11, L: .42 }); wr(A`{m|2017}: صورة بالمجهر الإلكترونيّ`, 1850, 420, 74, '116', 'w7', {}); wr(A`سبيكة من المنغنيز`, 1850, 580, 80, '116', 'w15', { c: K.c }); wr(A`والبلاتين والقصدير`, 1850, 690, 80, '116', 'w18', { c: K.c });
  wr(M`\text{Magnetic antiskyrmions above room temperature}`, 1850, 860, 50, '116', 'w8', { al: 'r', c: K.y, d: 1.4 }); wr(M`\text{in tetragonal Heusler materials}`, 1850, 930, 50, '116', 'w11', { al: 'r', c: K.y, d: 1.1 }); wr(M`\text{A. K. Nayak et al., Nature 548, 561 (2017)}`, 1850, 1020, 46, '116', 'w14', { al: 'r', c: K.s, d: 1.2 });
};
export const s1 = [{ n: 'ask1', from: '101', f: ask }, { n: 'solve1', from: '105', f: solve }, { n: 'half', from: '110', f: half }, { n: 'box', from: '111', f: box }, { n: 'comp1', from: '114', f: comp }, { n: 'seen', from: '116', f: seen }];
