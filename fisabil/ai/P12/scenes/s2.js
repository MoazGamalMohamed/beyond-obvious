// s2.js: lines 201-206: the coin q = 0.9, N = 10: all heads 0.9^10 = 0.35; one sequence with one tail 0.9^9 x 0.1 = 0.039; ten of them: P(K = 9) = 0.39 > 0.35 (check.py: all 1024 sequences written out)
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, coin, tick, AN, HOT, LO } from './kit.js';
const P = 1;
// a row of ten coins from right to left; t = the place of the tail (-1: none)
const row = (x, y, s, t, k) => { for (let i = 0; i < 10; i++) { const u = cl(k * 10 - i); if (u <= 0) continue; group(x - i * s * 2.3, y, u, () => coin(0, 0, s, i !== t)); } };
const task = () => { page(P, null); head(2, A`العملة`, '201'); wr(M`q=0.9`, 960, 380, 100, '201', 'w7', { al: 'c', c: AN }); row(1600, 600, 52, -1, q('201', 'w11', 1.2)); wr(M`N=10`, 960, 760, 90, '201', 'w12', { al: 'c' });
  wr(A`أرجح سلسلة واحتمالها؟`, 1500, 920, 68, '202', 'w1', { c: AN }); wr(A`واحتمال تسع صور بالضبط؟`, 1500, 1020, 68, '202', 'w6', { c: AN }); };
const go = () => { page(P, null); row(1790, 250, 40, -1, q('203', 'w8', 1)); wr(M`0.9^{10}=0.35`, 470, 265, 80, '203', 'w12', { al: 'c', c: HOT });
  const k = q('204', 'w1', 1); [0, 3, 9].forEach((t, j) => row(1790, 420 + j * 110, 40, t, cl(k * 3 - j))); wr(M`0.9^{9}\times0.1=0.039`, 470, 440, 72, '204', 'w7', { al: 'c', c: LO });
  wr(A`عشر سلاسل`, 470, 600, 72, '204', 'w23', { al: 'c', c: AN }); if (on('204', 'w23')) put(M`\vdots`, 1380, 790, 72, { al: 'c', c: K.s });
  wr(M`P(K=9)=10\times0.039=0.39`, 960, 920, 84, '205', 'w1', { al: 'c', c: AN }); wr(M`0.39>0.35`, 960, 1040, 76, '205', 'w10', { al: 'c', c: HOT }); };
const check = () => { page(P, null); wr(A`كتبنا السلاسل كلّها بالحاسوب`, 1820, 240, 72, '205', 'w19', { c: K.s }); wr(M`2^{10}=1024`, 600, 240, 80, '205', 'w21', { al: 'c' });
  const H = 520, y = 900, V = [[M`K=10`, .349, HOT], [M`K=9`, .387, AN], [M`K=8`, .194, LO], [M`K=7`, .057, LO]];
  V.forEach(([m, v, c], i) => { const k = pop('205', 'w24', .5 + i * .2); if (k <= 0) return; const x = 1450 - i * 300, h = H * v / .4 * cl(k); rrect(x - 90, y - h, 180, h, 10, c); put(m, x, y + 80, 60, { al: 'c', c: K.w }); });
  wr(M`0.35`, 1450, 900 - 520 * .349 / .4 - 30, 60, '205', 'w26', { al: 'c', c: HOT }); wr(M`0.39`, 1150, 900 - 520 * .387 / .4 - 30, 60, '205', 'w26', { al: 'c', c: AN }); if (on('205', 'w27')) tick(560, 520, 110, q('205', 'w27', .5)); };
const sum2 = () => { page(P, null); row(1550, 420, 44, -1, 1); row(1550, 560, 44, 4, 1); sumUp(A`الأرجح ليس الشائع: عدد السلاسل يغلب`, A`ولهذا لا يشبه نصّ الاختيار الجشع كلام الناس`, '206', 'w3', 'w12'); };
export const s2 = [{ n: 'task2', from: '201', f: task }, { n: 'go2', from: '203', f: go }, { n: 'check2', from: '205', cue: 'w18', f: check }, { n: 'sum2', from: '206', f: sum2 }];
