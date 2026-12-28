// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins Lectures 29 and 30, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, QU, BAD, OUT, WOR, ARR, OLD, WRI, PAPER, INK } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 185, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`كيف يجد الصفحة؟`, 1590, [[M`\sum_w s_w>\ln N`, 'w6', WOR], [M`m<\frac{d}{2\ln N}`, 'w11', ARR]], [A`إشارة أكبر من أكبر قيم الضجيج`, 'w36']],
    ['603', A`ومتى يبحث؟`, 960, [[M`s_0-s_1\ \ge\ c`, 'w4', OUT], [A`ابحث، اقرأ، ابحث`, 'w16', K.w]], [A`لا نقيس إلّا إذا زادت المعلومة على التكلفة`, 'w23']],
    ['604', A`وهل يصدّق الصفحة؟`, 330, [[A`معلومة: نعم`, 'w6', WOR], [A`أمر: لا`, 'w9', BAD]], [A`قناة للتحكّم، وقناة للبيانات`, 'w31']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 295, 250, 590, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 335, 50, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f, c], i) => wr(m, x, 475 + i * 135, 54, id, f, { al: 'c', c })); wr(n, x, 730, 34, id, g, { al: 'c', c: K.s }); });
  wr(A`إذا أخطأ النموذج: ماذا ينقصه؟`, 960, 880, 72, '605', 'w5', { al: 'c', c: QU }); wr(A`العمق: يكتب خطواته`, 1400, 1010, 64, '605', 'w14', { al: 'c', c: WRI }); wr(A`المعلومة: يبحث`, 520, 1010, 64, '605', 'w20', { al: 'c', c: OUT }); };
const debts = () => { page(P, null); wr(A`سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU });
  card(A`سُدّد: كيف يجيب النموذج عن سؤال ليس جوابه في بيانات تدريبه؟`, 960, 450, 50, pop('606', 'w4'), { c: K.g }); const k = pop('606', 'w14'); if (k > 0) tick(1800, 450, 60, q('606', 'w14', .5));
  card(A`دين جديد: لماذا يرسم النموذج صورًا جديدة، ولا ينسخ صور تدريبه؟`, 960, 680, 48, pop('606', 'w15'), { c: QU }); wr(A`المحاضرة الحادية والثلاثون`, 960, 800, 44, '606', 'w26', { al: 'c', c: K.s }); };
const QA = [['607', 'w4', A`لماذا لا تخبرنا كلمة «في» شيئًا، وكيف نقيس ما تخبرنا به كلمة؟`, '608', A`لأنّها في كلّ الصفحات تقريبًا؛ ومفاجأة الكلمة {m|s_w=\ln(N/n_w)}`],
  ['609', 'w1', A`لماذا تضيع حقيقة في صفحة فيها حقائق كثيرة، إذا كان للصفحة متّجه واحد؟`, '610', A`نصيب كلّ حقيقة {m|1/\sqrt m}، فإذا نزل عن أكبر قيم الضجيج ضاعت`],
  ['611', 'w1', A`كيف تعلّم المفاجأة النموذج متى يطلب أداة؟`, '612', A`نُبقي الطلب إذا كان {m|s_0-s_1\ge c}، ونحذفه إذا لم يكن؛ ثمّ يتعلّم النموذج النصّ`]];
const quiz = () => { page(P, null); wr(A`أجيبوا من ذاكرتكم`, 960, 200, 80, '607', 'w1', { al: 'c', c: QU });
  QA.forEach(([id, f, m, ia, ma], i) => { const y = 380 + i * 240, k = pop(id, f); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 200, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 15, 42, id, f); wr(ma, 1620, y + 90, 38, ia, 'w1', { c: K.g }); }); };
const end = () => { page(P, null); wr(A`في ملفّ المحاضرة:`, 1500, 260, 62, '613', 'w1', { c: QU });
  [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`محرّك بحث عربيّ صغير كامل، تبنونه على حاسوبكم`, 'w9']].forEach(([m, f], i) => { const k = pop('613', f); if (k > 0) tick(1460, 355 + i * 90, 50 * k, 1); wr(m, 1400, 380 + i * 90, 54, '613', f); });
  wr(A`المحاضرة القادمة: من الضجيج إلى الصورة، خطوة خطوة`, 960, 720, 56, '614', 'w10', { al: 'c', c: K.s }); wr(A`خبر عجيب؟ ما مصدره؟`, 960, 945, 84, '615', 'w8', { al: 'c', c: WOR }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '613', f: end }];
