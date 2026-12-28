// s2.js: lines 201-209: all pictures N(0, 4), pictures of the digit c N(2, 1); guided score -x/4 + 3 [(2 - x) + x/4] = 6 - 2.5 x: a normal distribution with mean 2.4 and variance 0.4; 200 000 walkers agree (2.40, 0.41)
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, plot, fn, key, tick, AN, RIGHT, ONE, SEC, SOFT, NOISE } from './kit.js';
const P = 1, G = (m, v) => x => Math.exp(-((x - m) ** 2) / 2 / v) / Math.sqrt(2 * Math.PI * v), A0 = G(0, 4), AC = G(2, 1), AW = G(2.4, .4);
const F0 = (h = 590) => plot(230, 300, 820, h, [-5, 6, 0, .7], { gx: [[-4, M`-4`], [-2, M`-2`], [0, M`0`], [2, M`2`], [4, M`4`]], gy: [], x: M`x`, y: A`الكثافة`, z: 36 });
const task = () => { page(P, null); head(2, A`قوّة الطلب`, '201'); const F = F0(); fn(F, A0, -5, 6, q('201', 'w7', 1.4), SOFT); fn(F, AC, -5, 6, q('201', 'w15', 1.4), ONE);
  wr(A`كلّ الصور: {m|\mathcal{N}(0,\ 4)}`, 1820, 350, 58, '201', 'w7', { c: SOFT }); wr(A`متوسّط {m|0}، وتباين {m|4}`, 1820, 435, 48, '201', 'w11', { c: K.s }); wr(A`صور الرقم {m|c}: {m|\mathcal{N}(2,\ 1)}`, 1820, 540, 58, '201', 'w15', { c: ONE });
  wr(A`نضرب الفرق في {m|1+w}، و{m|w=2}`, 1820, 680, 56, '202', 'w1', { c: NOISE }); wr(A`ما متوسّط الصور التي تخرج؟`, 1820, 820, 56, '202', 'w12', { c: AN }); wr(A`وما تباينها؟`, 1820, 910, 56, '202', 'w17', { c: AN }); };
const solve = () => { page(P, null);
  wr(A`دالّة الدرجة لتوزيع طبيعيّ: {m|\frac{\mu-x}{v}}، و{m|\mu} المتوسّط، و{m|v} التباين`, 960, 290, 60, '203', 'w2', { al: 'c', c: K.s });
  wr(A`كلّ الصور: {m|g=-\frac{x}{4}}`, 1820, 440, 64, '203', 'w13', { c: SOFT }); wr(A`الرقم المطلوب: {m|g_c=2-x}`, 900, 440, 64, '203', 'w19', { c: ONE });
  wr(M`g+3\,(g_c-g)=-\tfrac{x}{4}+3\left(2-x+\tfrac{x}{4}\right)`, 960, 610, 72, '204', 'w1', { al: 'c' }); wr(M`=6-2.5\,x`, 960, 730, 84, '204', 'w14', { al: 'c', c: NOISE });
  wr(M`v=\frac{1}{2.5}=0.4`, 1400, 910, 74, '205', 'w12', { al: 'c', c: AN }); wr(M`\mu=\frac{6}{2.5}=2.4`, 560, 910, 74, '205', 'w15', { al: 'c', c: AN }); };
const result = () => { page(P, null); const F = F0(); fn(F, A0, -5, 6, 1, SOFT); fn(F, AC, -5, 6, 1, ONE); fn(F, AW, -5, 6, q('206', 'w1', 1.4), AN); const k = q('206', 'w14', .6); if (k > 0) { line([[F.X(2), F.Y(0)], [F.X(2), F.Y(.399)]], { c: ONE, w: 4, dash: [12, 10] }); line([[F.X(2.4), F.Y(0)], [F.X(2.4), F.Y(.63)]], { c: AN, w: 4, dash: [12, 10] }); }
  key(A`كلّ الصور`, 470, 360, SOFT, 1, 38); key(A`صور الرقم`, 470, 420, ONE, 1, 38); key(A`بعد التوجيه`, 470, 480, AN, pop('206', 'w1'), 38);
  wr(A`التنوّع: من {m|1} إلى {m|0.4}`, 1820, 350, 58, '206', 'w7', { c: AN }); wr(A`المتوسّط: من {m|2} إلى {m|2.4}`, 1820, 450, 58, '206', 'w14', { c: AN });
  wr(A`كلّ توزيع نابض يشدّ إلى متوسّطه`, 1820, 590, 54, '207', 'w3'); wr(A`التوجيه نابض أقسى نحو الرقم`, 1820, 680, 54, '207', 'w9', { c: ONE }); wr(A`وقوّة تبعدنا عن وسط كلّ الصور`, 1820, 770, 54, '207', 'w14', { c: SOFT });
  wr(A`مئتا ألف جسيم:`, 1820, 910, 48, '208', 'w3', { c: K.s }); wr(M`\mu=2.40,\ \ v=0.41`, 1820, 1015, 54, '208', 'w12', { al: 'r' }); if (on('208', 'w16')) tick(1270, 995, 64, q('208', 'w16', .5)); };
const sum2 = () => { page(P, null); const F = plot(560, 270, 800, 420, [-5, 6, 0, .7], { gx: [], gy: [], z: 34 }); fn(F, A0, -5, 6, 1, SOFT); fn(F, AC, -5, 6, 1, ONE); fn(F, AW, -5, 6, 1, AN);
  sumUp(A`توجيه أقوى: رقم أوضح، وتنوّع أقلّ`, A`فالصور لا تعود من توزيع البيانات كما هو`, '209', 'w3', 'w13'); };
export const s2 = [{ n: 'task2', from: '201', f: task }, { n: 'solve2', from: '203', f: solve }, { n: 'result2', from: '206', f: result }, { n: 'sum2', from: '209', f: sum2 }];
