// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins them, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, bubble, QU, OPS, SIZE, DATA } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 190, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`كيف نحسب التكلفة؟`, 1590, [[M`C\approx6ND`, 'w4'], [A`الأماميّ {m|2}، والخلفيّ {m|4}`, 'w13']], [A`لكلّ وزن في كلّ حرف`, 'w21']],
    ['603', A`كيف نقسّم الميزانيّة؟`, 960, [[M`\alpha\frac{A}{N^{\alpha}}=\beta\frac{B}{D^{\beta}}`, 'w4'], [M`N_{\rm opt}\propto C^{\,a},\ a+b=1`, 'w15']], [A`في النماذج الكبيرة: {m|a\approx b\approx 1/2}`, 'w20']],
    ['604', A`كم تكلّف الخطوة التالية؟`, 330, [[M`\mathcal{L}_{\min}-E\propto C^{-\gamma}`, 'w5'], [M`C\to2^{1/\gamma}\,C`, 'w9']], [A`لكلّ نصف من الخسارة فوق {m|E}`, 'w10']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 290, 270, 580, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 360, 48, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f], i) => wr(m, x, 500 + i * 130, 48, id, f, { al: 'c' })); wr(n, x, 750, 36, id, g, { al: 'c', c: K.s }); });
  wr(A`الخسارة والتكلفة تتبعان قوانين قوّة نقيسها`, 960, 900, 62, '605', 'w5', { al: 'c', c: QU }); wr(A`نقيسها في نماذج صغيرة، فنتحقّق منها قبل أن نمدّها`, 960, 1010, 50, '605', 'w11', { al: 'c' }); };
const debts = () => { page(P, null); wr(A`سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU });
  card(A`سُدّد: لماذا تنقص الخسارة كلّما كبر النموذج؟`, 960, 450, 56, pop('606', 'w4'), { c: K.g }); const k = pop('606', 'w10'); if (k > 0) tick(1780, 450, 60, q('606', 'w10', .5));
  card(A`دين جديد: لماذا يعطي النموذج جوابًا خاطئًا بثقة؟`, 960, 680, 56, pop('606', 'w11'), { c: QU }); wr(A`المحاضرة الثامنة والعشرون`, 960, 800, 44, '606', 'w19', { al: 'c', c: K.s }); };
const QA = [['607', 'w4', A`من أين جاءت الستّة في {m|C=6ND}؟`, '608', A`عمليّتان في المرور الأماميّ، وأربع في المرور الخلفيّ، لكلّ وزن في كلّ حرف`],
  ['609', 'w1', A`لماذا مجموع الأسّين {m|a} و{m|b} واحد؟`, '610', A`لأنّ {m|ND=C/6}: مجموع اللوغاريتمين هو {m|\log C} ناقص ثابت`],
  ['611', 'w1', A`لماذا قد يعطي الأسّ الذي نقيسه في نماذج صغيرة نتيجة خاطئة؟`, '612', A`التدريبات القصيرة والإحماء الطويل يغيّران الخسارة، فيتغيّر الأسّ`]];
const quiz = () => { page(P, null); wr(A`أجيبوا من ذاكرتكم`, 960, 200, 80, '607', 'w1', { al: 'c', c: QU });
  QA.forEach(([id, f, m, ia, ma], i) => { const y = 380 + i * 240, k = pop(id, f); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 200, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 15, 46, id, f); wr(ma, 1620, y + 90, 38, ia, 'w1', { c: K.g }); }); };
const end = () => { page(P, null); wr(A`في ملفّ المحاضرة:`, 1500, 260, 62, '613', 'w1', { c: QU });
  [[A`البراهين كلّها`, 'w4'], [A`سجلّات التدريبات كلّها`, 'w6'], [A`برنامج الطريقتين`, 'w9'], [A`المسائل مع حلولها`, 'w11']].forEach(([m, f], i) => { const k = pop('613', f); if (k > 0) tick(1460, 355 + i * 90, 50 * k, 1); wr(m, 1400, 380 + i * 90, 54, '613', f); });
  wr(A`المحاضرة القادمة: هل يعرف النموذج متى لا يعرف؟`, 960, 790, 56, '614', 'w1', { al: 'c', c: K.s });
  const k = pop('615', 'w11'); bubble(A`وعلى كم حرف ندرّبه؟`, 960, 960, 64, k, OPS); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '613', f: end }];
