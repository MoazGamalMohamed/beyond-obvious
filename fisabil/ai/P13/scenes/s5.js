// s5.js: lines 501-507: twenty sentences about ten people (6, 4, 2, 2 and six once); the Good-Turing estimate N1/N = 6/20 = 0.3; why: take one sentence out, its person is new only if seen once;
// a calibrated model guesses among 12 months for the unseen: err = 0.3 x 11/12 = 0.275; a program and the world of the lecture (4000 people, 300 draws: 0.082 and 0.082) agree
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, tick, SIM, AN, LET, TRUE, OLDC } from './kit.js';
const P = 4, H = [6, 4, 2, 2, 1, 1, 1, 1, 1, 1];
// the sentences as squares, one column per person, from right to left at x0, bottom y0, size s; out = index of a once-seen person taken out
const tally = (x0, y0, s, k, lit = 0, out = -1, kout = 0) => H.forEach((n, i) => { const x = x0 - i * (s + 18); for (let j = 0; j < n; j++) { const v = cl(k * 20 - (i * 2 + j)); if (v <= 0) continue; const once = n === 1, c = once && lit > 0 ? AN : LET;
  const dy = i === out ? -kout * 220 : 0; alpha(v, () => rrect(x - s, y0 - (j + 1) * (s + 8) + dy, s, s, 8, c)); } if (k >= 1) B.num(String(n), x - s / 2, y0 + 52, 40, { al: 'c', c: n === 1 && lit > 0 ? AN : K.s }); });
const task = () => { page(P, null); head(5, A`الكتلة المفقودة`, '501'); tally(1700, 830, 80, q('501', 'w3', 2), pop('501', 'w19'));
  wr(A`عشرون جملة عن عشرة أشخاص`, 960, 340, 62, '501', 'w3', { al: 'c' });
  wr(A`احتمال سؤال جديد عن شخص لم يُذكر؟`, 960, 960, 58, '502', 'w1', { al: 'c', c: AN }); wr(A`ونموذج معاير لا يقول «لا أعرف»: كم يخطئ؟`, 960, 1045, 54, '502', 'w11', { al: 'c', c: AN }); };
const solve = () => { page(P, null); const ko = on('504', 'w2') ? q('504', 'w2', 1) * (1 - q('504', 'w23', .6)) : 0; tally(1000, 760, 66, 1, 1, 6, ko);
  if (ko > 0) wr(A`جديد`, 1000 - 6 * 84 - 33, 760 - 74 - 220 * ko - 30, 44, '504', 'w2', { al: 'c', c: AN });
  wr(A`تقدير غود وتورنغ للكتلة المفقودة {m|m_0}:`, 1820, 330, 52, '503', 'w2', { c: K.s }); wr(M`\hat m_0=\frac{N_1}{N}=\frac{6}{20}=0.3`, 1820, 450, 66, '503', 'w11', { al: 'r', c: AN });
  wr(A`{m|N_1}: من ذُكروا مرّة، {m|N}: عدد الجمل`, 1820, 560, 46, '503', 'w11', { c: K.s });
  wr(A`أخرج جملة: صاحبها غائب عن الباقي إذا ذُكر مرّة`, 1820, 670, 46, '504', 'w2', { c: LET });
  wr(A`الخطأ {m|\approx} {m|0.3\times\frac{11}{12}=0.275}`, 1820, 790, 54, '505', 'w18', { c: K.w }); wr(A`يخمّن بين {m|12} شهرًا فيمن لم يره`, 1820, 885, 46, '505', 'w6', { c: K.s });
  wr(A`برنامج: {m|6/20}. وعالم المحاضرة، {m|300} تجربة:`, 1820, 970, 44, '506', 'w3', { c: K.s }); wr(M`N_1/N=0.082,\ \ m_0=0.082`, 1820, 1040, 50, '506', 'w21', { al: 'r', c: TRUE });
  if (on('506', 'w21')) tick(1110, 1010, 66, q('506', 'w21', .5)); };
const sum5 = () => { page(P, null); tally(1300, 690, 66, 1, 1); sumUp(A`من ظهر مرّة كان قريبًا جدًّا من ألّا يظهر`, A`فعددهم يقيس الكتلة المفقودة، ومن لا يقول «لا أعرف» يخطئ بقدرها`, '507', 'w3', 'w13'); };
export const s5 = [{ n: 'task5', from: '501', f: task }, { n: 'solve5', from: '503', f: solve }, { n: 'sum5', from: '507', f: sum5 }];
