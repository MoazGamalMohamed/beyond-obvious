// s4.js: lines 401-406: the loss mask: question «مثنى قلم هو » 12 letters at 1/2 (1 bit each), answer «قلمان. » 7 letters at 0.9 (0.152 bit each); masked 0.152, unmasked (12 + 1.06) / 19 = 0.69; the question gives 92 % of it (check.py: torch cross entropy)
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, AN, NEWC } from './kit.js';
const P = 3, QG = '#8fa3ad';
// the lesson as two strips: the question (grey) and the answer (green), with their counts under them
const lesson = (y, kq, ka, nums = true) => { box(A`مثنى قلم هو`, 1250, y, 760, 150, 84, kq, QG); box(A`قلمان.`, 560, y, 480, 150, 84, ka, NEWC);
  if (nums && kq >= 1) put(A`{m|12} حرفًا`, 1250, y + 140, 60, { al: 'c', c: QG }); if (nums && ka >= 1) put(A`{m|7} أحرف`, 560, y + 140, 60, { al: 'c', c: NEWC }); };
const task = () => { page(P, null); head(4, A`قناع الخسارة`, '401'); lesson(470, pop('401', 'w12'), pop('401', 'w15'), on('401', 'w16'));
  wr(M`p=\tfrac12`, 1250, 760, 84, '402', 'w3', { al: 'c', c: QG }); wr(M`p=0.9`, 560, 760, 84, '402', 'w9', { al: 'c', c: NEWC });
  wr(A`الخسارة بالبتّ لكلّ حرف: بقناع الخسارة وبلا قناع؟`, 960, 960, 70, '403', 'w1', { al: 'c', c: AN }); };
const go = () => { page(P, null); wr(M`-\log_2\tfrac12=1`, 1300, 260, 80, '404', 'w2', { al: 'c', c: QG }); wr(M`-\log_2 0.9=0.152`, 560, 260, 80, '404', 'w8', { al: 'c', c: NEWC });
  wr(A`بالقناع`, 1820, 460, 72, '405', 'w1', { c: AN }); wr(M`\mathcal{L}=\frac{7\times0.152}{7}=0.152`, 760, 470, 80, '405', 'w2', { al: 'c', c: NEWC });
  wr(A`بلا قناع`, 1820, 700, 72, '405', 'w10', { c: AN }); wr(M`\mathcal{L}=\frac{12\times1+7\times0.152}{19}=\frac{13.06}{19}=0.69`, 760, 710, 80, '405', 'w12', { al: 'c' });
  const k = pop('405', 'w12'); if (k > 0) { const W = 1100, x = 1500; rrect(x - W, 900, W * 12 / 13.06 * cl(k), 70, 8, QG); rrect(x - W + W * 12 / 13.06, 900, W * 1.06 / 13.06 * cl(k * 2 - 1), 70, 8, NEWC); }
  wr(A`من السؤال`, 1000, 1030, 56, '405', 'w15', { al: 'c', c: QG }); wr(A`من الجواب`, 1500, 1030, 56, '405', 'w20', { al: 'r', c: NEWC }); };
const sum4 = () => { page(P, null); lesson(450, 1, 1, false); wr(M`0.92`, 1250, 640, 80, '406', 'w5', { al: 'c', c: QG }); sumUp(A`بلا قناع يتعلّم أن يتوقّع السؤال`, A`والقناع يجعل التدريب على الجواب وحده`, '406', 'w15', 'w23'); };
export const s4 = [{ n: 'task4', from: '401', f: task }, { n: 'go4', from: '404', f: go }, { n: 'sum4', from: '406', f: sum4 }];
