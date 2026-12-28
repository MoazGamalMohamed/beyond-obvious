// s5.js: lines 501-510: eight experts with shares 1/2, 1/4, 1/8, 1/16, 1/16, 0, 0, 0: sum of squares 0.336 = probability that two letters meet in one expert; effective number 1 / 0.336 = 3.0; penalty 8 x 0.336 = 2.7, at least 1;
// four million pairs of letters agree (0.335)
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, tick, AN, ONE, SEC, SOFT, NOISE, COPY, RIGHT, WRONG } from './kit.js';
const P = 4, F = [1 / 2, 1 / 4, 1 / 8, 1 / 16, 1 / 16, 0, 0, 0], FL = [M`\tfrac12`, M`\tfrac14`, M`\tfrac18`, M`\tfrac1{16}`, M`\tfrac1{16}`, M`0`, M`0`, M`0`];
const ex = (x0, y0, k, u = 700, eq = 0) => F.forEach((f, i) => { const p = cl(k * 8 - i); if (p <= 0) return; const x = x0 - i * 108, h = (lerp(f, 1 / 8, eq)) * u * p; rrect(x - 40, y0 - h, 80, h, 6, f ? ONE : SOFT); rrect(x - 40, y0 + 8, 80, 60, 8, '#16323e', { s: f || eq ? ONE : SOFT, w: 5 }); if (!eq) put(FL[i], x, y0 - h - 22, 46, { al: 'c', c: f ? ONE : SOFT }); });
const task = () => { page(P, null); head(5, A`كم خبيرًا يعمل؟`, '501'); ex(1000, 800, q('501', 'w12', 5)); wr(A`ثمانية خبراء، وأنصبتهم من الحروف`, 620, 950, 50, '501', 'w3', { al: 'c', c: K.s });
  wr(A`{m|f_i}: نصيب الخبير {m|i}`, 1820, 380, 56, '501', 'w12', { c: ONE }); wr(A`كم العدد الفعّال؟`, 1820, 580, 60, '502', 'w1', { c: AN }); wr(A`وكم حدّ العقوبة، إذا كان {m|P_i=f_i}؟`, 1820, 690, 56, '502', 'w5', { c: AN }); wr(A`وكم أقلّ قيمة له؟`, 1820, 800, 60, '502', 'w17', { c: AN }); };
const solve = () => { page(P, null); wr(M`\sum_i f_i^2=\tfrac14+\tfrac1{16}+\tfrac1{64}+\tfrac2{256}=0.34`, 960, 300, 70, '503', 'w2', { al: 'c' }); wr(A`احتمال أن يلتقي حرفان عند خبير واحد`, 960, 455, 56, '504', 'w1', { al: 'c', c: ONE });
  wr(A`العدد الفعّال: {m|n_{\rm eff}=\frac{1}{0.34}\approx3}`, 960, 590, 72, '504', 'w9', { al: 'c', c: AN });
  const k = pop('505', 'w1'); if (k > 0) alpha(cl(k), () => { for (let i = 0; i < 8; i++) rrect(1690 - i * 100, 740, 80, 80, 12, '#16323e', { s: SOFT, w: 6 }); put(A`في الذاكرة: {m|8}`, 1390, 920, 56, { al: 'c', c: SOFT }); }); const u = pop('505', 'w5'); if (u > 0) alpha(cl(u), () => { for (let i = 0; i < 3; i++) rrect(640 - i * 100, 740, 80, 80, 12, '#1d4a3a', { s: RIGHT, w: 6 }); put(A`يستعمل ما يعادل: {m|3}`, 580, 920, 56, { al: 'c', c: RIGHT }); }); };
const penalty = () => { page(P, null); ex(1000, 640, 1, 600, q('506', 'w14', 1.2)); 
  wr(A`حدّ العقوبة: {m|8\sum_i f_iP_i=8\times0.336=2.7}`, 1820, 310, 50, '506', 'w1', { c: COPY }); wr(A`أقلّ قيمة: {m|8\times8\times\frac{1}{64}=1}`, 1820, 450, 52, '506', 'w10', { c: RIGHT });
  wr(M`f_i=\tfrac18+\delta_i,\ \ \sum_i\delta_i=0`, 1820, 570, 56, '507', 'w4', { al: 'r' }); wr(M`\sum_i f_i^2=\tfrac18+\sum_i\delta_i^2\geq\tfrac18`, 1820, 700, 56, '507', 'w13', { al: 'r', c: AN });
  wr(A`التدرّج على {m|P_i}: {m|8f_i}. الأكثر نصيبًا يُنقَص أكثر`, 1820, 835, 50, '508', 'w1', { c: NOISE });
  wr(A`أربعة ملايين زوج من الحروف، التقى منها:`, 1820, 960, 48, '509', 'w3', { c: K.s }); wr(M`0.34`, 900, 960, 60, '509', 'w17', { al: 'r' }); if (on('509', 'w17')) tick(700, 940, 66, q('509', 'w17', .5)); };
const sum5 = () => { page(P, null); ex(1340, 700, 1, 560); sumUp(A`مجموع المربّعات يقيس التركّز، ومقلوبه يعدّ من يعمل فعلًا`, A`وبه يعدّ الفيزيائيّ الذرّات التي تنتشر عليها الموجة`, '510', 'w3', 'w12'); };
export const s5 = [{ n: 'task5', from: '501', f: task }, { n: 'solve5', from: '503', f: solve }, { n: 'penalty5', from: '506', f: penalty }, { n: 'sum5', from: '510', f: sum5 }];
