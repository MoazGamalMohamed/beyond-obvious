// s6.js: lines 601-614: the whole board (three answers and their formulas), the thread that joins them, the record of debts, three questions from memory, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, bubble, QU, REAL, GRE, HOT, NUC } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 190, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`من أين يأتي الاختلاف؟`, 1590, [[M`P(X=i)=p_i`, 'w5'], [A`البذرة نفسها، النصّ نفسه`, 'w8']], [A`النموذج يعطي احتمالات، ونحن نرمي النرد`, 'w5']],
    ['603', A`لماذا لا يكفي الأرجح؟`, 960, [[M`P(x)\approx2^{-NH}`, 'w9'], [M`\rho:\ 0.88\ \text{vs}\ 0.054`, 'w5']], [A`يدور في حلقة، والمعتاد ليس الأرجح`, 'w5']],
    ['604', A`كيف نضبط الجرأة؟`, 330, [[M`p_\tau\propto e^{s/\tau}`, 'w4'], [M`\sum_{i\in S}p_i\ge p`, 'w6']], [A`بدرجة الحرارة، وبقطع الذيل`, 'w4']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 290, 270, 580, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 360, 50, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f], i) => wr(m, x, 490 + i * 130, 50, id, f, { al: 'c' })); wr(n, x, 750, 36, id, g, { al: 'c', c: K.s }); });
  wr(A`الكلام الحيّ ليس أرجح الكلام`, 960, 900, 70, '605', 'w4', { al: 'c', c: QU }); wr(A`إنّه كلام معتاد، وفيه من المفاجأة قدر معلوم`, 960, 1010, 56, '605', 'w9', { al: 'c' }); };
const debts = () => { page(P, null); wr(A`سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU });
  card(A`سُدّد: كيف تكتب الآلة`, 1300, 450, 64, pop('606', 'w4'), { c: REAL }); const k = pop('606', 'w7'); if (k > 0) tick(1700, 450, 70, q('606', 'w7', .5));
  card(A`ينتظر: كيف تجيب عن سؤال؟`, 960, 700, 64, pop('606', 'w8'), { c: QU }); };
const quiz = () => { page(P, null); wr(A`أغلقوا الدفتر: ثلاثة أسئلة من الذاكرة`, 960, 210, 80, '607', 'w1', { al: 'c', c: QU });
  [['608', A`لماذا يكرّر الاختيار الجشع نفسه؟`], ['609', A`ماذا تفعل درجة الحرارة بالدرجات، وما الذي لا تفعله؟`], ['610', A`لماذا نبقي مجموعًا من الاحتمالات، لا عددًا من الحروف؟`]].forEach(([id, m], i) => { const y = 400 + i * 210, k = pop(id, 'w1'); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 150, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 20, 50, id, 'w2'); }); };
const end = () => { page(P, null); wr(A`إذا أجبتم بكلامكم أنتم، فالمحاضرة لكم`, 960, 230, 80, '611', 'w1', { al: 'c', c: QU });
  wr(A`في ملفّ المحاضرة:`, 1500, 400, 62, '612', 'w1'); [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`كلّ طرق الاختيار مكتوبة من الصفر`, 'w9']].forEach(([m, f], i) => { const k = pop('612', f); if (k > 0) tick(1460, 485 + i * 95, 50 * k, 1); wr(m, 1400, 510 + i * 95, 56, '612', f); });
  wr(A`المحاضرة القادمة: نعلّم الكاتب أن يجيب`, 960, 840, 60, '613', 'w1', { al: 'c', c: K.s });
  const k = pop('614', 'w13'); bubble(A`درجة حرارتي فوق الصفر`, 960, 975, 64, k, HOT); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '611', f: end }];
