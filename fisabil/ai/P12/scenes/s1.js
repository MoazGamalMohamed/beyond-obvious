// s1.js: lines 101-106: temperature by hand: scores (2, 0), p_tau(1) = 1 / (1 + e^{-2/tau}) = 0.98, 0.88, 0.73 at tau = 1/2, 1, 2 (check.py: torch softmax); second way p^{1/tau} / sum
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, knob, AN, HOT, LO } from './kit.js';
const P = 0, T = [[M`\tau=0.5`, .98, .02], [M`\tau=1`, .88, .12], [M`\tau=2`, .73, .27]];
// two bars for one temperature: the first letter (orange) and the second (blue), heights out of 1
const pair = (x, a, b, k, lab, y = 820, H = 420) => { if (k <= 0) return; [[a, HOT, 0], [b, LO, 1]].forEach(([v, c, j]) => { const h = Math.max(6, H * v * cl(k)); rrect(x - j * 130 - 110, y - h, 100, h, 10, c); }); put(lab, x - 115, y + 80, 64, { al: 'c', c: K.w, a: cl(k) }); };
const task = () => { page(P, null); head(1, A`درجة الحرارة باليد`, '101');
  [[M`s_1=2`, 1300, HOT, 'w6', 260], [M`s_2=0`, 800, LO, 'w7', 0]].forEach(([m, x, c, f, H]) => { const k = pop('101', f); if (k > 0) { rrect(x - 70, 640 - Math.max(8, H * k), 140, Math.max(8, H * k), 6, c); } wr(m, x, 720, 72, '101', f, { al: 'c', c }); });
  wr(M`p_\tau(i)=\frac{e^{s_i/\tau}}{e^{s_1/\tau}+e^{s_2/\tau}}`, 960, 900, 84, '101', 'w12', { al: 'c' });
  wr(A`احتمال الحرف الأوّل عند`, 1500, 1040, 64, '102', 'w1', { c: AN }); wr(M`\tau=0.5,\ 1,\ 2\ ?`, 600, 1040, 72, '102', 'w5', { al: 'c', c: AN }); };
const go = () => { page(P, null); wr(M`p_\tau(1)=\frac{e^{2/\tau}}{e^{2/\tau}+e^{0}}=\frac{1}{1+e^{-2/\tau}}`, 960, 250, 84, '103', 'w8', { al: 'c' });
  T.forEach(([lab, a, b], i) => pair(1560 - i * 520, a, b, pop('104', ['w1', 'w13', 'w17'][i], .8), lab));
  [[M`0.98`, 'w9'], [M`0.88`, 'w15'], [M`0.73`, 'w19']].forEach(([m, f], i) => wr(m, 1500 - i * 520, 790 - 420 * T[i][1], 64, '104', f, { al: 'c', c: HOT }));
  wr(M`e^{-4}=0.018`, 1500, 1010, 60, '104', 'w3', { al: 'c', c: K.s }); knob(1760, 600, 70, on('104', 'w17') ? .85 : on('104', 'w13') ? .5 : .2, pop('104', 'w1')); };
const two = () => { page(P, null); wr(A`طريق ثانٍ`, 1820, 230, 80, '105', 'w1', { c: AN });
  wr(M`p_\tau(i)=\frac{p_i^{1/\tau}}{\sum_j p_j^{1/\tau}}`, 960, 390, 90, '105', 'w3', { al: 'c' });
  wr(M`p=(0.88,\ 0.12)`, 960, 620, 76, '105', 'w16', { al: 'c', c: K.s });
  wr(M`\frac{0.88^2}{0.88^2+0.12^2}=0.98`, 960, 795, 86, '105', 'w18', { al: 'c', c: HOT }); if (on('105', 'w25')) put(A`مرّة أخرى`, 960, 985, 72, { al: 'c', c: AN }); };
const sum1 = () => { page(P, null); T.forEach(([lab, a, b], i) => pair(1450 - i * 420, a, b, 1, lab, 640, 330)); sumUp(A`درجة الحرارة المنخفضة تحدّ التوزيع، والمرتفعة تسوّيه`, A`والأرجح يبقى هو نفسه عند كلّ {m|\tau}`, '106', 'w4', 'w11'); };
export const s1 = [{ n: 'task1', from: '101', f: task }, { n: 'go1', from: '103', f: go }, { n: 'two1', from: '105', f: two }, { n: 'sum1', from: '106', f: sum1 }];
