// s6.js: lines 601-613: the whole board (three answers and their formulas), the thread that joins them, three questions from memory, goodbye
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, tick, WRI, DIR, QU, BAD, KNO, VOT, GREY, NUMB, cup, piece, PAPER, INK } from './kit.js';
const P = 9;
const board = () => { page(P, null); wr(A`السبّورة كلّها`, 960, 185, 76, '601', 'w1', { al: 'c', c: QU });
  const C = [['602', A`ماذا تعطيه الكتابة؟`, 1590, [[M`H(A\mid Q,S)=H(A\mid Q)`, 'w4', K.w], [M`L\ \to\ L\,(m+1)`, 'w7', WRI]], [A`وقتًا وذاكرة، لا معلومة`, 'w6']],
    ['603', A`وإذا أخطأ في خطوة؟`, 960, [[M`P(a)=\sum_{\text{roads}\to a}P(\text{road})`, 'w5', K.w], [M`(1-\varepsilon)^{k}`, 'w1', BAD]], [A`التصويت: التباين لا التحيّز`, 'w9']],
    ['604', A`من جوابه الأخير وحده؟`, 330, [[M`\varepsilon'=\varepsilon\,\frac{1-\lambda^{k-1}}{1+4\lambda^{k}}`, 'w7', K.w], [M`\lambda=1-\tfrac54\varepsilon`, 'w10', KNO]], [A`ما دام {m|\lambda^k} لم يمت`, 'w8']]];
  C.forEach(([id, t, x, E, [n, g]]) => { const k = pop(id, 'w1', .5); if (k <= 0) return; alpha(cl(k), () => rrect(x - 295, 250, 590, 520, 22, '#122730', { s: QU, w: 5 })); wr(t, x, 335, 52, id, 'w1', { al: 'c', c: QU }); E.forEach(([m, f, c], i) => wr(m, x, 475 + i * 135, i === 0 && x === 960 ? 46 : 52, id, f, { al: 'c', c })); wr(n, x, 730, 46, id, g, { al: 'c', c: K.s }); });
  wr(A`النموذج قانون، والصفحة حالة، والكتابة زمن`, 960, 890, 76, '605', 'w4', { al: 'c' }); wr(A`وما لا يُحسب دفعة واحدة، يُحسب خطوة خطوة`, 960, 1015, 76, '605', 'w10', { al: 'c', c: QU }); };
const quiz = () => { page(P, null); wr(A`أغلقوا الدفتر: ثلاثة أسئلة من الذاكرة`, 960, 210, 80, '606', 'w1', { al: 'c', c: QU });
  [['607', A`لماذا لا تضيف الخطوات معلومة، ومع ذلك تنفع؟`], ['608', A`متى ينقذ التصويت الآلة، ومتى لا ينقذها؟`], ['609', A`كيف يعرف الجواب الأخير خطأ في الوسط، ولماذا ينساه إذا طال الطريق؟`]].forEach(([id, m], i) => { const y = 400 + i * 210, k = pop(id, 'w1'); if (k <= 0) return; alpha(cl(k), () => { rrect(150, y - 80, 1620, 150, 20, '#122730', { s: K.s, w: 4 }); dot(1700, y - 5, 40, QU); }); put([M`1`, M`2`, M`3`][i], 1700, y + 14, 50, { al: 'c', c: K.bg, a: k }); wr(m, 1620, y + 20, 54, id, 'w2'); }); };
const end = () => { page(P, null); wr(A`إذا أجبتم بكلامكم أنتم، فالمحاضرة لكم`, 960, 230, 80, '610', 'w1', { al: 'c', c: QU }); wr(A`في ملفّ المحاضرة:`, 1500, 390, 64, '611', 'w1');
  [[A`البراهين كلّها`, 'w4'], [A`مسائل مع حلولها`, 'w6'], [A`لعبة الأكواب كاملة، تدرّبونها على حاسوبكم`, 'w9']].forEach(([m, f], i) => { const k = pop('611', f); if (k > 0) tick(1460, 465 + i * 90, 48 * k, 1); wr(m, 1400, 488 + i * 90, 58, '611', f); });
  wr(A`المحاضرة القادمة: مكتبة وآلة حاسبة في يد النموذج`, 960, 800, 64, '612', 'w17', { al: 'c', c: K.s }); const s = pop('613', 'w8'); if (s > 0) group(960, 945, s, () => { rrect(-330, -75, 660, 160, 12, PAPER, { s: '#b9a878', w: 5 }); }); wr(A`الخطوة الأولى:`, 1250, 965, 62, '613', 'w10', { c: INK }); };
export const s6 = [{ n: 'board', from: '601', f: board }, { n: 'quiz', from: '606', f: quiz }, { n: 'end', from: '610', f: end }];
