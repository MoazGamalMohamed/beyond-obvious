// s5.js: lines 501-509: one vector of d = 1024 dimensions for a page of m facts among N = 1e6 pages: signal 1/sqrt(m), noise sqrt(2 ln N / d), so m < d / (2 ln N) = 37; N = 1e12 halves it to 18; a book of 1500 facts needs 41 vectors;
// a million random vectors searched: found first in 1.00, 0.65, 0.09 of the questions at m = 10, 37, 75
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, plot, fn, pts, key, tick, pg, SIM, AN, RIGHT, WRONG, ONE, RARE, SEC, SOFT } from './kit.js';
const P = 4, FD = SIM.vector['1000000'].found, MS = [10, 20, 30, 37, 45, 55, 75, 110], G = MS.map(m => [m, FD[m]]);
const task = () => { page(P, null); head(5, A`كم حقيقة في متّجه؟`, '501');
  pg(820, 560, 300, 400, pop('501', 'w7'), { n: 9, c: ONE }); const k = q('501', 'w9', .7); if (k > 0) arrow(610, 720, 610 - 330 * k, 720 - 330 * k, { c: RARE, w: 14, h: 40 }); wr(A`متّجه واحد، طوله {m|1}`, 470, 850, 48, '501', 'w16', { al: 'c', c: RARE }); wr(A`{m|m} حقيقة`, 820, 850, 48, '501', 'w18', { al: 'c', c: ONE });
  wr(A`عدد الصفحات: {m|N=10^{6}}`, 1820, 360, 58, '501', 'w3'); wr(A`عدد الأبعاد: {m|d=1024}`, 1820, 460, 58, '501', 'w11', { c: RARE });
  wr(A`كم حقيقة يحمل المتّجه؟`, 1820, 640, 58, '502', 'w1', { c: AN }); wr(A`وإذا كانت {m|N=10^{12}}؟`, 1820, 740, 58, '502', 'w12', { c: AN }); wr(A`كتاب فيه {m|1500} حقيقة: كم متّجهًا؟`, 1820, 840, 58, '502', 'w20', { c: AN }); };
const solve = () => { page(P, null);
  wr(A`الإشارة: {m|\frac{1}{\sqrt{m}}}`, 1820, 320, 72, '503', 'w2', { c: ONE }); wr(A`الضجيج: {m|\sqrt{\frac{2\ln N}{d}}}`, 860, 320, 72, '503', 'w12', { c: WRONG });
  wr(M`\frac{1}{\sqrt{m}}>\sqrt{\frac{2\ln N}{d}}`, 1400, 520, 72, '504', 'w1', { al: 'c' }); const k = q('504', 'w8', .5); if (k > 0) arrow(1040, 505, 900, 505, { c: K.s, w: 9, h: 28, p: k }); wr(M`m<\frac{d}{2\ln N}`, 640, 520, 80, '504', 'w10', { al: 'c', c: AN });
  wr(M`\ln10^{6}=13.8:\ \ \ m<\frac{1024}{2\times13.8}=37`, 960, 720, 70, '504', 'w18', { al: 'c', c: AN });
  wr(A`{m|N=10^{12}}: يتضاعف {m|\ln N}، فيبقى {m|18}`, 1820, 870, 56, '505', 'w1', { c: SEC }); wr(A`الكتاب: {m|\frac{1500}{37}\approx41} متّجهًا`, 1820, 990, 56, '506', 'w1', { c: RARE }); };
const result = () => { page(P, null);
  const F = plot(230, 300, 820, 590, [0, 115, 0, 1], { gx: [[0, M`0`], [25, M`25`], [50, M`50`], [75, M`75`], [100, M`100`]], gy: [[0, M`0`], [0.5, M`0.5`], [1, M`1`]], x: M`m`, y: A`نسبة أن نجد الصفحة أولى`, z: 36 });
  line([[F.X(37), F.Y(0)], [F.X(37), F.Y(1)]], { c: AN, w: 5, dash: [16, 12] }); put(M`\frac{d}{2\ln N}`, F.X(37) + 18, F.Y(.86), 44, { al: 'l', c: AN });
  const k = q('507', 'w3', 2.2); if (k > 0) line(G.map(([a, b]) => [F.X(a), F.Y(b)]), { c: ONE, w: 5, p: k, a: .6 }); pts(F, G, k, ONE, { full: true, r: 13 });
  wr(A`مليون متّجه عشوائيّ، نبحث فيها عن صفحتنا`, 1820, 330, 50, '507', 'w3', { c: K.s }); wr(M`m=10:\ \ 1.00`, 1820, 450, 60, '507', 'w11', { al: 'r' }); wr(M`m=37:\ \ 0.65`, 1820, 540, 60, '507', 'w15', { al: 'r', c: AN }); wr(M`m=75:\ \ 0.09`, 1820, 630, 60, '507', 'w20', { al: 'r' });
  wr(A`الحدّ ليس جدارًا:`, 1820, 780, 56, '508', 'w1', { c: AN }); wr(A`ينزل الاحتمال بالتدريج`, 1820, 860, 56, '508', 'w5'); wr(A`لنجدها دائمًا تقريبًا: نصف هذا العدد أو أقلّ`, 1820, 970, 50, '508', 'w9', { c: RIGHT }); };
const sum5 = () => { page(P, null); for (let i = 0; i < 5; i++) { const x = 1500 - i * 270; pg(x, 420, 150, 190, 1, { s: 5 + i, c: ONE }); arrow(x - 45, 690, x + 45 - i * 14, 570, { c: RARE, w: 10, h: 28 }); }
  sumUp(A`سعة المتّجه تزيد مع أبعاده، وتنقص ببطء مع حجم المكتبة`, A`ولهذا نقطّع النصوص الطويلة`, '509', 'w3', 'w14'); };
export const s5 = [{ n: 'task5', from: '501', f: task }, { n: 'solve5', from: '503', f: solve }, { n: 'result5', from: '507', f: result }, { n: 'sum5', from: '509', f: sum5 }];
