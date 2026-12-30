// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins Lectures 29 and 30, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, QU, BAD, OUT, WOR, ARR, OLD, WRI, PAPER, INK } from './kit.js';
import { cols, ledger, recall, file } from '../../engine/endkit.js';
const P = 9;
const board = () => { page(P, null); const T = A`السبّورة كلّها`; cols('601', T, [
    ['602', A`كيف يجد الصفحة؟`, 1590, [[M`\textstyle\sum_w s_w>\ln N`, 'w6', WOR, 76], [M`m<\frac{d}{2\ln N}`, 'w11', ARR, 76], [A`إشارة فوق أكبر الضجيج`, 'w36']]],
    ['603', A`ومتى يبحث؟`, 960, [[M`s_0-s_1\ \ge\ c`, 'w4', OUT, 100], [A`ابحث، اقرأ، ابحث`, 'w16'], [A`معلومة تزيد على التكلفة`, 'w23']]],
    ['604', A`وهل يصدّق الصفحة؟`, 330, [[A`معلومة: نعم`, 'w6', WOR], [A`أمر: لا`, 'w9', BAD], [A`قناة للتحكّم، وقناة للبيانات`, 'w31']]]]);
  wr(A`إذا أخطأ النموذج: ماذا ينقصه؟`, 960, 890, 92, '605', 'w5', { al: 'c', c: QU }); wr(A`العمق: يكتب خطواته`, 1400, 1030, 80, '605', 'w14', { al: 'c', c: WRI }); wr(A`المعلومة: يبحث`, 520, 1030, 80, '605', 'w20', { al: 'c', c: OUT }); };
const debts = () => { page(P, null); ledger('606', [[A`كيف يجيب عمّا ليس في بيانات تدريبه؟`, 'w4', 'paid', 'w14'], [A`لماذا يرسم جديدًا، ولا ينسخ؟`, 'w17', 31, 'w26']]); };
const quiz = () => { page(P, null); recall([['607', '608', A`بماذا تخبرنا كلمة «في»؟ وكيف نقيس خبر الكلمة؟`, A`هي في كلّ الصفحات تقريبًا؛ ومفاجأة الكلمة {m|s_w=\ln(N/n_w)}`, 'w4', 'w1'],
  ['609', '610', A`لماذا تضيع حقيقة بين حقائق كثيرة في متّجه واحد؟`, A`نصيبها {m|1/\sqrt m}، فإذا نزل عن أكبر قيم الضجيج ضاعت`, 'w1', 'w1'],
  ['611', '612', A`كيف تعلّم المفاجأة النموذج متى يطلب أداة؟`, A`نُبقي الطلب إذا كان {m|s_0-s_1\ge c}، ثمّ يتعلّم النموذج النصّ`, 'w1', 'w1']]); };
const files = () => { page(P, null); file('613', [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`محرّك بحث عربيّ، تبنونه على حاسوبكم`, 'w9']]); };
const next_ = () => { page(P, null); wr(A`المحاضرة الحادية والثلاثون`, 960, 220, 96, '614', 'w6', { al: 'c', c: K.p }); wr(A`من الضجيج إلى الصورة، خطوة خطوة`, 960, 460, 110, '614', 'w10', { al: 'c' }); wr(A`خبر عجيب؟ ما مصدره؟`, 960, 760, 120, '615', 'w8', { al: 'c', c: WOR }); wr(A`إلى اللقاء`, 960, 1020, 100, '615', 'w12', { al: 'c' }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'files', from: '613', f: files }, { n: 'next', from: '614', f: next_ }];
