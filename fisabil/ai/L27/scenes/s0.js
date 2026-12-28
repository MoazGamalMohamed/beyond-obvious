// s0.js: lines 001-006: nineteen language models trained from scratch, each with a fixed compute budget; at 10^14 operations the test loss of the model with 7.5 million weights is 3 bits per letter,
// of the one with 0.8 million 2.5 bits; with a budget thirty times larger the same large model goes below 2 bits, the smallest loss of all; the three questions of the lecture
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, block, SIM, QU, OPS, SIZE, BC, LG } from './kit.js';
const P = 9; const T = SIM.tests.filter(t => t.done);
const all = () => { page(P, null); wr(A`دربنا {m|19} نموذجًا لغويًّا من الصفر`, 1820, 200, 76, '001', 'w1', { c: QU });
  wr(A`لكلّ تدريب ميزانية حساب ثابتة: عدد العمليات الذي لا يتجاوزه`, 1820, 310, 54, '001', 'w8', { c: K.s });
  const order = ['1e14', '3e14', '1e15', '3e15']; let i = 0;
  order.forEach((k, r) => { const row = T.filter(t => t.name.startsWith('c' + k)).sort((a, b) => a.N - b.N);
    row.forEach((t, j) => { block(1400 - j * 210, 500 + r * 150, LG(t.N), pop('001', 'w13', .4 + (i++) * .05), BC[k], .62); }); });
  [[M`10^{14}`, '1e14'], [M`3\times10^{14}`, '3e14'], [M`10^{15}`, '1e15'], [M`3\times10^{15}`, '3e15']].forEach(([m, k], r) => wr(m, 1820, 470 + r * 150, 44, '001', 'w13', { al: 'r', c: BC[k] }));
  wr(A`عمليّة`, 1820, 1040, 44, '001', 'w14', { c: K.s }); wr(A`من مئة ألف إلى خمسة وعشرين مليون وزن`, 960, 1040, 50, '001', 'w13', { al: 'c', c: SIZE }); };
const v1 = T.find(t => t.name === 'c1e14_L6d320'), v2 = T.find(t => t.name === 'c1e14_L4d128'), v3 = T.find(t => t.name === 'c3e15_L6d320');
const race = () => { page(P, null); wr(A`بميزانية {m|10^{14}} عمليّة`, 1820, 200, 70, '002', 'w1', { c: BC['1e14'] });
  const bar = (y, n, v, c, id, f, lab) => { const k = pop(id, f, .8); if (k <= 0) return; block(1700, y + 40, LG(n), k, c); const w = 230 * v * k; rrect(1500 - w, y - 30, w, 60, 8, c); if (k >= 1) B.num(v.toFixed(2), 1480 - w, y + 16, 50, { al: 'r', c }); wr(lab, 1820, y + 120, 44, id, f, { c: K.s }); };
  bar(400, v1.N, v1.val, K.r, '002', 'w13', A`{m|7.5} مليون وزن`); bar(640, v2.N, v2.val, K.g, '002', 'w25', A`{m|0.8} مليون وزن`);
  wr(A`خسارة الاختبار: بتّ لكلّ حرف`, 1150, 310, 46, '002', 'w8', { al: 'c', c: K.s });
  wr(A`فالنموذج الأكبر ليس دائمًا الأفضل`, 960, 880, 66, '003', 'w1', { al: 'c', c: QU });
  wr(A`بميزانية أكبر ثلاثين مرّة: خسارة النموذج نفسه`, 1820, 1010, 52, '003', 'w6', { c: BC['3e15'] }); const k = pop('003', 'w16'); if (k > 0) B.num(v3.val.toFixed(2), 640, 1010, 60, { al: 'r', c: BC['3e15'] }); wr(A`أقلّ خسارة في تدريباتنا كلّها`, 430, 1010, 44, '003', 'w20', { al: 'r', c: K.s }); };
const qs = () => { page(P, null); wr(A`أسئلتنا ثلاثة`, 960, 210, 80, '004', 'w1', { al: 'c', c: QU });
  [['004', 'w3', 1590], ['005', 'w1', 960], ['006', 'w1', 330]].forEach(([id, f, x]) => { const k = pop(id, f, .5); if (k <= 0) return; alpha(cl(k), () => { rrect(x - 285, 320, 570, 560, 26, '#122730', { s: QU, w: 6 }); }); });
  wr(A`كيف نحسب`, 1590, 575, 64, '004', 'w3', { al: 'c', c: QU }); wr(A`تكلفة التدريب؟`, 1590, 675, 64, '004', 'w5', { al: 'c', c: QU });
  wr(A`كيف نقسّم الميزانية`, 960, 555, 56, '005', 'w1', { al: 'c', c: QU }); wr(A`بين عدد الأوزان`, 960, 670, 52, '005', 'w4', { al: 'c', c: QU }); wr(A`وعدد حروف التدريب؟`, 960, 760, 52, '005', 'w7', { al: 'c', c: QU });
  wr(A`كم تكلّف`, 330, 575, 64, '006', 'w1', { al: 'c', c: QU }); wr(A`الخطوة التالية؟`, 330, 675, 64, '006', 'w3', { al: 'c', c: QU }); };
export const s0 = [{ n: 'all', from: '001', f: all }, { n: 'race', from: '002', f: race }, { n: 'qs', from: '004', f: qs }];
