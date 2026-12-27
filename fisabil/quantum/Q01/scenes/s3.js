// s3.js: section 3, the beam splitter and interference (lines 301-309, 9301/9302). The splitter is a small 2x2 matrix that
// turns one path into a balanced superposition: in quantum computing it is the Hadamard gate. Its minus sign is the relative
// phase; H^2 = I. Through two splitters the |1> amplitude cancels and |0> is certain. A tunable phase phi makes the
// probability swing -> interference fringes P(0)=cos^2(phi/2); a classical mixture stays 50/50 with no fringes.
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, ring, arc, alpha, lerp, cl, ss, io, TAU, PI, num, rrect, poly } from 'board';
import { page, wr, fade, pop, term, linT, w, right, probBar, PH, A0, A1, PHC, DETC } from './kit.js';

// a small plot of P(0) vs phase phi on [0,2pi]; theory curve cos^2(phi/2) in gold; optional measured points
export const fringePlot = (x0, y0, W, H, o = {}) => {
  const a = o.a ?? 1; if (a <= 0) return; const up = cl(o.upto ?? 1);
  const mx = (phi) => x0 + phi / TAU * W, my = (P) => y0 - P * H;
  alpha(a, () => {
    // frame + axes
    line([[x0, y0 - H], [x0, y0], [x0 + W, y0]], { c: '#5f7883', w: 3 });
    const yt = (P, m) => { line([[x0 - 10, my(P)], [x0, my(P)]], { c: '#5f7883', w: 2 }); put(m, x0 - 24, my(P) + 16, 34, { al: 'r', c: K.s }); };
    yt(0, M`0`); yt(.5, M`0.5`); yt(1, M`1`);
    const xt = (phi, m) => { line([[mx(phi), y0], [mx(phi), y0 + 10]], { c: '#5f7883', w: 2 }); put(m, mx(phi), y0 + 52, 36, { al: 'c', c: K.s }); };
    xt(0, M`0`); xt(PI, M`\pi`); xt(TAU, M`2\pi`);
    put(M`\varphi`, x0 + W + 30, y0 + 14, 44, { al: 'l', c: PHC }); put(M`P(0)`, x0 - 20, y0 - H - 24, 44, { al: 'c', c: K.y });
    // theory curve
    const pts = []; for (let i = 0; i <= 120 * up; i++) { const phi = i / 120 * TAU; pts.push([mx(phi), my(Math.cos(phi / 2) ** 2)]); } if (pts.length > 1) line(pts, { c: K.y, w: 5 });
    // measured points
    if (o.pts) for (const [phi, P] of o.pts) { if (phi <= up * TAU + 1e-6) { dot(mx(phi), my(P), 7, A0); ring(mx(phi), my(P), 11, { c: A0, w: 2, a: .8 }); } }
  });
};

// ---- 301, 9301: the splitter as a 2x2 matrix -> a balanced superposition ----
const mat = () => {
  page(3, A`نريد: من أين التداخل`);
  const h = fade('301', 'w6'); if (h > 0) alpha(h, () => put(M`H=\tfrac{1}{\sqrt2}\begin{pmatrix}1&1\\[2pt]1&-1\end{pmatrix}`, 960, 420, 150, { al: 'c', c: K.w }));
  wr(A`المرآة الشاطرة مصفوفة`, 1850, 230, 76, '301', 'w1', { c: K.w });
  const g = fade('301', 'w9'); if (g > 0) alpha(g, () => put(M`H|0\rangle=\tfrac{1}{\sqrt2}\,(|0\rangle+|1\rangle)`, 960, 700, 100, { al: 'c', c: K.y }));
  term(A`شاطرة الحزمة`, M`\mathrm{Beam\ splitter}`, 1850, 880, 72, '301', 'w5', { f2: 0, id2: '9301', c: A0 });
};

// ---- 302, 9302: its name in quantum computing ----
const hada = () => {
  page(3, A`نريد: من أين التداخل`);
  alpha(.5, () => put(M`H=\tfrac{1}{\sqrt2}\begin{pmatrix}1&1\\[2pt]1&-1\end{pmatrix}`, 960, 360, 120, { al: 'c', c: K.w }));
  term(A`بوّابة هادامار`, M`\mathrm{Hadamard\ gate}`, 960, 680, 110, '302', 'w5', { f2: 0, id2: '9302', c: K.y, al: 'c' });
};

// ---- 303: the minus sign is the relative phase; apply twice -> identity ----
const minus = () => {
  page(3, A`نريد: من أين التداخل`);
  const h = fade('303', 'w2', .3); alpha(h, () => put(M`\begin{pmatrix}1&1\\[2pt]1&-1\end{pmatrix}`, 760, 520, 130, { al: 'c', c: K.w }));
  const g = fade('303', 'w3'); if (g > 0) alpha(g, () => { put(M`-`, 905, 560, 120, { al: 'c', c: PHC }); put(A`طورٌ نسبيّ`, 760, 760, 66, { al: 'c', c: PHC }); });
  wr(A`طبّقناها مرّتين`, 1760, 300, 80, '303', 'w10', { c: K.w });
  const e = fade('303', 'w13'); if (e > 0) alpha(e, () => put(M`H^2=I`, 1760, 520, 130, { al: 'r', c: K.y }));
  if (e > .5) put(A`أي لا تغيير`, 1760, 650, 60, { al: 'r', c: K.s });
};

// ---- 304-305: the photon through two splitters -> |1> cancels, |0> certain ----
const follow = () => {
  page(3, A`نريد: من أين التداخل`);
  const s1 = fade('305', 'w1', 0);                                  // after the first splitter: balanced
  wr(A`بعد الأولى: تراكبٌ متوازن`, 1850, 250, 72, '304', 'w3', { c: K.w });
  if (s1 < .01) { alpha(fade('304', 'w3'), () => { probBar(620, 820, 150, 360, .5, { c: A0, cap: M`|0\rangle` }); probBar(880, 820, 150, 360, .5, { c: A1, cap: M`|1\rangle` }); }); }
  else {
    const t = io(linT(w('305', 7), w('305', 11)));
    probBar(620, 820, 150, 360, lerp(.5, 1, t), { c: A0, cap: M`|0\rangle` }); probBar(880, 820, 150, 360, lerp(.5, 0, t), { c: t > .5 ? K.r : A1, cap: M`|1\rangle` });
    wr(A`بعد الثانية: الصفر مؤكّد`, 1850, 420, 72, '305', 'w6', { c: K.y });
    if (t > .8) put(A`سعة الواحد تلاشت`, 1850, 560, 64, { al: 'r', c: K.r });
  }
};

// ---- 306: the heart -- add the amplitudes first, then square ----
const heart = () => {
  page(3, A`نريد: من أين التداخل`);
  wr(A`لُبّ الدرس`, 960, 230, 110, '306', 'w1', { al: 'c', c: K.y });
  const h = fade('306', 'w4'); if (h > 0) alpha(h, () => put(A`نجمع السعات أوّلًا، ثمّ نُربّع`, 960, 430, 84, { al: 'c', c: K.w }));
  const g = fade('306', 'w10'); if (g > 0) alpha(g, () => { probBar(760, 860, 150, 320, 1, { c: K.y, cap: A`يُضيء` }); probBar(1020, 860, 150, 320, 0, { c: K.r, cap: A`يُظلم` }); });
};

// ---- 307: a tunable phase -> the probability swings = interference fringes ----
const fringe = () => {
  page(3, A`نريد: من أين التداخل`);
  const up = io(linT(w('307', 7), w('307', 13)));
  fringePlot(560, 760, 820, 420, { upto: up, a: fade('307', 'w3', .3) });
  wr(A`نُغيّر الطور في ذراع`, 1850, 250, 68, '307', 'w3', { c: PHC });
  term(A`أهداب التداخل`, M`\mathrm{Interference\ fringes}`, 1850, 440, 64, '307', 'w14', { f2: 0, c: K.y });
};

// ---- 308: a classical mixture stays 50/50, no fringes ----
const classical = () => {
  page(3, A`نريد: من أين التداخل`);
  const a = fade('308', 'w1', .3);
  alpha(a, () => { const x0 = 560, y0 = 760, W = 820, H = 420, my = (P) => y0 - P * H; line([[x0, y0 - H], [x0, y0], [x0 + W, y0]], { c: '#5f7883', w: 3 }); line([[x0, my(.5)], [x0 + W, my(.5)]], { c: K.s, w: 5, dash: [12, 10] }); put(M`P(0)=\tfrac12`, x0 + W / 2, my(.5) - 24, 56, { al: 'c', c: K.s }); });
  wr(A`المزيج التقليديّ`, 1850, 250, 80, '308', 'w2', { c: K.s });
  wr(A`لا أهداب فيه`, 1850, 430, 88, '308', 'w18', { c: K.r });
};

// ---- 309: the difference is superposition alone ----
const diff = () => {
  page(3, null);
  wr(A`الفرق بين التجربتين`, 960, 330, 96, '309', 'w1', { al: 'c', c: K.w });
  wr(A`هو التراكب وحده`, 960, 500, 110, '309', 'w6', { al: 'c', c: K.y });
  const h = fade('309', 'w10'); if (h > 0) alpha(h, () => put(A`التراكب ليس جهلًا`, 960, 720, 120, { al: 'c', c: PH }));
};

export const s3 = [{ n: 'mat', from: '301', f: mat }, { n: 'hada', from: '302', f: hada }, { n: 'minus', from: '303', f: minus }, { n: 'follow', from: '304', f: follow }, { n: 'heart', from: '306', f: heart }, { n: 'fringe', from: '307', f: fringe }, { n: 'classical', from: '308', f: classical }, { n: 'diff', from: '309', f: diff }];
