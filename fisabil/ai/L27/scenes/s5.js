// s5.js: lines 501-507: the price of the next step. L - E ~ C^-gamma, gamma = alpha beta/(alpha + beta): halving the surprise above the floor costs a fixed factor 2^(1/gamma)
// (35 without the smallest budget, 200 with it), and the next half the same factor again: diminishing returns; published human text may be used up between 2026 and 2032 (Villalobos et al. 2024);
// abilities: q_agr rises from chance (1/2) to 0.996 as L falls; q_copy above chance (1/36) only at the largest budgets; jumps from all-or-nothing measures; scaling does not say where the model errs
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, plot, pts, hline, SIM, QU, OPS, SIZE, DATA, BC, LG } from './kit.js';
const P = 4; const L3 = SIM.law, Lb = SIM.law_big, T = SIM.tests;
const cost = () => { page(P, null); wr(A`المفاجأة فوق الأرضيّة تنقص بقانون قوّة أيضًا`, 1820, 200, 58, '502', 'w1');
  wr(M`\mathcal{L}_{\min}(C)-E\ \propto\ C^{-\gamma},\qquad \gamma=\frac{\alpha\beta}{\alpha+\beta}`, 960, 330, 70, '502', 'w1', { al: 'c', c: K.w });
  wr(A`لكي ننصّفها نضرب الحساب في`, 1820, 480, 52, '502', 'w10', { c: QU }); wr(M`2^{1/\gamma}`, 1050, 480, 76, '502', 'w12', { al: 'c', c: OPS });
  const k = pop('502', 'w17'); if (k > 0) { B.num(Lb.halve.toFixed(0), 820, 485, 60, { al: 'c', c: OPS }); } wr(A`إلى`, 700, 480, 50, '502', 'w19', { al: 'c', c: K.s }); const k2 = pop('502', 'w19'); if (k2 > 0) B.num(L3.halve.toFixed(0), 580, 485, 60, { al: 'c', c: OPS });
  // a staircase: each step down (half of the surprise above the floor) costs the same factor of compute
  const ka = pop('502', 'w12', 1); if (ka > 0) { arrow(330, 880, lerp(330, 1640, ka), 880, { c: K.s, w: 5 }); arrow(330, 880, 330, lerp(880, 560, ka), { c: K.s, w: 5 }); } wr(M`\log C`, 1640, 845, 42, '502', 'w12', { al: 'c', c: K.s }); wr(M`\mathcal{L}_{\min}-E`, 350, 520, 40, '502', 'w12', { al: 'l', c: K.s });
  for (let i = 0; i < 4; i++) { const kk = pop('502', i < 2 ? 'w12' : 'w23', .5 + i * .35); if (kk <= 0) continue; const x = 360 + i * 300, y = 600 + 260 * (1 - Math.pow(.5, i)), y2 = 600 + 260 * (1 - Math.pow(.5, i + 1)); alpha(cl(kk), () => { line([[x, y], [x + 300, y]], { c: OPS, w: 7 }); line([[x + 300, y], [x + 300, y2]], { c: K.c, w: 7 }); }); if (kk >= 1) put(M`\times2^{1/\gamma}`, x + 150, y - 22, 34, { al: 'c', c: OPS }); }
  term(A`تناقص الغلّة`, M`\text{diminishing returns}`, 1820, 990, 56, '503', 'w5', { id2: '9503', f2: .02 }); wr(A`كلّ خطوة أغلى من التي قبلها`, 1000, 1000, 44, '503', 'w11', { al: 'c', c: K.s }); };
const data = () => { page(P, null); wr(A`وللحروف حدّ أيضًا`, 1820, 220, 70, '504', 'w1', { c: QU });
  wr(A`النصّ البشريّ المنشور قد يُستنفد في التدريب`, 1820, 360, 56, '504', 'w4'); const x0 = 360, x1 = 1560, Y = v => x0 + (v - 2024) / (2034 - 2024) * (x1 - x0), k = pop('504', 'w11', 1);
  if (k > 0) { line([[x0, 600], [lerp(x0, x1, k), 600]], { c: K.s, w: 6 }); [2024, 2026, 2028, 2030, 2032, 2034].forEach((v, i) => { if (Y(v) > lerp(x0, x1, k)) return; line([[Y(v), 585], [Y(v), 615]], { c: K.s, w: 4 }); put([M`2024`, M`2026`, M`2028`, M`2030`, M`2032`, M`2034`][i], Y(v), 680, 42, { al: 'c', c: K.s }); }); }
  const kb = pop('504', 'w11', 1.2); if (kb > 0) rrect(Y(2026), 560, (Y(2032) - Y(2026)) * kb, 80, 10, 'rgba(255,171,94,.55)');
  wr(A`فيّالوبوس وزملاؤه، {m|2024}`, 960, 800, 48, '504', 'w20', { al: 'c', c: K.s }); };
const abil = () => { page(P, null); wr(A`هل تظهر قدرات جديدة فجأة مع الحجم؟`, 1820, 190, 58, '505', 'w1', { c: QU });
  const F = plot(240, 320, 880, 520, [3.15, 1.9, .4, 1.04], { gx: [[3, M`3.0`], [2.5, M`2.5`], [2, M`2.0`]], gy: [[.5, M`0.5`], [.75, M`0.75`], [1, M`1`]], x: M`\mathcal{L}`, y: M`q_{\rm agr}`, z: 38 });
  hline(F, .5, K.s, pop('505', 'w16', 1)); wr(A`المصادفة`, F.x + F.W - 12, F.Y(.5) - 16, 36, '505', 'w18', { al: 'r', c: K.s });
  const ord = T.slice().sort((a, b) => b.val - a.val); const kk = q('505', 'w16', 2.4); ord.forEach((t, i) => { const u = cl(kk * ord.length - i); if (u <= 0) return; const c = BC[t.name.split('_')[0].slice(1)]; dot(F.X(t.val), F.Y(t.agree), 13 * u, c); if (!t.done) dot(F.X(t.val), F.Y(t.agree), 7 * u, '#0f1d25'); });
  wr(A`تطابق التاء المربوطة بين الاسم وصفته`, 1820, 330, 46, '505', 'w10', { c: K.w }); wr(A`من النصف إلى {m|0.99}`, 1820, 410, 46, '505', 'w16', { c: K.g });
  wr(A`ونسخ سلسلة عشوائيّة:`, 1820, 520, 44, '506', 'w1', { c: K.w }); wr(A`فوق المصادفة ({m|1/36}) في أكبر الميزانيّات فقط`, 1820, 590, 40, '506', 'w4', { c: K.o });
  wr(A`فالقدرة تتبع المفاجأة، لا الحجم`, 1820, 710, 56, '506', 'w12', { c: QU }); wr(A`وبعض القفزات المنشورة جاءت من مقاييس`, 1820, 800, 38, '506', 'w17', { c: K.s }); wr(A`لا تعرف إلّا الصواب الكامل أو الخطأ الكامل`, 1820, 860, 38, '506', 'w23', { c: K.s });
  card(A`التكبير ينقص المفاجأة بقانون نقيسه، ولا يقول أين يخطئ النموذج`, 960, 990, 48, pop('507', 'w1'), { c: QU }); };
export const s5 = [{ n: 'cost', from: '501', f: cost }, { n: 'data', from: '504', f: data }, { n: 'abil', from: '505', f: abil }];
