// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins them, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, bubble, TRU, MOD, PRX, IDK, QU, BAD } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 190, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`لماذا يخترع؟`, 1590, [[M`m_0\approx\frac{N_1}{N}`, 'w19'], [A`نسبة الخطإ {m|\ge} {m|\frac{N_1}{N}-\varepsilon_N}`, 'w31']], [A`{m|N_1}: ما ذُكر مرّة واحدة`, 'w22']],
    ['603', A`هل يعرف متى لا يعرف؟`, 960, [[M`\arg\min_q S(q)=p`, 'w11'], [A`قاعدة تقييم صادقة`, 'w11']], [A`والاختبار الذي يكافئ التخمين يعلّمه ألّا يقول: لا أعرف`, 'w23']],
    ['604', A`كيف نعلّمه ما يفضّله الناس؟`, 330, [[M`\pi^*\propto\pi_{\mathrm{ref}}\,e^{r/\beta}`, 'w10'], [A`الهدف {m|=} ناقص الطاقة الحرّة، و{m|\beta} درجة الحرارة`, 'w15']], [A`مكافأة مقدّرة و{m|\beta} صغيرة: تنقص الحقيقيّة`, 'w22']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 290, 270, 580, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 360, 46, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f], i) => wr(m, x, 500 + i * 130, i ? 36 : 48, id, f, { al: 'c' })); wr(n, x, 740, 34, id, g, { al: 'c', c: K.s }); });
  wr(A`النموذج يتعلّم من بيانات تدريبه، ومن المقياس الذي نصحّحه به`, 960, 900, 54, '605', 'w5', { al: 'c', c: QU }); wr(A`ماذا كان في بياناته؟ وعلى أيّ شيء كافأه المقياس؟`, 960, 1010, 54, '605', 'w19', { al: 'c' }); };
const debts = () => { page(P, null); wr(A`سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU });
  card(A`سُدّد: لماذا يعطي النموذج جوابًا خاطئًا بثقة؟`, 960, 450, 56, pop('606', 'w4'), { c: K.g }); const k = pop('606', 'w10'); if (k > 0) tick(1780, 450, 60, q('606', 'w10', .5));
  card(A`دين جديد: لماذا يصيب النموذج أكثر إذا كتب خطواته قبل الجواب؟`, 960, 680, 50, pop('606', 'w11'), { c: QU }); wr(A`المحاضرة التاسعة والعشرون`, 960, 800, 44, '606', 'w22', { al: 'c', c: K.s }); };
const QA = [['607', 'w4', A`لماذا تكون القيمة المتوقّعة للمفاجأة أقلّ ما تكون حين يعطي النموذج الاحتمال الحقيقيّ؟`, '608', A`لأنّ مشتقّتها بالنسبة إلى {m|q} لا تساوي الصفر إلّا عند {m|q=p}`],
  ['609', 'w1', A`لماذا يقدّر عدد ما ذُكر مرّة واحدة نسبة ما لم يُذكر؟`, '610', A`لأنّ ما ذُكر مرّة واحدة كان يمكن بسهولة ألّا يُذكر أبدًا`],
  ['611', 'w1', A`لماذا تزيد المكافأة المقدّرة دائمًا، وقد تنقص الحقيقيّة؟`, '612', A`مشتقّة المقدّرة تباينها، ولا يكون سالبًا؛ ومشتقّة الحقيقيّة تغاير قد يكون سالبًا`]];
const quiz = () => { page(P, null); wr(A`أجيبوا من ذاكرتكم`, 960, 200, 80, '607', 'w1', { al: 'c', c: QU });
  QA.forEach(([id, f, m, ia, ma], i) => { const y = 380 + i * 240, k = pop(id, f); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 200, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 15, 40, id, f); wr(ma, 1620, y + 90, 38, ia, 'w1', { c: K.g }); }); };
const end = () => { page(P, null); wr(A`في ملفّ المحاضرة:`, 1500, 260, 62, '613', 'w1', { c: QU });
  [[A`البراهين كلّها`, 'w4'], [A`المسائل مع حلولها`, 'w6'], [A`البرامج الثلاثة`, 'w9']].forEach(([m, f], i) => { const k = pop('613', f); if (k > 0) tick(1460, 355 + i * 90, 50 * k, 1); wr(m, 1400, 380 + i * 90, 54, '613', f); });
  wr(A`المحاضرة القادمة: لماذا يصيب النموذج أكثر إذا كتب خطواته قبل الجواب؟`, 960, 760, 50, '614', 'w1', { al: 'c', c: K.s });
  bubble(A`لا أعرف`, 960, 940, 76, pop('615', 'w13'), QU); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '613', f: end }];
