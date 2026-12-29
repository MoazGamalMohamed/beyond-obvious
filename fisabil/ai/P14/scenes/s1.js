// s1.js: lines 101-110: the game of cups, step error eps = 0.02, k = 30 steps: all steps right (1 - eps)^k = 0.545; a step keeps the place with lambda = 1 - 5 eps / 4 = 0.975, else a uniform pick:
// last answer right 1/5 + 4/5 lambda^k = 0.574; for 0.9: lambda^30 = 7/8, eps = 3.5e-3; a million games played swap by swap agree
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, plot, fn, pts, key, tick, cup, chain, SIM, AN, RIGHT, WRONG, ONE, RARE } from './kit.js';
const P = 0, C = SIM.chain_by_k, KS = [1, 5, 10, 20, 40, 60, 100, 150], all = k => .98 ** k, last = k => .2 + .8 * .975 ** k;
const task = () => { page(P, null); head(1, A`الأخطاء في سلسلة الخطوات`, '101');
  for (let i = 0; i < 5; i++) { const k = pop('101', 'w11', .5 + i * .08); if (k > 0) cup(900 - i * 175, 560, .85 * k, { ball: i === 2, lift: i === 2 ? q('101', 'w13', .5) * (1 - q('101', 'w16', .5)) : 0 }); }
  wr(A`خمسة أكواب، والنموذج يكتب مكان الكرة بعد كلّ تبديل`, 1820, 330, 52, '101', 'w11'); chain(900, 720, 7, 120, [4], q('102', 'w1', 1));
  wr(A`احتمال الخطأ في الخطوة: {m|\varepsilon=0.02}`, 1820, 480, 56, '102', 'w1', { c: WRONG }); wr(A`عدد الخطوات: {m|k=30}`, 1820, 580, 56, '102', 'w18', { c: ONE });
  wr(A`كم احتمال أن تصحّ الخطوات كلّها؟`, 1820, 760, 58, '103', 'w1', { c: AN }); wr(A`وأن يصحّ الجواب الأخير؟`, 1820, 860, 58, '103', 'w7', { c: AN }); wr(A`وكم يجب أن تكون {m|\varepsilon} ليصحّ الأخير {m|90} مرّة من {m|100}؟`, 1820, 960, 58, '103', 'w13', { c: AN }); };
const solve = () => { page(P, null);
  wr(A`الخطوات كلّها صحيحة:`, 1820, 290, 60, '104', 'w8', { c: RIGHT }); wr(M`(1-\varepsilon)^k=0.98^{30}=0.55`, 700, 290, 76, '104', 'w11', { al: 'c', c: RIGHT });
  wr(A`وقد يصحّ الأخير بالمصادفة. نصف الخطوة هكذا:`, 1820, 430, 58, '105', 'w1', { c: K.s });
  const k = pop('105', 'w10'), k2 = pop('105', 'w14'); if (k > 0) alpha(cl(k), () => { rrect(560, 520, 1100, 110, 14, '#1d4a3a', { s: RIGHT, w: 6 }); put(A`تحفظ المكان: {m|\lambda}`, 1110, 595, 60, { al: 'c' }); }); if (k2 > 0) alpha(cl(k2), () => { rrect(180, 520, 370, 110, 14, '#4a3a1d', { s: RARE, w: 6 }); put(A`كوب عشوائيّ: {m|1-\lambda}`, 365, 590, 40, { al: 'c' }); });
  wr(A`والعشوائيّ يخطئ أربع مرّات من خمس:`, 1820, 770, 56, '106', 'w1', { c: RARE }); wr(M`\varepsilon=\tfrac45\,(1-\lambda)`, 560, 770, 72, '106', 'w3', { al: 'c' });
  wr(M`\lambda=1-\tfrac54\,\varepsilon=0.975`, 960, 940, 92, '106', 'w7', { al: 'c', c: AN }); };
const result = () => { page(P, null);
  const F = plot(230, 300, 800, 600, [0, 150, 0, 1], { gx: [[0, M`0`], [50, M`50`], [100, M`100`], [150, M`150`]], gy: [[0, M`0`], [0.2, M`0.2`], [0.5, M`0.5`], [1, M`1`]], x: M`k`, y: A`الاحتمال`, z: 36 });
  const u = q('107', 'w1', 1.6); fn(F, all, 0, 150, u, RIGHT); fn(F, last, 0, 150, u, AN); const v = q('109', 'w3', 2); pts(F, KS.map(k => [k, C[k].all_right]), v, RIGHT, { full: true, r: 11 }); pts(F, KS.map(k => [k, C[k].last_right]), v, AN, { full: true, r: 11 });
  key(A`الجواب الأخير صحيح`, 1010, 366, AN, pop('107', 'w3'), 40); key(A`الخطوات كلّها صحيحة`, 1010, 428, RIGHT, pop('107', 'w3'), 40);
  wr(M`P=\tfrac15+\tfrac45\,\lambda^{k}=0.57`, 1820, 330, 70, '107', 'w5', { al: 'r', c: AN }); wr(A`{m|\frac15}: التخمين`, 1820, 440, 48, '107', 'w6', { c: K.s }); wr(A`{m|3} من {m|100}: أنقذتها المصادفة`, 1820, 530, 52, '107', 'w19', { c: RARE });
  wr(A`لتسعين من مئة: {m|\lambda^{30}=\tfrac78}`, 1820, 660, 54, '108', 'w1', { c: ONE }); wr(M`\varepsilon=3.5\times10^{-3}`, 1820, 750, 62, '108', 'w10', { al: 'r', c: ONE });
  wr(A`مليون لعبة، تبديلًا تبديلًا:`, 1820, 890, 48, '109', 'w3', { c: K.s }); wr(M`0.545,\ \ 0.574`, 1820, 980, 58, '109', 'w10', { al: 'r' }); if (on('109', 'w18')) tick(1360, 960, 70, q('109', 'w18', .5)); };
const sum1 = () => { page(P, null); chain(1780, 480, 15, 118, [6, 11], 1); sumUp(A`الأخطاء الصغيرة تتراكم مع طول السلسلة`, A`كلّما طالت السلسلة، احتاجت كلّ خطوة إلى دقّة أعلى`, '110', 'w3', 'w9'); };
export const s1 = [{ n: 'task1', from: '101', f: task }, { n: 'solve1', from: '104', f: solve }, { n: 'result1', from: '107', f: result }, { n: 'sum1', from: '110', f: sum1 }];
