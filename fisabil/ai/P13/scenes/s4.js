// s4.js: lines 401-407: an answer right with probability p = 0.7; the model states q and pays the surprise -ln q(y); S(q) = -p ln q - (1 - p) ln(1 - q): 0.69, 0.61, 0.76 at q = 0.5, 0.7, 0.9;
// S'(q) = -0.7/q + 0.3/(1 - q) = 0 at q = 0.7; the excess is KL(p || q): 0.08 (modesty), 0.15 (exaggeration); a million draws and 99 forecasts agree
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, plot, fn, pts, hline, key, tick, scale, AN, TRUE, BAD, LET, OLDC } from './kit.js';
const P = 3, S = x => -0.7 * Math.log(x) - 0.3 * Math.log(1 - x), SM = S(0.7);
const task = () => { page(P, null); head(4, A`قاعدة تقييم صادقة`, '401');
  const k = pop('401', 'w3'); if (k > 0) alpha(cl(k), () => { [[560, .7, TRUE, A`يصحّ`], [800, .3, OLDC, A`يخطئ`]].forEach(([x, p, c, m]) => { const h = 520 * p; rrect(x - 75, 820 - h, 150, h, 8, c); B.num(p.toFixed(1), x, 820 - h - 24, 56, { al: 'c', c }); put(m, x, 900, 56, { al: 'c', c: K.s }); }); });
  wr(A`الحقيقة: {m|p=0.7}`, 1820, 360, 60, '401', 'w3', { c: TRUE });
  wr(A`النموذج يقول {m|q}`, 1820, 460, 60, '401', 'w12', { c: LET });
  wr(A`المفاجأة: {m|-\ln q(y)}، و{m|y} ما وقع`, 1820, 560, 56, '401', 'w16');
  wr(A`متوسّط المفاجأة عند {m|q=0.5,\ 0.7,\ 0.9}؟`, 1820, 760, 60, '402', 'w1', { c: AN }); wr(A`وأيّ قول يعطي أقلّها؟`, 1820, 860, 60, '402', 'w15', { c: AN }); };
const solve = () => { page(P, null);
  const F = plot(200, 330, 690, 560, [0.3, 0.98, 0.55, 1.05], { gx: [[0.3, M`0.3`], [0.5, M`0.5`], [0.7, M`0.7`], [0.9, M`0.9`]], gy: [[0.6, M`0.6`], [0.8, M`0.8`], [1, M`1`]], x: M`q`, y: M`S(q)`, z: 36 });
  fn(F, S, 0.3, 0.98, q('403', 'w18', 1.2), LET); pts(F, [0.5, 0.7, 0.9].map(x => [x, S(x)]), q('404', 'w1', 1.6), AN, { full: true });
  const kh = pop('406', 'w1'); if (kh > 0) { hline(F, SM, TRUE, kh); [[0.5, LET, M`0.08`, 'w1', -96, 10], [0.9, BAD, M`0.15`, 'w8', -40, -56]].forEach(([x, c, m, w, dx, up]) => { const u = pop('406', w); if (u <= 0) return; alpha(cl(u), () => line([[F.X(x), F.Y(SM)], [F.X(x), F.Y(S(x))]], { c, w: 6 })); wr(m, F.X(x) + dx, F.Y(SM) - 12 - up, 38, '406', w, { c }); }); }
  key(A`نقص الثقة`, F.X(0.86), F.Y(1.0), LET, pop('406', 'w1'), 36); key(A`فرط الثقة`, F.X(0.86), F.Y(0.94), BAD, pop('406', 'w10'), 36);
  wr(M`S(q)=-p\ln q-(1-p)\ln(1-q)`, 1830, 330, 56, '403', 'w2', { al: 'r' });
  [[M`S(0.5)=\ln2=0.69`, 'w1'], [M`S(0.7)=0.61`, 'w9'], [M`S(0.9)=0.76`, 'w13']].forEach(([m, w], i) => wr(m, 1820, 440 + i * 75, 54, '404', w, { al: 'r', c: i === 1 ? TRUE : K.w }));
  wr(M`S'(q)=-\frac{0.7}{q}+\frac{0.3}{1-q}=0\ \Rightarrow\ q=0.7`, 1830, 720, 48, '405', 'w2', { al: 'r', c: AN });
  wr(A`الزيادة فوق الأقلّ: {m|\mathrm{KL}(p\,\|\,q)}`, 1820, 830, 52, '405', 'w24', { c: K.s });
  wr(A`مليون نتيجة و{m|99} قولًا: الأقلّ عند {m|q=0.70}`, 1820, 960, 48, '406', 'w19', { c: K.s }); if (on('406', 'w29')) tick(1095, 945, 64, q('406', 'w29', .5)); };
const sum4 = () => { page(P, null); scale(960, 520, .9, 0); sumUp(A`المفاجأة تعاقب فرط الثقة ونقصها: قاعدة تقييم صادقة`, A`من يُدرَّب عليها يقول ما يعرفه بالضبط`, '407', 'w3', 'w15'); };
export const s4 = [{ n: 'task4', from: '401', f: task }, { n: 'solve4', from: '403', f: solve }, { n: 'sum4', from: '407', f: sum4 }];
