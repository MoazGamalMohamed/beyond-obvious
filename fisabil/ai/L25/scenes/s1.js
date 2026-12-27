// s1.js: lines 101-109: the model gives a score to every letter; the softmax term by term; the first letter after our beginning (ta 0.55, space 0.36);
// the wheel; the ruler and a uniform random number U (sampling); why it is right; four of the five texts began with ta; the random seed
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, term, card, tick, cross, machine, bubble, strip, bars, under, SIM, QU, REAL, GRE, HOT, GREY, PAPER, INK } from './kit.js';
const P = 0;
const F1 = SIM.puzzle.first['1.0'];                                     // [[letter, p], ...] after «...الدراجات.ظل» at tau = 1, the 8 most likely
const PR = [F1[0][1], F1[1][1], F1[2][1], F1[3][1]]; const REST = 1 - PR.reduce((a, b) => a + b, 0);
const SL = [[A`ت`, PR[0], K.y], [A`مسافة`, PR[1], K.c], [A`م`, PR[2], K.g], [A`ا`, PR[3], K.p], [A`غيرها`, REST, '#5d6d75']];
const scores = () => { page(P, null); wr(A`ماذا يعطينا النموذج؟`, 960, 200, 80, '101', 'w1', { al: 'c', c: QU });
  machine(300, 560, 220, 56, 6, () => pop('102', 'w1', .6)); wr(A`لا يكتب حرفًا`, 300, 640, 52, '102', 'w2', { al: 'c', c: GRE });
  wr(A`يعطي لكلّ حرف درجة {m|s_i}`, 1820, 340, 62, '102', 'w5'); wr(A`والاختيار علينا نحن`, 1820, 440, 58, '102', 'w9', { c: QU });
  wr(M`p_i=\frac{e^{s_i}}{\sum_j e^{s_j}}`, 1300, 700, 96, '103', 'w1', { al: 'c', c: K.c }); wr(A`العظمى الليّنة {m|\text{(softmax)}}`, 1820, 550, 54, '103', 'w1', { c: K.s });
   wr(A`الأسّ: كلّ عدد موجب`, 1820, 900, 54, '103', 'w13'); wr(A`القسمة: المجموع واحد`, 1100, 900, 54, '103', 'w18', { c: K.g });
  wr(A`{m|p_i}: احتمال الحرف {m|i}`, 1820, 1010, 50, '103', 'w5', { c: K.s }); };
const first = () => { page(P, null); wr(A`في بدايتنا:`, 1820, 200, 62, '104', 'w1'); strip(A`...رياضة الدراجات. ظل`, 1380, 200, 760, 50, pop('104', 'w3'), QU);
  wr(A`الحرف التالي، عند {m|\tau=1}:`, 1820, 330, 56, '104', 'w8', { c: K.s });
  const k = q('104', 'w10', 1.2); bars(SL.map(([m, p]) => [m, p]), 1500, 820, 170, 70, 440, .6, k, i => SL[i][2], { num: 1, z: 50 });
  wr(A`فتصير: ظلت`, 1415, 960, 44, '104', 'w15', { al: 'c', c: K.y }); wr(A`فتتمّ الكلمة`, 1175, 1030, 44, '104', 'w21', { al: 'c', c: K.c }); };
// the wheel: slices as large as the probabilities; the pointer spins and stops in a slice
const wheel = () => { page(P, null); wr(A`عجلة من قطع، كلّ قطعة بقدر احتمال حرفها`, 1820, 200, 62, '105', 'w1');
  const X = 620, Y = 620, R = 300, k = pop('105', 'w3', .8); let a0 = Math.PI / 2;
  if (k > 0) group(X, Y, Math.min(k, 1), () => { SL.forEach(([m, p, c]) => { const a1 = a0 - p * 2 * Math.PI, n = Math.max(4, Math.ceil(p * 80)); const Pt = [[0, 0]]; for (let i = 0; i <= n; i++) { const t = lerp(a0, a1, i / n); Pt.push([R * Math.cos(t), -R * Math.sin(t)]); } poly(Pt, c); const am = (a0 + a1) / 2; if (p > .1) put(m, R * .6 * Math.cos(am), -R * .6 * Math.sin(am) + 22, 64, { al: 'c', c: K.bg }); a0 = a1; }); ring(0, 0, R, { c: K.w, w: 5 }); });
  const t = cl((B.T - at('105', 'w11')) / 2.4), spin = 1 - Math.pow(1 - t, 3), ang = Math.PI / 2 - (spin * 4 + .12) * 2 * Math.PI;   // lands at 0.12 of a turn: in the ta slice
  if (k > 0) { line([[X, Y], [X + R * .9 * Math.cos(ang), Y - R * .9 * Math.sin(ang)]], { c: K.w, w: 10 }); dot(X, Y, 22, K.w); }
  SL.forEach(([m, p, c], i) => { const kk = pop('105', 'w6', .5 + i * .15); if (kk <= 0) return; alpha(cl(kk), () => { rrect(1700 - 40, 380 + i * 110 - 32, 40, 40, 6, c); put(m, 1620, 380 + i * 110 + 4, 50, { c: K.w }); B.num(p.toFixed(2), 1180, 380 + i * 110 + 4, 50, { al: 'l', c }); }); });
  wr(A`ندير العجلة، ونكتب الحرف الذي تقف عنده`, 1820, 1000, 56, '105', 'w11', { c: QU }); };
// the ruler of length one, and a uniform random number U falling in a piece
const ruler = () => { page(P, null); wr(A`في الحاسوب: عدد عشوائيّ {m|U} بين {m|0} و{m|1}`, 1820, 200, 62, '106', 'w1');
  wr(A`توزيعه منتظم: لا تفضّل فيه قيمة على قيمة`, 1820, 300, 54, '106', 'w9', { c: K.s });
  const x0 = 260, W = 1400, y = 560, k = q('106', 'w17', 1.2); let a = 0;
  SL.forEach(([m, p, c], i) => { const u = cl(k * 5 - i); if (u <= 0) return; rrect(x0 + a * W, y - 50, p * W * u, 100, 4, c); if (p > .1 && u >= 1) put(m, x0 + (a + p / 2) * W, y + 22, 58, { al: 'c', c: K.bg }); a += p; });
  if (k > 0) { [[0, M`0`], [PR[0], M`F_1`], [PR[0] + PR[1], M`F_2`], [1, M`1`]].forEach(([v, m]) => { line([[x0 + v * W, y + 55], [x0 + v * W, y + 80]], { c: K.w, w: 4 }); put(m, x0 + v * W, y + 140, 50, { al: 'c', c: K.s }); }); }
  const U = .31, ku = pop('106', 'w23'); if (ku > 0) { arrow(x0 + U * W, y - 210, x0 + U * W, y - 60, { c: K.w, w: 8, h: 28, p: cl(ku) }); put(M`U=0.31`, x0 + U * W, y - 230, 54, { al: 'c', c: K.w, a: cl(ku) }); }
  wr(A`نأخذ القطعة التي يقع فيها العدد: التاء`, 1820, 820, 56, '106', 'w23');
  term(A`أخذ العيّنات`, M`\text{sampling}`, 1820, 970, 80, '106', 'w29', { id2: '9106', f2: .02 }); };
const proof = () => { page(P, null); wr(A`لماذا يصحّ؟`, 960, 200, 80, '107', 'w1', { al: 'c', c: QU });
  wr(M`P(X=i)=P(F_{i-1}\le U<F_i)=F_i-F_{i-1}=p_i`, 960, 380, 76, '107', 'w3', { al: 'c', c: K.c });
  wr(A`التوزيع منتظم: الاحتمال بقدر الطول`, 1820, 520, 54, '107', 'w3', { c: K.s }); wr(A`وطول القطعة هو احتمال حرفها`, 1820, 610, 54, '107', 'w12', { c: K.s });
  wr(A`في نصوصنا الخمسة:`, 1820, 760, 60, '108', 'w1'); [A`ت`, A`ت`, A`ت`, A`ت`, A`مسافة`].forEach((m, i) => card(m, 1100 - i * 190, 760, 56, pop('108', i < 4 ? 'w5' : 'w7', .4 + i * .12), { c: i < 4 ? K.y : K.c }));
  wr(A`ثمّ افترقت: فمن هنا الاختلاف`, 1820, 920, 62, '108', 'w9', { c: QU }); };
const seed = () => { page(P, null); wr(A`العدد العشوائيّ في الحاسوب حساب`, 1820, 220, 64, '109', 'w1');
  wr(M`u_0\to u_1\to u_2\to u_3\to\cdots`, 960, 420, 84, '109', 'w5', { al: 'c', c: K.c }); wr(A`يبدأ من عدد أوّل {m|u_0}`, 1820, 560, 56, '109', 'w6', { c: K.s });
  term(A`البذرة`, M`\text{the random seed}`, 1820, 700, 84, '109', 'w10', { id2: '9109', f2: .02 });
  wr(A`البذرة نفسها، النصّ نفسه، حرفًا حرفًا`, 960, 900, 64, '109', 'w12', { al: 'c', c: QU }); };
export const s1 = [{ n: 'scores', from: '101', f: scores }, { n: 'first', from: '104', f: first }, { n: 'wheel', from: '105', f: wheel }, { n: 'ruler', from: '106', f: ruler }, { n: 'proof', from: '107', f: proof }, { n: 'seed', from: '109', f: seed }];
