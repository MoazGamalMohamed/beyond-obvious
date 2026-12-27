// s2.js: lines 201-212: greedy decoding; it repeats 0.88 of its 12-letter strings (real text 0.054); why: copying feeds itself (Lecture 24); the coin q = 0.6, N = 100:
// the most likely sequence against the typical ones; surprise N H against all heads; the law of large numbers and the typical set; our model: real text 1.93 bits per letter, greedy 0.55
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, bubble, strip, plot, hline, coin, under, SIM, QU, REAL, GRE, GREY, PAPER, INK } from './kit.js';
const P = 1;
const W = SIM.ways, R = SIM.real, C = SIM.coin;
// two horizontal bars, right to left: label m, value v of top
const hb = (m, v, top, y, c, k, s) => { if (k <= 0) return; alpha(cl(k * 2), () => put(m, 1820, y + 18, 54, { c: K.w })); const w = 900 * v / top * cl(k); rrect(1400 - w, y - 36, w, 72, 8, c); if (k >= 1) B.num(s ?? v.toFixed(2), 1380 - w, y + 18, 54, { al: 'r', c }); };
const greedy = () => { page(P, null); wr(A`لماذا لا يكفي الأرجح؟`, 960, 200, 80, '201', 'w4', { al: 'c', c: QU });
  wr(A`في كلّ خطوة نأخذ أعلى احتمال`, 1820, 330, 60, '202', 'w1'); wr(M`x_t=\arg\max_i\,p_i`, 760, 330, 80, '202', 'w5', { al: 'c', c: K.c });
  term(A`الاختيار الجشع`, M`\text{greedy decoding}`, 1820, 460, 76, '202', 'w7', { id2: '9202', f2: .02 });
  wr(A`{m|200} بداية من نصّ لم يره، {m|300} حرف لكلّ بداية`, 1820, 600, 54, '203', 'w1', { c: K.s });
  wr(A`نصيب القطع ذات {m|12} حرفًا التي كتبها قبلها:`, 1820, 700, 56, '203', 'w13');
  hb(A`الاختيار الجشع`, W['tau 0'].repeat, 1, 820, GRE, pop('203', 'w13', .8)); hb(A`النصّ الحقيقيّ`, R.repeat, 1, 940, REAL, pop('203', 'w26', .8)); };
// copying feeds itself: a loop of three cards
const loop = () => { page(P, null); wr(A`المحاضرة {m|24}: النموذج يتعلّم النسخ`, 1820, 210, 62, '204', 'w2', { c: K.s });
  wr(A`ما كُتب مرّة، صار أرجح أن يُكتب ثانية`, 1820, 320, 62, '204', 'w10');
  const X = 960, Y = 660, Rr = 230, k1 = pop('205', 'w1'), k2 = pop('205', 'w5'), k3 = pop('205', 'w8');
  card(A`تكرّرت كلمة`, X, Y - Rr, 58, k1, { c: GRE }); card(A`صار تكرارها أرجح`, X + Rr * 1.5, Y + Rr * .6, 58, k2, { c: GRE }); card(A`فكتبها الجشع ثانية`, X - Rr * 1.5, Y + Rr * .6, 58, k3, { c: GRE });
  if (k2 > 0) arrow(X + 230, Y - Rr + 20, X + Rr * 1.3, Y + Rr * .6 - 70, { c: K.s, w: 7, h: 26, p: cl(k2) });
  if (k3 > 0) { arrow(X + Rr * 1.5 - 300, Y + Rr * .6, X - Rr * 1.5 + 300, Y + Rr * .6, { c: K.s, w: 7, h: 26, p: cl(k3) }); arrow(X - Rr * 1.3, Y + Rr * .6 - 70, X - 230, Y - Rr + 20, { c: K.s, w: 7, h: 26, p: cl(q('205', 'w8', .8)) }); }
  wr(A`دائرة تغذّي نفسها، ولا يخرج منها من لا يخاطر`, 960, 1030, 58, '205', 'w8', { al: 'c', c: QU }); };
const coinP = () => { page(P, null); wr(A`سبب أعمق: عملة`, 1820, 200, 70, '206', 'w1', { c: QU });
  wr(A`احتمال الصورة {m|q=0.6}، نرميها {m|N=100} مرّة`, 1820, 320, 58, '206', 'w4'); wr(A`ما أرجح سلسلة؟`, 1820, 420, 60, '206', 'w15', { c: QU });
  for (let i = 0; i < 12; i++) { const k = pop('207', 'w1', .3 + i * .05); if (k > 0) group(1700 - i * 120, 560, Math.min(k, 1), () => coin(0, 0, 48, true)); } wr(A`صورة في المرّات كلّها!`, 1820, 680, 58, '207', 'w1', { c: K.y });
  wr(M`q^{100}=6.5\times10^{-23}`, 600, 680, 66, '207', 'w5', { al: 'c', c: K.y });
  wr(A`وأيّ سلسلة بعينها فيها {m|60} صورة:`, 1820, 820, 56, '207', 'w10'); wr(M`q^{60}(1-q)^{40}=5.9\times10^{-30}`, 600, 820, 60, '207', 'w11', { al: 'c', c: K.c });
  wr(A`أقلّ بـ{m|\left(\tfrac{q}{1-q}\right)^{40}=1.1\times10^{7}} مرّة`, 1820, 960, 58, '207', 'w15', { c: GRE }); };
// P(K): the number wins
const count = () => { page(P, null); wr(A`لكن كم سلسلة فيها {m|60} صورة؟`, 1820, 200, 62, '208', 'w1'); wr(M`\binom{100}{60}=1.4\times10^{28}`, 520, 200, 66, '208', 'w7', { al: 'c', c: K.c });
  const F = plot(300, 330, 1300, 460, [30, 100, 0, .09], { gx: [[40, M`40`], [55, M`55`], [60, M`60`], [65, M`65`], [80, M`80`], [100, M`100`]], gy: [[0, M`0`], [.04, M`0.04`], [.08, M`0.08`]], x: A`عدد الصور {m|K}`, y: M`P(K)`, p: pop('208', 'w13') });
  const k = q('208', 'w13', 1.5), D = C.dist; if (k > 0) { const kb = fade('208', 'w15'); if (kb > 0) alpha(kb * .35, () => rrect(F.X(54.5), F.y, F.X(65.5) - F.X(54.5), F.H, 0, K.c));
    for (let K0 = 30; K0 <= 100; K0++) { if ((K0 - 30) / 70 > k) break; const h = F.Y(0) - F.Y(D[K0]); if (h > 1) rrect(F.X(K0) - 7, F.Y(D[K0]), 14, h, 2, K0 >= 55 && K0 <= 65 && kb > 0 ? K.c : '#6f8a96'); } }
  wr(A`ثلاثة أرباع الرميات: بين {m|55} و{m|65} صورة`, 1820, 990, 50, '208', 'w15', { c: K.c }); wr(M`0.74`, 1080, 380, 56, '208', 'w15', { al: 'c', c: K.bg });
  const ka = pop('208', 'w25'); if (ka > 0) { arrow(F.X(97), F.Y(.055), F.X(99.7), F.Y(.002), { c: K.y, w: 6, h: 22, p: cl(ka) }); put(M`P(K=100)=6.5\times10^{-23}`, F.X(99.5), F.Y(.064), 48, { al: 'r', c: K.y, a: cl(ka) }); }
  wr(A`الصور كلّها: لن تروها في حياتكم`, 780, 990, 46, '208', 'w25', { c: K.y }); };
const surprise = () => { page(P, null); wr(A`فالأرجح ليس المعتاد`, 960, 200, 84, '209', 'w1', { al: 'c', c: QU });
  wr(A`مفاجأة السلسلة: مجموع مفاجآت رمياتها`, 1820, 320, 58, '209', 'w4'); wr(M`-\log_2 P(x_1\dots x_N)=\sum_{n=1}^{N}-\log_2 P(x_n)`, 960, 480, 62, '209', 'w4', { al: 'c', c: K.c });
  hb(A`{m|60} صورة`, 97.1, 110, 640, K.c, pop('209', 'w5'), '97.1'); wr(M`=N\,H=100\times0.971`, 420, 740, 54, '209', 'w10', { al: 'c', c: K.c });
  hb(A`الصور كلّها`, 73.7, 110, 860, K.y, pop('209', 'w16'), '73.7'); wr(A`بالبتّ`, 300, 660, 48, '209', 'w5', { al: 'c', c: K.s });
  wr(A`{m|H}: الإنتروبيا لكلّ رمية`, 1820, 1010, 48, '209', 'w10', { c: K.s }); };
const aep = () => { page(P, null); wr(A`القانون العامّ: الرميات مستقلّة`, 1820, 200, 62, '210', 'w1');
  wr(M`-\tfrac{1}{N}\log_2 P(x_1\dots x_N)\ \longrightarrow\ H`, 960, 340, 76, '210', 'w9', { al: 'c', c: K.c }); wr(A`كلّما كثرت الرميات`, 960, 450, 52, '210', 'w15', { al: 'c', c: K.s });
  term(A`قانون الأعداد الكبيرة`, M`\text{the law of large numbers}`, 1820, 580, 70, '210', 'w18', { id2: '9210', f2: .02 });
  wr(A`السلاسل المعتادة، احتمال كلّ منها:`, 1820, 720, 58, '211', 'w1'); wr(M`P(x)\approx 2^{-NH}`, 700, 720, 76, '211', 'w6', { al: 'c', c: K.c });
  term(A`المجموعة النمطيّة`, M`\text{the typical set}`, 1820, 870, 76, '211', 'w14', { id2: '9211', f2: .02 });
  wr(A`عددها نحو {m|2^{NH}}، وفيها الاحتمال كلّه تقريبًا`, 1820, 1000, 52, '211', 'w14', { c: K.s }); };
const model = () => { page(P, null); wr(A`وفي نموذجنا: المفاجأة عند النموذج نفسه`, 1820, 220, 62, '212', 'w1');
  hb(A`النصّ الحقيقيّ`, R.self, 2.5, 420, REAL, pop('212', 'w6')); hb(A`الاختيار الجشع`, W['tau 0'].self, 2.5, 560, GRE, pop('212', 'w15'));
  wr(A`بتّ لكلّ حرف`, 400, 680, 50, '212', 'w6', { al: 'c', c: K.s });
  wr(A`أرجح من الكلام كثيرًا، وليس منه`, 960, 860, 72, '212', 'w20', { al: 'c', c: QU }); wr(A`خارج المجموعة النمطيّة، كالصور كلّها`, 960, 980, 56, '212', 'w25', { al: 'c', c: K.s }); };
export const s2 = [{ n: 'greedy', from: '201', f: greedy }, { n: 'loop', from: '204', f: loop }, { n: 'coin', from: '206', f: coinP }, { n: 'count', from: '208', f: count }, { n: 'surprise', from: '209', f: surprise }, { n: 'aep', from: '210', f: aep }, { n: 'model', from: '212', f: model }];
