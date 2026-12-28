// s6.js: lines 601-613: the whole board (three answers and their formulas), the thread that joins Lectures 29 and 30, three questions from memory, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, tick, QU, BAD, OUT, WOR, ARR, OLD, WRI, PAPER, INK, pg } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 185, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`كيف يجد الصفحة؟`, 1590, [[M`\sum_w s_w>\ln N`, 'w6', WOR, 62], [M`m<\frac{d}{2\ln N}`, 'w12', ARR, 62]], [A`بكلماتها، وبسهمها`, 'w15']],
    ['603', A`ومتى يبحث؟`, 960, [[M`s_0-s_1\ge c`, 'w3', OUT, 70], [A`ابحث، اقرأ، ابحث`, 'w14', K.w, 56]], [A`معلومة الاختيار وتكلفة الطلب`, 'w9']],
    ['604', A`وهل يصدّق الصفحة؟`, 330, [[A`معلومة: نعم`, 'w5', WOR, 62], [A`أمر: لا`, 'w7', BAD, 62]], [A`ومع كلّ جواب مرجعه`, 'w10']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 295, 250, 590, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 335, 52, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f, c, z], i) => wr(m, x, 470 + i * 140, z, id, f, { al: 'c', c })); wr(n, x, 730, 46, id, g, { al: 'c', c: K.s }); });
  wr(A`إذا أخطأ النموذج: ماذا ينقصه؟`, 960, 880, 76, '605', 'w5', { al: 'c' }); wr(A`الوقت: يكتب خطواته`, 1400, 1010, 70, '605', 'w13', { al: 'c', c: WRI }); wr(A`المعلومة: يبحث`, 520, 1010, 70, '605', 'w18', { al: 'c', c: OUT }); };
const quiz = () => { page(P, null); wr(A`أغلقوا الدفتر: ثلاثة أسئلة من الذاكرة`, 960, 210, 80, '606', 'w1', { al: 'c', c: QU });
  [['607', A`لماذا لا تخبرنا كلمة «في» شيئًا، وكيف نقيس ما تخبرنا به كلمة؟`], ['608', A`لماذا تضيع حقيقة في صفحة مزدحمة، إذا كان للصفحة سهم واحد؟`], ['609', A`كيف تعلّم المفاجأة الآلة متى تسأل؟`]].forEach(([id, m], i) => { const y = 400 + i * 210, k = pop(id, 'w1'); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 150, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 20, 54, id, 'w2'); }); };
const end = () => { page(P, null); wr(A`إذا أجبتم بكلامكم أنتم، فالمحاضرة لكم`, 960, 230, 80, '610', 'w1', { al: 'c', c: QU }); wr(A`في ملفّ المحاضرة:`, 1500, 390, 64, '611', 'w1');
  [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`محرّك بحث عربيّ صغير كامل، تبنونه على حاسوبكم`, 'w9']].forEach(([m, f], i) => { const k = pop('611', f); if (k > 0) tick(1460, 465 + i * 90, 48 * k, 1); wr(m, 1400, 488 + i * 90, 58, '611', f); });
  wr(A`المحاضرة القادمة: من الضجيج إلى الصورة`, 960, 800, 64, '612', 'w10', { al: 'c', c: K.s }); wr(A`خبر عجيب؟ في أيّ صفحة؟`, 960, 965, 84, '613', 'w8', { al: 'c', c: WOR }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'quiz', from: '606', f: quiz }, { n: 'end', from: '610', f: end }];
