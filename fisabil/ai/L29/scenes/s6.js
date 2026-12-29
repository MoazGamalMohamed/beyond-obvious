// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins them, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, WRI, DIR, QU, BAD, KNO, VOT, GREY, PAPER, INK } from './kit.js';
import { cols, ledger, recall, file } from '../../engine/endkit.js';
const P = 9;
const board = () => { page(P, null); const T = A`السبّورة كلّها`; cols('601', T, [
    ['602', A`ماذا تعطيه الكتابة؟`, 1590, [[M`H(A\mid Q,C)=H(A\mid Q)`, 'w4', K.w, 84], [M`L\ \to\ L\,(m+1)`, 'w8', WRI], [A`معادلة حركة، والنصّ حالتها`, 'w17']]],
    ['603', A`وإذا أخطأ في خطوة؟`, 960, [[A`تصويت الأغلبيّة`, 'w8'], [A`جمع على كلّ المسارات`, 'w12', VOT], [A`يقلّل التباين، لا التحيّز`, 'w22']]],
    ['604', A`من جوابه الأخير وحده؟`, 330, [[M`\varepsilon'=\varepsilon\,\frac{1-\lambda^{k-1}}{1+4\lambda^{k}}`, 'w8', K.w, 78], [M`\nabla J=\mathbb{E}\left[R\,\nabla\ln\pi_\theta\right]`, 'w8', KNO], [A`ما دام {m|\lambda^k} ليس قريبًا من {m|0}`, 'w12']]]]);
  wr(A`ما لا يُحسب بعمق ثابت دفعة واحدة، يُحسب خطوة خطوة`, 960, 900, 78, '605', 'w5', { al: 'c', c: QU }); wr(A`والتكلفة وقت أطول وقت الاستدلال، لا نموذج أكبر`, 960, 1030, 74, '605', 'w15', { al: 'c' }); };
const debts = () => { page(P, null); ledger('606', [[A`لماذا يصيب أكثر إذا كتب خطواته؟`, 'w4', 'paid', 'w13'], [A`كيف يجيب عمّا ليس في بيانات تدريبه؟`, 'w16', 30, 'w26']]); };
const quiz = () => { page(P, null); recall([['607', '608', A`لماذا لا تضيف الخطوات معلومة، ومع ذلك تنفع؟`, A`مصنوعة من السؤال، لكنّ كلّ قطعة مرور جديد، فيزيد العمق`, 'w4', 'w1'],
  ['609', '610', A`متى ينقذ التصويت النموذج، ومتى لا ينقذه؟`, A`ينقذه من خطإ السحب العشوائيّ، لا من خطإ النموذج نفسه`, 'w1', 'w1'],
  ['611', '612', A`كيف يعرف الأخير خطأ في الوسط؟ ومتى ينساه؟`, A`التبديل لا يصحّح الخطأ؛ وفي الطريق الطويل تذهب {m|\lambda^k} إلى الصفر`, 'w1', 'w1']]); };
const files = () => { page(P, null); file('613', [[A`البراهين كلّها`, 'w4'], [A`المسائل مع حلولها`, 'w6'], [A`لعبة الأكواب، تدرّبونها على حاسوبكم`, 'w9']]); };
const next_ = () => { page(P, null); wr(A`المحاضرة الثلاثون`, 960, 220, 96, '614', 'w1', { al: 'c', c: K.p }); wr(A`مكتبة يبحث فيها، وآلة حاسبة`, 960, 440, 120, '614', 'w15', { al: 'c' });
  const s = pop('615', 'w8'); if (s > 0) group(960, 740, s, () => rrect(-480, -110, 960, 220, 14, PAPER, { s: '#b9a878', w: 5 })); wr(A`الخطوة الأولى:`, 1390, 770, 100, '615', 'w10', { c: INK }); wr(A`إلى اللقاء`, 960, 1020, 100, '615', 'w12', { al: 'c' }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'files', from: '613', f: files }, { n: 'next', from: '614', f: next_ }];
