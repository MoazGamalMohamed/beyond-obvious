// s3.js: lines 301-311: two answers with rewards 11 and 10, p = 0.8 = sigmoid(z); the estimate g = (r - b) d ln pi / dz with d ln pi / dz = 1 - p = 0.2 and -p = -0.8; its mean p (1 - p) (11 - 10) = 0.16 for every b;
// standard deviation 4.08 at b = 0 (650 attempts for noise = signal), 0.24 at b = 10.8, zero at b* = 10.2 (two answers only); a million draws and 201 baselines agree
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, plot, fn, diam, key, tick, zero, SIM, AN, RIGHT, WRONG, ONE, RARE, SEC, SOFT } from './kit.js';
const P = 2, sd = b => .4 * Math.abs(11 * .2 + 10 * .8 - b);
const two = (x0, y0, k) => [[.8, 11, ONE], [.2, 10, SEC]].forEach(([p, r, c], i) => { const u = cl(k * 2 - i); if (u <= 0) return; const x = x0 - i * 300; rrect(x - 80, y0 - 420 * p * u, 160, 420 * p * u, 8, c); num(p.toFixed(1), x, y0 - 420 * p * u - 22, 54, { al: 'c', c }); put(M`r=`, x + 4, y0 + 72, 54, { al: 'r', c: K.s }); num(r, x + 14, y0 + 72, 58, { al: 'l', c: AN }); });
const task = () => { page(P, null); head(3, A`خطّ الأساس`, '301'); two(820, 760, q('301', 'w4', 2.4));
  wr(A`الجواب الأوّل باحتمال {m|p=\sigma(z)=0.8}`, 1820, 350, 58, '301', 'w12', { c: ONE }); wr(A`{m|r}: المكافأة`, 1820, 440, 52, '301', 'w5', { c: AN });
  wr(M`g=(r-b)\,\frac{\partial\ln\pi}{\partial z}`, 1820, 570, 74, '302', 'w8', { al: 'r' }); wr(A`{m|b}: خطّ الأساس، {m|\pi}: احتمال ما اختاره`, 1820, 680, 50, '302', 'w11', { c: K.s });
  wr(A`كم المتوسّط والانحراف المعياريّ إذا كان {m|b=0}؟`, 1820, 800, 54, '303', 'w1', { c: AN }); wr(A`وإذا كان {m|b} متوسّط المكافأة؟`, 1820, 890, 54, '303', 'w13', { c: AN }); wr(A`وما أفضل {m|b}؟`, 1820, 980, 54, '303', 'w17', { c: AN }); };
const solve = () => { page(P, null);
  wr(A`للأوّل: {m|\frac{\partial\ln\pi}{\partial z}=1-p=0.2}`, 1820, 290, 60, '304', 'w5', { c: ONE }); wr(A`وللثاني: {m|-p=-0.8}`, 860, 290, 60, '304', 'w10', { c: SEC });
  wr(A`ومتوسّطهما صفر: {m|0.8\times0.2-0.2\times0.8=0}`, 960, 420, 58, '304', 'w16', { al: 'c' });
  wr(A`طرح عدد ثابت لا يغيّر المتوسّط:`, 1820, 560, 58, '305', 'w1', { c: K.s }); wr(M`\overline{g}=p\,(1-p)\,(11-10)=0.16`, 560, 560, 66, '305', 'w11', { al: 'c', c: AN });
  const k = pop('306', 'w1'); if (k > 0) { zero(420, 1300, 800, A`صفر`); wr(A`بلا خطّ أساس، {m|b=0}`, 1820, 676, 52, '306', 'w1', { c: K.s }); const u = q('306', 'w5', .5), v = q('306', 'w9', .5);
    if (u > 0) arrow(1100, 800, 1100, 800 - 55 * u, { c: ONE, w: 14, h: 26 }); if (v > 0) arrow(700, 800, 700, 800 + 200 * v, { c: SEC, w: 14, h: 34 }); wr(M`11\times0.2=2.2`, 1140, 755, 50, '306', 'w5', { al: 'l', c: ONE }); wr(M`-10\times0.8=-8`, 740, 940, 50, '306', 'w9', { al: 'l', c: SEC }); }
  wr(A`الانحراف المعياريّ {m|4.08}`, 1820, 940, 60, '306', 'w17', { c: WRONG }); };
const result = () => { page(P, null);
  const F = plot(230, 300, 780, 580, [9.4, 11.2, 0, .5], { gx: [[9.5, M`9.5`], [10, M`10`], [10.5, M`10.5`], [11, M`11`]], gy: [[0, M`0`], [0.2, M`0.2`], [0.4, M`0.4`]], x: M`b`, y: A`الانحراف المعياريّ`, z: 36 });
  fn(F, sd, 9.4, 11.2, q('307', 'w13', 1.4), ONE); const k = pop('307', 'w13'); if (k > 0) { dot(F.X(10.8), F.Y(.24), 16 * Math.min(k, 1), RARE); wr(M`0.24`, F.X(10.8) + 28, F.Y(.24) + 34, 44, '307', 'w18', { al: 'l', c: RARE }); }
  diam(F.X(10.2), F.Y(0), 22, AN, pop('308', 'w19'));
  wr(A`{m|b=0}: نحتاج إلى {m|(4.08/0.16)^2\approx650} محاولة`, 1820, 320, 50, '307', 'w1', { c: WRONG }); wr(A`{m|b=\overline{r}=10.8}: محاولتان أو ثلاث`, 1820, 420, 52, '307', 'w13', { c: RARE });
  wr(M`b^*=\frac{\sum_y\pi_y\,s_y^2\,r_y}{\sum_y\pi_y\,s_y^2}=10.2`, 1820, 570, 60, '308', 'w8', { al: 'r', c: AN }); wr(A`{m|y}: الجواب، {m|s_y=\partial\ln\pi_y/\partial z}`, 1820, 700, 46, '308', 'w11', { c: K.s });
  wr(A`عنده يعطي الجوابان {m|0.16}: التباين صفر`, 1820, 780, 52, '309', 'w1', { c: AN }); wr(A`حالة خاصّة بجوابين اثنين`, 1820, 860, 48, '309', 'w12', { c: K.s });
  wr(A`مليون محاولة، ومئتا خطّ أساس:`, 1820, 960, 48, '310', 'w3', { c: K.s }); wr(M`b^*=10.2`, 1500, 1045, 54, '310', 'w12', { al: 'r' }); if (on('310', 'w15')) tick(1210, 1030, 60, q('310', 'w15', .5)); };
const sum3 = () => { page(P, null); zero(560, 1360, 520); arrow(1200, 520, 1200, 448, { c: ONE, w: 16, h: 30 }); arrow(760, 520, 760, 448, { c: SEC, w: 16, h: 30 }); put(M`b=b^*`, 960, 660, 64, { al: 'c', c: K.s });
  sumUp(A`خطّ الأساس لا يغيّر اتّجاه التعلّم، بل يزيل ضجيجه`, A`يتعلّم النموذج من زيادة المكافأة على المتوقّع`, '311', 'w3', 'w12'); };
export const s3 = [{ n: 'task3', from: '301', f: task }, { n: 'solve3', from: '304', f: solve }, { n: 'result3', from: '307', f: result }, { n: 'sum3', from: '311', f: sum3 }];
