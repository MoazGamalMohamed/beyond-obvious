// s1.js: lines 101-109: two pictures +1 and -1 with normal noise sigma; at x = 0.5 the best estimate tanh(x / sigma^2) = 0.76 (sigma^2 = 0.5) and 0.24 (sigma^2 = 2), the score (estimate - x) / sigma^2 = +0.52 and -0.13;
// the density has two hills below sigma^2 = 1 and one above; forty million samples counted near 0.5: 0.762, 0.246
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, plot, fn, key, tick, AN, RIGHT, WRONG, ONE, SEC, BIG, NOISE } from './kit.js';
const P = 0, G = (x, m, s2) => Math.exp(-((x - m) ** 2) / 2 / s2) / Math.sqrt(2 * Math.PI * s2), D = s2 => x => (G(x, 1, s2) + G(x, -1, s2)) / 2;
const axis = (y, k = 1) => { line([[180, y], [980, y]], { c: K.s, w: 5, p: k }); };
const X = x => 580 + x * 260;
const task = () => { page(P, null); head(1, A`دالّة الدرجة`, '101'); axis(620, q('101', 'w3', .6));
  [[1, 'w11', M`+1`], [-1, 'w13', M`-1`]].forEach(([v, w, m]) => { const k = pop('101', w); if (k > 0) { dot(X(v), 620, 30 * k, ONE); put(m, X(v), 720, 64, { al: 'c', c: ONE }); } });
  const u = q('101', 'w19', 1); if (u > 0) line([...Array(81)].map((_, i) => { const x = -1.6 + i * 3.2 / 80; return [X(x), 600 - 330 * u * D(.5)(x)]; }), { c: NOISE, w: 6 });
  const k = pop('102', 'w4'); if (k > 0) { dot(X(.5), 620, 22 * k, AN); put(M`x=0.5`, X(.5) + 20, 800, 54, { al: 'c', c: AN }); line([[X(.5), 648], [X(.5), 750]], { c: AN, w: 4 }); }
  wr(A`صورتان: {m|x_0=+1} و{m|x_0=-1}`, 1820, 350, 56, '101', 'w9', { c: ONE }); wr(A`ضجيج طبيعيّ انحرافه المعياريّ {m|\sigma}`, 1820, 450, 56, '101', 'w17', { c: NOISE });
  wr(A`أفضل تقدير {m|\hat{x}_0}؟`, 1820, 620, 58, '102', 'w6', { c: AN }); wr(A`وأين تشير دالّة الدرجة {m|g}؟`, 1820, 720, 58, '102', 'w11', { c: AN }); wr(A`مرّة عند {m|\sigma^2=0.5}، ومرّة عند {m|\sigma^2=2}`, 1820, 830, 54, '102', 'w19'); };
const solve = () => { page(P, null);
  wr(A`قاعدة بايز: {m|P(x_0\mid x)\propto e^{-(x-x_0)^2/2\sigma^2}}`, 960, 290, 72, '103', 'w2', { al: 'c' });
  wr(M`\hat{x}_0=\frac{e^{x/\sigma^2}-e^{-x/\sigma^2}}{e^{x/\sigma^2}+e^{-x/\sigma^2}}=\tanh\frac{x}{\sigma^2}`, 960, 510, 78, '104', 'w1', { al: 'c', c: AN });
  wr(M`\sigma^2=0.5:\ \ \hat{x}_0=\tanh1=0.76`, 1400, 720, 62, '105', 'w1', { al: 'c', c: ONE }); wr(M`\sigma^2=2:\ \ \hat{x}_0=\tanh0.25=0.24`, 520, 720, 62, '105', 'w11', { al: 'c', c: SEC });
  wr(M`g=\frac{\hat{x}_0-x}{\sigma^2}`, 960, 900, 80, '106', 'w1', { al: 'c' }); wr(M`g=+0.52`, 1400, 900, 66, '106', 'w13', { al: 'c', c: ONE }); wr(M`g=-0.13`, 520, 900, 66, '106', 'w21', { al: 'c', c: SEC }); };
const result = () => { page(P, null);
  const F = plot(230, 300, 820, 590, [-3, 3, 0, .32], { gx: [[-2, M`-2`], [-1, M`-1`], [0, M`0`], [1, M`1`], [2, M`2`]], gy: [], x: M`x`, y: A`كثافة الصور المشوّشة`, z: 36 });
  fn(F, D(.5), -3, 3, 1, ONE); fn(F, D(2), -3, 3, 1, SEC); fn(F, D(1), -3, 3, q('107', 'w13', 1.2), NOISE, { w: 5 });
  [[.5, ONE, 1], [2, SEC, -1]].forEach(([s2, c, d]) => { const y = F.Y(D(s2)(.5)); dot(F.X(.5), y, 15, c); const k = q('107', 'w3', .6); if (k > 0) arrow(F.X(.5) + d * 22, y - 40, F.X(.5) + d * (22 + 90 * k), y - 40, { c, w: 11, h: 30 }); });
  key(M`\sigma^2=0.5`, 460, 360, ONE, 1, 38); key(M`\sigma^2=2`, 460, 420, SEC, 1, 38); key(M`\sigma^2=1`, 460, 480, NOISE, pop('107', 'w13'), 38);
  wr(A`المكان نفسه، والاتّجاه معكوس`, 1820, 360, 58, '107', 'w1', { c: AN }); wr(A`الضجيج الشديد لا يميّز بين الصورتين`, 1820, 470, 52, '107', 'w6', { c: SEC }); wr(A`عند {m|\sigma^2=1} ينقسم الوادي`, 1820, 570, 52, '107', 'w13', { c: NOISE });
  wr(A`أربعون مليون نقطة، ومتوسّط أصول ما وقع عند {m|0.5}:`, 1820, 770, 46, '108', 'w3', { c: K.s }); wr(M`0.76,\ \ 0.25`, 1820, 870, 60, '108', 'w15', { al: 'r' }); if (on('108', 'w19')) tick(1400, 850, 70, q('108', 'w19', .5)); };
const sum1 = () => { page(P, null); const Y = 560; line([[420, Y], [1500, Y]], { c: K.s, w: 5 }); [[1400, M`+1`], [520, M`-1`]].forEach(([x, m]) => { dot(x, Y, 30, ONE); put(m, x, Y + 100, 60, { al: 'c', c: ONE }); }); arrow(1500, Y - 200, 990, Y - 200, { c: SEC, w: 12, h: 34 }); arrow(960, Y - 90, 1370, Y - 90, { c: ONE, w: 12, h: 34 });
  sumUp(A`من يعرف أفضل تقدير للأصل يعرف دالّة الدرجة`, A`يتّجه النموذج أوّلًا إلى الوسط، ثمّ يختار`, '109', 'w3', 'w11'); };
export const s1 = [{ n: 'task1', from: '101', f: task }, { n: 'solve1', from: '103', f: solve }, { n: 'result1', from: '107', f: result }, { n: 'sum1', from: '109', f: sum1 }];
