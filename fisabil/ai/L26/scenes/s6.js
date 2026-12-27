// s6.js: lines 601-614: the whole board (three answers and their formulas), the thread that joins them, the record of debts, three questions from memory, the file of the lecture, the next lecture, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, bubble, QU, ANS, OLD, FULL, MIX, LORA, BAD } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 190, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`لماذا لا يجيب؟`, 1590, [[M`q_\theta(x_t\mid x_{<t})`, 'w4'], [M`k=0,1,3:\ 0/400`, 'w7']], [A`يكمل النصّ، وهو أصغر من أن يتعلّم من الأمر`, 'w4']],
    ['603', A`كيف نعلّمه بأقلّ تغيير؟`, 960, [[M`\mathcal{L}=\frac{\sum_t m_t(-\log_2 q_\theta)}{\sum_t m_t}`, 'w5'], [M`W'=W+BA`, 'w10']], [A`ستّة من ألف من الأوزان تكفي`, 'w13']],
    ['604', A`وماذا يخسر؟`, 330, [[M`\mathcal{L}:\ 2\to10.5`, 'w3'], [M`\Delta^*=-H^{-1}\mathbf g`, 'w7']], [A`ينسى ما لا يراه، فنعيد إليه القديم`, 'w13']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 290, 270, 580, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 360, 50, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f], i) => wr(m, x, 490 + i * 130, 52, id, f, { al: 'c' })); wr(n, x, 750, 36, id, g, { al: 'c', c: K.s }); });
  wr(A`الضبط يوجّه ما عند النموذج أكثر ممّا يعلّمه جديدًا`, 960, 900, 66, '605', 'w4', { al: 'c', c: QU }); wr(A`ولهذا يكفيه القليل، ولهذا يخدعنا امتحان الكلمات التي قرأها`, 960, 1010, 52, '605', 'w13', { al: 'c' }); };
const debts = () => { page(P, null); wr(A`سجلّ الديون`, 960, 220, 90, '606', 'w1', { al: 'c', c: QU });
  card(A`سُدّد: كيف يجيب الكاتب عن سؤال`, 1300, 450, 64, pop('606', 'w4'), { c: ANS }); const k = pop('606', 'w4'); if (k > 0) tick(1740, 450, 70, q('606', 'w4', .5));
  card(A`ينتظر: لماذا ينجح تكبير النماذج، وكم يكلّف؟`, 960, 700, 64, pop('606', 'w10'), { c: QU }); };
const quiz = () => { page(P, null); wr(A`أغلقوا الدفتر: ثلاثة أسئلة من الذاكرة`, 960, 210, 80, '607', 'w1', { al: 'c', c: QU });
  [['608', A`لماذا نحسب الخسارة على حروف الجواب وحدها؟`], ['609', A`كم وزنًا تضيف الرتبة {m|r} إلى مصفوفة {m|d\times d}، ولماذا نبدأ بـ{m|B=0}؟`], ['610', A`لماذا تكشف الكلمة المخترعة ما لا تكشفه الكلمة المعروفة؟`]].forEach(([id, m], i) => { const y = 400 + i * 210, k = pop(id, 'w1'); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 150, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 20, 50, id, 'w2'); }); };
const end = () => { page(P, null); wr(A`إذا أجبتم بكلامكم أنتم، فالمحاضرة لكم`, 960, 230, 80, '611', 'w1', { al: 'c', c: QU });
  wr(A`في ملفّ المحاضرة:`, 1500, 400, 62, '612', 'w1'); [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`برنامج الضبط كاملًا، يشغّله حاسوبكم`, 'w9']].forEach(([m, f], i) => { const k = pop('612', f); if (k > 0) tick(1460, 485 + i * 95, 50 * k, 1); wr(m, 1400, 510 + i * 95, 56, '612', f); });
  wr(A`المحاضرة القادمة: لماذا تكبر النماذج العملاقة، وكم يكلّف ذلك؟`, 960, 840, 58, '613', 'w1', { al: 'c', c: K.s });
  const k = pop('614', 'w8'); bubble(A`مثنّى زرمبوق؟ زرمبوقان`, 960, 975, 64, k, ANS); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'debts', from: '606', f: debts }, { n: 'quiz', from: '607', f: quiz }, { n: 'end', from: '611', f: end }];
