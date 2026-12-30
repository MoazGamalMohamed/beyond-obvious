// s2.js: lines 201-210: n attempts, the right answer with p = 0.4, one wrong answer with s; the difference of the votes: mean n (p - s), variance n (p + s - (p - s)^2); 99 % needs 2.33 deviations:
// n = 5.4 (p + s - (p - s)^2) / (p - s)^2 = 373 for s = 0.3, 76 for s = 0.2; p = 0.3 against s = 0.4 gives 1 %; 200 000 votes drawn agree (376, 78)
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, plot, fn, pts, hline, key, tick, SIM, AN, RIGHT, WRONG, ONE, RARE, SEC, SOFT } from './kit.js';
const P = 1, V = SIM.vote_curve, NS = [11, 31, 76, 151, 251, 373];
const Phi = z => { const t = 1 / (1 + .2316419 * Math.abs(z)), d = .3989423 * Math.exp(-z * z / 2), p = d * t * (.3193815 + t * (-.3565638 + t * (1.781478 + t * (-1.821256 + t * 1.330274)))); return z > 0 ? 1 - p : p; };
const win = (p, s) => n => Phi(Math.sqrt(n) * (p - s) / Math.sqrt(p + s - (p - s) ** 2));
const bars = (x0, y0, L, k) => L.forEach(([v, c, m], i) => { const u = cl(k * L.length - i); if (u <= 0) return; const x = x0 - i * 230, h = 900 * v * u; rrect(x - 70, y0 - h, 140, h, 8, c); num(v.toFixed(1), x, y0 - h - 22, 54, { al: 'c', c }); put(m, x, y0 + 70, 48, { al: 'c', c: K.s }); });
const task = () => { page(P, null); head(2, A`كم محاولة للتصويت؟`, '201'); bars(850, 800, [[.4, RIGHT, A`الصحيح {m|p}`], [.3, WRONG, A`خاطئ {m|s}`]], q('201', 'w13', 2.4));
  const k = pop('201', 'w25'); if (k > 0) alpha(cl(k), () => { for (let i = 0; i < 9; i++) rrect(480 - i * 40, 770, 26, 30, 4, SOFT); put(A`متفرّقة`, 330, 870, 48, { al: 'c', c: K.s }); });
  wr(A`نسأل {m|n} مرّة، ونأخذ الأكثر تكرارًا`, 1820, 380, 58, '201', 'w3'); wr(M`p=0.4`, 1820, 490, 60, '201', 'w15', { al: 'r', c: RIGHT }); wr(A`كم {m|n} ليغلب الصحيح {m|99} مرّة من {m|100}؟`, 1820, 680, 58, '202', 'w1', { c: AN }); wr(A`إذا كانت {m|s=0.3}`, 1820, 790, 58, '202', 'w11', { c: WRONG }); wr(A`وإذا كانت {m|s=0.2}`, 1820, 890, 58, '202', 'w17', { c: SEC }); };
const solve = () => { page(P, null); wr(A`الفرق {m|D}: أصوات الصحيح ناقص أصوات الخاطئ`, 960, 280, 64, '203', 'w2', { al: 'c' });
  [[1460, M`+1`, M`p`, RIGHT, 'w12'], [960, M`-1`, M`s`, WRONG, 'w17'], [460, M`0`, A`الباقي`, SOFT, 'w17']].forEach(([x, a, b, c, w]) => { const k = pop('203', w); if (k > 0) group(x, 430, k, () => { rrect(-200, -75, 400, 150, 20, '#122730', { s: c, w: 6 }); put(a, 110, 24, 70, { al: 'c', c }); put(b, -90, 24, 60, { al: 'c' }); }); });
  wr(A`المتوسّط: {m|n\,(p-s)}`, 1820, 640, 66, '204', 'w1', { c: ONE }); wr(A`التباين: {m|n\left[\,p+s-(p-s)^2\,\right]}`, 960, 640, 66, '204', 'w11', { c: RARE });
  wr(A`ليكون {m|D>0} في {m|99} من {m|100}: المتوسّط {m|2.33} انحراف معياريّ أو أكثر`, 960, 780, 58, '205', 'w7', { al: 'c' });
  wr(M`n=5.4\,\frac{p+s-(p-s)^2}{(p-s)^2}`, 960, 950, 84, '206', 'w1', { al: 'c', c: AN }); };
const result = () => { page(P, null);
  const F = plot(230, 300, 820, 590, [0, 400, 0, 1], { gx: [[0, M`0`], [100, M`100`], [200, M`200`], [300, M`300`], [400, M`400`]], gy: [[0, M`0`], [0.5, M`0.5`], [1, M`1`]], x: M`n`, y: A`نسبة فوز الصحيح`, z: 36 }); hline(F, .99, K.s, 1, 3);
  fn(F, win(.4, .3), 1, 400, 1, RIGHT); fn(F, win(.4, .2), 1, 400, 1, SEC); fn(F, win(.3, .4), 1, 400, q('208', 'w5', 1.4), WRONG);
  const v = q('209', 'w3', 2); pts(F, NS.map(n => [n, V['0.3'][n]]), v, RIGHT, { full: true, r: 11 }); pts(F, NS.map(n => [n, V['0.2'][n]]), v, SEC, { full: true, r: 11 }); pts(F, NS.map(n => [n, V.bad[n]]), v, WRONG, { full: true, r: 11 });
  key(M`p=0.4,\ s=0.2`, 1010, 540, SEC, 1, 40); key(M`p=0.4,\ s=0.3`, 1010, 605, RIGHT, 1, 40); key(M`p=0.3,\ s=0.4`, 1010, 670, WRONG, pop('208', 'w5'), 40);
  wr(M`s=0.3:\ \ n\approx370`, 1820, 320, 58, '207', -.6, { al: 'r', c: RIGHT }); wr(M`s=0.2:\ \ n\approx76`, 1820, 405, 58, '207', -.4, { al: 'r', c: SEC });
  wr(A`مشي عشوائيّ فيه انجراف`, 1820, 520, 56, '207', 'w4', { c: ONE }); wr(A`الانجراف {m|\propto} {m|n}، والانتشار {m|\propto} {m|\sqrt{n}}`, 1820, 610, 52, '207', 'w8');
  wr(A`إذا كان الخاطئ أرجح:`, 1820, 730, 54, '208', 'w5', { c: WRONG }); wr(A`محاولة: {m|30} من {m|100}، وتصويت {m|370}: {m|1} من {m|100}`, 1820, 815, 48, '208', 'w11', { c: WRONG });
  wr(A`مئتا ألف تصويت:`, 1820, 930, 48, '209', 'w3', { c: K.s }); wr(M`376,\ \ 78`, 1450, 1015, 58, '209', 'w13', { al: 'r' }); if (on('209', 'w16')) tick(1170, 1000, 60, q('209', 'w16', .5)); };
const sum2 = () => { page(P, null); bars(1080, 690, [[.4, RIGHT, A`الصحيح`], [.3, WRONG, A`أقوى خطأ`]], 1); sumUp(A`المهمّ: كم يزيد الصحيح على أقوى خطأ`, A`التصويت يقوّي الجواب الأرجح، صحيحًا كان أو خاطئًا`, '210', 'w9', 'w16'); };
export const s2 = [{ n: 'task2', from: '201', f: task }, { n: 'solve2', from: '203', f: solve }, { n: 'result2', from: '207', f: result }, { n: 'sum2', from: '210', f: sum2 }];
