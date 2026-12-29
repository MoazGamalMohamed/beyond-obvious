// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins them, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, bubble, TRU, MOD, PRX, IDK, QU, BAD } from './kit.js';
import { cols, ledger, recall, file } from '../../engine/endkit.js';
const P = 9;
const board = () => { page(P, null); const T = A`السبّورة كلّها`; cols('601', T, [
    ['602', A`لماذا يخترع؟`, 1590, [[M`m_0\approx\frac{N_1}{N}`, 'w19', TRU, 80], [A`نسبة الخطإ {m|\ge} {m|\frac{N_1}{N}-\varepsilon_N}`, 'w31'], [A`{m|N_1}: ما ذُكر مرّة واحدة`, 'w22']]],
    ['603', A`هل يعرف متى لا يعرف؟`, 960, [[M`\arg\min_q S(q)=p`, 'w11', MOD, 84], [A`قاعدة تقييم صادقة`, 'w11'], [A`لا نكافئ التخمين`, 'w23']]],
    ['604', A`كيف نعلّمه ما يفضّله الناس؟`, 330, [[M`\pi^*\propto\pi_{\mathrm{ref}}\,e^{r/\beta}`, 'w10', PRX, 88], [A`{m|\beta}: درجة الحرارة`, 'w15'], [A`صغيرة: تنقص المكافأة الحقيقيّة`, 'w22']]]]);
  wr(A`يتعلّم من بياناته، ومن المقياس الذي نصحّحه به`, 960, 900, 84, '605', 'w5', { al: 'c', c: QU }); wr(A`ماذا كان في بياناته؟ وعلى أيّ شيء كافأه المقياس؟`, 960, 1030, 72, '605', 'w19', { al: 'c' }); };
const debts = () => { page(P, null); ledger('606', [[A`لماذا يعطي جوابًا خاطئًا بثقة؟`, 'w4', 'paid', 'w10'], [A`لماذا يصيب أكثر إذا كتب خطواته؟`, 'w13', 29, 'w22']]); };
const quiz = () => { page(P, null); recall([['607', '608', A`متى تكون المفاجأة المتوقّعة أقلّ ما تكون؟ ولماذا؟`, A`المشتقّة بالنسبة إلى {m|q} تساوي الصفر عند {m|q=p} وحده`, 'w4', 'w1'],
  ['609', '610', A`لماذا يقدّر ما ذُكر مرّة واحدة نسبة ما لم يُذكر؟`, A`ما ذُكر مرّة واحدة كان يمكن بسهولة ألّا يُذكر أبدًا`, 'w1', 'w1'],
  ['611', '612', A`لماذا تزيد المكافأة المقدّرة، وقد تنقص الحقيقيّة؟`, A`مشتقّة المقدّرة تباينها، ومشتقّة الحقيقيّة تغاير قد يكون سالبًا`, 'w1', 'w1']]); };
const files = () => { page(P, null); file('613', [[A`البراهين كلّها`, 'w4'], [A`المسائل مع حلولها`, 'w6'], [A`البرامج الثلاثة`, 'w9']]); };
const next_ = () => { page(P, null); wr(A`المحاضرة التاسعة والعشرون`, 960, 220, 96, '614', 'w1', { al: 'c', c: K.p }); wr(A`لماذا يصيب أكثر إذا كتب خطواته قبل الجواب؟`, 960, 440, 96, '614', 'w5', { al: 'c' }); bubble(A`لا أعرف`, 960, 740, 130, pop('615', 'w13'), QU); wr(A`إلى اللقاء`, 960, 1020, 100, '615', 'w15', { al: 'c' }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'files', from: '613', f: files }, { n: 'next', from: '614', f: next_ }];
