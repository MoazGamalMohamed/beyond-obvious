// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins them, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, bubble, QU, OPS, SIZE, DATA } from './kit.js';
import { cols, ledger, recall, file } from '../../engine/endkit.js';
const P = 9;
const board = () => { page(P, null); const T = A`السبّورة كلّها`; cols('601', T, [
    ['602', A`كيف نحسب التكلفة؟`, 1590, [[M`C\approx6ND`, 'w4', QU, 100], [A`أماميّ {m|2}، وخلفيّ {m|4}`, 'w13'], [A`لكلّ وزن في كلّ حرف`, 'w21']]],
    ['603', A`كيف نقسّم الميزانيّة؟`, 960, [[M`\alpha\frac{A}{N^{\alpha}}=\beta\frac{B}{D^{\beta}}`, 'w4', SIZE, 78], [M`N_{\rm opt}\propto C^{\,a}`, 'w15', DATA], [A`في الكبيرة: {m|a\approx b\approx1/2}`, 'w20']]],
    ['604', A`كم تكلّف الخطوة التالية؟`, 330, [[M`\mathcal{L}_{\min}-E\propto C^{-\gamma}`, 'w5', K.w, 78], [M`C\to2^{1/\gamma}\,C`, 'w9', OPS], [A`لكلّ نصف فوق {m|E}`, 'w10']]]]);
  wr(A`الخسارة والتكلفة تتبعان قوانين قوّة`, 960, 900, 92, '605', 'w5', { al: 'c', c: QU }); wr(A`نقيسها في نماذج صغيرة، ونتحقّق قبل أن نمدّها`, 960, 1030, 74, '605', 'w11', { al: 'c' }); };
const debts = () => { page(P, null); ledger('606', [[A`لماذا تنقص الخسارة كلّما كبر النموذج؟`, 'w4', 'paid', 'w10'], [A`لماذا يعطي جوابًا خاطئًا بثقة؟`, 'w13', 28, 'w19']]); };
const quiz = () => { page(P, null); recall([['607', '608', A`من أين جاءت الستّة في {m|C=6ND}؟`, A`{m|2} في المرور الأماميّ، و{m|4} في الخلفيّ، لكلّ وزن في كلّ حرف`, 'w4', 'w1'],
  ['609', '610', A`لماذا مجموع الأسّين {m|a} و{m|b} واحد؟`, A`{m|ND=C/6}: مجموع اللوغاريتمين {m|\log C} ناقص ثابت`, 'w1', 'w1'],
  ['611', '612', A`لماذا قد يخطئ أسّ قسناه في نماذج صغيرة؟`, A`التدريب القصير والإحماء الطويل يغيّران الخسارة، فيتغيّر الأسّ`, 'w1', 'w1']]); };
const files = () => { page(P, null); file('613', [[A`البراهين كلّها`, 'w4'], [A`سجلّات التدريبات كلّها`, 'w6'], [A`برنامج الطريقتين`, 'w9'], [A`المسائل مع حلولها`, 'w11']]); };
const next_ = () => { page(P, null); wr(A`المحاضرة الثامنة والعشرون`, 960, 220, 96, '614', 'w1', { al: 'c', c: K.p }); wr(A`هل يعرف النموذج متى لا يعرف؟`, 960, 460, 120, '614', 'w10', { al: 'c' }); bubble(A`وعلى كم حرف ندرّبه؟`, 960, 760, 100, pop('615', 'w11'), OPS); wr(A`إلى اللقاء`, 960, 1020, 100, '615', 'w15', { al: 'c' }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'files', from: '613', f: files }, { n: 'next', from: '614', f: next_ }];
