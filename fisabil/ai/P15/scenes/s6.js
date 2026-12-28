// s6.js: lines 601-609: p = (0.5, 0.3, 0.2), q = (0.7, 0.2, 0.1): alpha = 0.5 + 0.2 + 0.1 = 0.8; letters from one reading 1 + alpha + ... + alpha^gamma = 3.36 at gamma = 4; time 1 + 0.1 gamma; speed 2.4, largest 2.47 at gamma = 6;
// the rule played letter by letter agrees, and the first letter keeps the distribution p
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, head, sumUp, plot, pts, diam, tick, bars, SIM, AN, ONE, SEC, SOFT, NOISE, RIGHT, BIG, SMALL } from './kit.js';
const P = 5, PB = [.5, .3, .2], QS = [.7, .2, .1], S = SIM.draft.speed, Sp = g => (1 - .8 ** (g + 1)) / .2 / (1 + .1 * g);
// the two distributions side by side; ks = the shared part lit
const pair = (x0, y0, kp, kq, ks = 0) => [0, 1, 2].forEach(i => { const x = x0 - i * 260, a = 560 * PB[i] * cl(kp * 3 - i), b = 560 * QS[i] * cl(kq * 3 - i); rrect(x + 4, y0 - a, 84, a, 6, BIG); rrect(x - 88, y0 - b, 84, b, 6, SMALL); if (kp * 3 > i + .9) num(PB[i].toFixed(1), x + 46, y0 - a - 16, 42, { al: 'c', c: BIG }); if (kq * 3 > i + .9) num(QS[i].toFixed(1), x - 46, y0 - b - 16, 42, { al: 'c', c: SMALL });
  if (ks > 0) { const m = 560 * Math.min(PB[i], QS[i]); alpha(cl(ks * 3 - i), () => rrect(x - 96, y0 - m, 192, m, 6, '#00000000', { s: AN, w: 7 })); } });
const task = () => { page(P, null); head(6, A`طول المسوّدة`, '601'); pair(860, 800, q('601', 'w12', 2.4), q('601', 'w20', 2.4)); wr(A`ثلاثة حروف`, 600, 890, 50, '601', 'w9', { al: 'c', c: K.s });
  wr(A`الكبير {m|p}`, 1820, 340, 56, '601', 'w13', { c: BIG }); wr(A`والصغير {m|q}`, 1500, 340, 56, '601', 'w20', { c: SMALL }); wr(A`زمن الحرف عند الصغير: {m|0.1} من قراءة الكبير`, 1820, 450, 50, '602', 'w1', { c: NOISE });
  wr(A`احتمال القبول {m|\alpha}؟`, 1820, 620, 58, '602', 'w11', { c: AN }); wr(A`كم حرفًا من قراءة واحدة عند {m|\gamma=4}؟`, 1820, 720, 54, '602', 'w15', { c: AN }); wr(A`وما أفضل {m|\gamma}؟`, 1820, 820, 58, '602', 'w27', { c: AN }); wr(A`{m|\gamma}: طول المسوّدة`, 1820, 920, 48, '602', 'w23', { c: K.s }); };
const solve = () => { page(P, null); pair(860, 740, 1, 1, q('603', 'w7', 2)); wr(A`المشترك بين التوزيعين`, 600, 850, 50, '603', 'w3', { al: 'c', c: AN });
  wr(M`\alpha=0.5+0.2+0.1=0.8`, 1820, 340, 64, '603', 'w7', { al: 'r', c: AN }); wr(M`L=1+\alpha+\alpha^2+\alpha^3+\alpha^4=3.4`, 1820, 500, 56, '604', 'w4', { al: 'r' }); wr(A`{m|L}: متوسّط الحروف من قراءة واحدة`, 1820, 590, 48, '604', 'w1', { c: K.s });
  wr(A`الزمن: {m|1+4\times0.1=1.4}`, 1820, 730, 58, '605', 'w1', { c: NOISE }); wr(A`السرعة: {m|\frac{3.4}{1.4}=2.4}`, 1820, 890, 66, '605', 'w8', { c: RIGHT }); };
const best = () => { page(P, null);
  const F = plot(230, 300, 820, 590, [0, 13, 1, 2.7], { gx: [[2, M`2`], [4, M`4`], [6, M`6`], [8, M`8`], [10, M`10`], [12, M`12`]], gy: [[1, M`1`], [1.5, M`1.5`], [2, M`2`], [2.5, M`2.5`]], x: M`\gamma`, y: A`السرعة بالقياس إلى الكبير وحده`, z: 36 }); const G = [...Array(12)].map((_, i) => i + 1);
  line(G.map(g => [F.X(g), F.Y(Sp(g))]), { c: ONE, w: 6, p: q('606', 'w1', 2) }); pts(F, G.map(g => [g, S[g]]), q('608', 'w3', 1.6), ONE, { full: true, r: 12 }); diam(F.X(6), F.Y(Sp(6)), 24, AN, pop('607', 'w15'));
  wr(A`كلّ حرف جديد يضيف:`, 1820, 340, 54, '606', 'w4', { c: K.s }); wr(A`{m|0.1} إلى الزمن`, 1820, 430, 54, '606', 'w7', { c: NOISE }); wr(A`و{m|\alpha^{\gamma}} إلى الحروف`, 1820, 520, 54, '606', 'w11', { c: ONE });
  wr(A`ينفع ما دام {m|\alpha^{\gamma}>0.1\times} السرعة الحاليّة`, 1820, 650, 50, '607', 'w1'); wr(A`الأفضل {m|\gamma=6}: السرعة {m|2.5}`, 1820, 750, 58, '607', 'w13', { c: AN });
  wr(A`الحرف الأوّل، من مليون مسوّدة:`, 1820, 890, 48, '608', 'w12', { c: K.s }); wr(M`0.50,\ \ 0.30,\ \ 0.20`, 1820, 985, 56, '608', 'w18', { al: 'r' }); if (on('608', 'w18')) tick(1260, 965, 66, q('608', 'w18', .5)); };
const sum6 = () => { page(P, null); pair(1180, 700, 1, 1, 1); sumUp(A`المسوّدة تغيّر السرعة وحدها، لا ما يكتبه الكبير`, A`وطولها الأفضل يزيد كلّما تشابه النموذجان`, '609', 'w3', 'w12'); };
export const s6 = [{ n: 'task6', from: '601', f: task }, { n: 'solve6', from: '603', f: solve }, { n: 'best6', from: '606', f: best }, { n: 'sum6', from: '609', f: sum6 }];
