// s6.js: lines 601-615: the whole board (three answers, their formulas and their physical meaning), the idea that joins them, the ledger of debts, three questions from memory with their answers, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, WRI, DIR, QU, BAD, KNO, VOT, GREY, PAPER, INK } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 185, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`ماذا تعطيه الكتابة؟`, 1590, [[M`H(A\mid Q,C)=H(A\mid Q)`, 'w4', K.w], [M`L\ \to\ L\,(m+1)`, 'w8', WRI]], [A`معادلة حركة، والنصّ حالتها`, 'w17']],
    ['603', A`وإذا أخطأ في خطوة؟`, 960, [[A`تصويت الأغلبيّة`, 'w8', K.w], [A`جمع على كلّ المسارات`, 'w12', VOT]], [A`يقلّل التباين، لا التحيّز`, 'w22']],
    ['604', A`من جوابه الأخير وحده؟`, 330, [[M`\varepsilon'=\varepsilon\,\frac{1-\lambda^{k-1}}{1+4\lambda^{k}}`, 'w8', K.w], [M`\nabla J=\mathbb{E}\left[R\,\nabla\ln\pi_\theta\right]`, 'w8', KNO]], [A`ما دام {m|\lambda^k} ليس قريبًا من الصفر`, 'w12']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 295, 250, 590, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 335, 50, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f, c], i) => wr(m, x, 475 + i * 135, 46, id, f, { al: 'c', c })); wr(n, x, 730, 36, id, g, { al: 'c', c: K.s }); });
  wr(A`ما لا يُحسب بعمق ثابت دفعة واحدة، يُحسب خطوة خطوة`, 960, 890, 62, '605', 'w5', { al: 'c', c: QU }); wr(A`والتكلفة وقت أطول وقت الاستدلال، لا نموذج أكبر`, 960, 1010, 56, '605', 'w15', { al: 'c' }); };
const debts = () => { page(P, null); wr(A`سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU });
  card(A`سُدّد: لماذا يصيب النموذج أكثر إذا كتب خطواته قبل الجواب؟`, 960, 450, 50, pop('606', 'w4'), { c: K.g }); const k = pop('606', 'w13'); if (k > 0) tick(1800, 450, 60, q('606', 'w13', .5));
  card(A`دين جديد: كيف يجيب النموذج عن سؤال ليس جوابه في بيانات تدريبه؟`, 960, 680, 48, pop('606', 'w14'), { c: QU }); wr(A`المحاضرة الثلاثون`, 960, 800, 44, '606', 'w26', { al: 'c', c: K.s }); };
const QA = [['607', 'w4', A`لماذا لا تضيف الخطوات معلومة، ومع ذلك تنفع؟`, '608', A`لأنّها مصنوعة من السؤال، لكنّ كلّ قطعة تعطي مرورًا أماميًّا جديدًا، فيزيد العمق`],
  ['609', 'w1', A`متى ينقذ التصويت النموذج، ومتى لا ينقذه؟`, '610', A`ينقذه إذا كان الخطأ من السحب العشوائيّ، ولا ينقذه إذا كان في النموذج نفسه`],
  ['611', 'w1', A`كيف يعرف الجواب الأخير خطأ في الوسط، ولماذا ينساه إذا طالت سلسلة الخطوات؟`, '612', A`التبديل لا يصحّح الخطأ بنفسه؛ وفي الطريق الطويل تذهب {m|\lambda^k} إلى الصفر`]];
const quiz = () => { page(P, null); wr(A`أجيبوا من ذاكرتكم`, 960, 200, 80, '607', 'w1', { al: 'c', c: QU });
  QA.forEach(([id, f, m, ia, ma], i) => { const y = 380 + i * 240, k = pop(id, f); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 200, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 15, 42, id, f); wr(ma, 1620, y + 90, 38, ia, 'w1', { c: K.g }); }); };
const end = () => { page(P, null); wr(A`في ملفّ المحاضرة:`, 1500, 260, 62, '613', 'w1', { c: QU });
  [[A`البراهين كلّها`, 'w4'], [A`المسائل مع حلولها`, 'w6'], [A`لعبة الأكواب كاملة، تدرّبونها على حاسوبكم`, 'w9']].forEach(([m, f], i) => { const k = pop('613', f); if (k > 0) tick(1460, 355 + i * 90, 50 * k, 1); wr(m, 1400, 380 + i * 90, 54, '613', f); });
  wr(A`المحاضرة القادمة: مكتبة يبحث فيها النموذج، وآلة حاسبة`, 960, 720, 56, '614', 'w15', { al: 'c', c: K.s });
  const s = pop('615', 'w8'); if (s > 0) group(960, 945, s, () => { rrect(-330, -75, 660, 160, 12, PAPER, { s: '#b9a878', w: 5 }); }); wr(A`الخطوة الأولى:`, 1250, 965, 62, '615', 'w10', { c: INK }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '613', f: end }];
