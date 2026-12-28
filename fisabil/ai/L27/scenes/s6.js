// s6.js: lines 601-614: the whole board (three answers and their formulas), the thread that joins them, the record of debts, three questions from memory, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, bubble, QU, OPS, SIZE, DATA } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 190, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`كيف نعدّ التكلفة؟`, 1590, [[M`C\approx6ND`, 'w4'], [A`أمام {m|2}، ورجوع {m|4}`, 'w5']], [A`ستّ عمليّات لكلّ وزن في كلّ حرف`, 'w4']],
    ['603', A`كيف نقسّم الميزانيّة؟`, 960, [[M`\alpha\frac{A}{N^{\alpha}}=\beta\frac{B}{D^{\beta}}`, 'w4'], [M`N_{\rm opt}\propto C^{\,a},\ a+b=1`, 'w15']], [A`عند الكبار يكبران معًا تقريبًا`, 'w15']],
    ['604', A`كم تكلّف الخطوة التالية؟`, 330, [[M`\mathcal{L}_{\min}-E\propto C^{-\gamma}`, 'w5'], [M`\times\,2^{1/\gamma}`, 'w9']], [A`ضعف ثابت لكلّ نصف`, 'w5']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 290, 270, 580, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 360, 48, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f], i) => wr(m, x, 500 + i * 130, 48, id, f, { al: 'c' })); wr(n, x, 750, 36, id, g, { al: 'c', c: K.s }); });
  wr(A`النموذج يتحسّن بقانون نقيسه`, 960, 900, 66, '605', 'w4', { al: 'c', c: QU }); wr(A`وتكلفته تكبر بقانون نقيسه أيضًا`, 960, 1010, 56, '605', 'w8', { al: 'c' }); };
const debts = () => { page(P, null); wr(A`سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU });
  card(A`سُدّد: كيف تكبر النماذج`, 1300, 450, 64, pop('606', 'w4'), { c: K.g }); const k = pop('606', 'w7'); if (k > 0) tick(1700, 450, 70, q('606', 'w7', .5));
  card(A`ينتظر: ما الذي لا تقوله المفاجأة؟`, 960, 700, 64, pop('606', 'w8'), { c: QU }); };
const quiz = () => { page(P, null); wr(A`أغلقوا الدفتر: ثلاثة أسئلة من الذاكرة`, 960, 210, 80, '607', 'w1', { al: 'c', c: QU });
  [['608', A`من أين جاءت الستّة في تكلفة التدريب؟`], ['609', A`لماذا يجب أن يكون مجموع الأسّين واحدًا؟`], ['610', A`لماذا قد يخدعنا أسّ نقيسه على نماذج صغيرة؟`]].forEach(([id, m], i) => { const y = 400 + i * 210, k = pop(id, 'w1'); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 150, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 20, 50, id, 'w2'); }); };
const end = () => { page(P, null); wr(A`إذا أجبتم بكلامكم أنتم، فالمحاضرة لكم`, 960, 230, 80, '611', 'w1', { al: 'c', c: QU });
  wr(A`في ملفّ المحاضرة:`, 1500, 400, 62, '612', 'w1'); [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`برامج التدريبات الاثنين والعشرين وتحليلها`, 'w9']].forEach(([m, f], i) => { const k = pop('612', f); if (k > 0) tick(1460, 485 + i * 95, 50 * k, 1); wr(m, 1400, 510 + i * 95, 56, '612', f); });
  wr(A`المحاضرة القادمة: ما لا تستطيعه هذه النماذج، وكيف نجعلها آمنة`, 960, 840, 56, '613', 'w1', { al: 'c', c: K.s });
  const k = pop('614', 'w12'); bubble(A`نكبّره، ونطعمه حروفًا بقدر حجمه`, 960, 975, 60, k, OPS); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '611', f: end }];
