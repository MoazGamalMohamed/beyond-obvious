// s6.js: lines 601-606: one weight x, catastrophic forgetting in the harmonic approximation: old loss (1/2) h x^2, curvature h = 3, toward 0; new (1/2) k (x - 1)^2, k = 1, toward 1; forces equal: 3x = 1 - x, x = 1/4; in general x = k / (h + k);
// the old loss rises by (1/2) 3 (1/4)^2 = 0.094 (check.py: gradient descent reaches 0.25); h -> 0: x -> 1 at no cost; h -> infinity: x -> 0, the lesson is not learned
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, spring, AN, OLDC, NEWC } from './kit.js';
const P = 5;
// the two springs between two walls; the weight at u in [0, 1] (0 = where the old pulls, 1 = where the new pulls); the axis below
const rig = (y, u, k, n1 = 14, n2 = 14, axis = true) => { if (k <= 0) return; alpha(cl(k), () => { const L = 420, R = 1500, x0 = 660, x1 = 1260, xw = lerp(x0, x1, u);
  line([[L, y - 120], [L, y + 120]], { c: K.s, w: 10 }); line([[R, y - 120], [R, y + 120]], { c: K.s, w: 10 }); spring(L, xw - 40, y, OLDC, n1); spring(xw + 40, R, y, NEWC, n2); dot(xw, y, 40, AN);
  if (axis) { line([[x0 - 40, y + 190], [x1 + 40, y + 190]], { c: K.s, w: 4 }); [[x0, M`0`], [x1, M`1`]].forEach(([x, m]) => { line([[x, y + 175], [x, y + 205]], { c: K.s, w: 4 }); put(m, x, y + 260, 56, { al: 'c', c: K.s }); }); } }); };
const task = () => { page(P, null); head(6, A`النسيان الكارثيّ`, '601'); rig(520, 0, pop('601', 'w3'));
  wr(M`\tfrac12 h\,x^2,\ \ h=3`, 540, 330, 70, '601', 'w9', { al: 'c', c: OLDC }); wr(M`\tfrac12 k\,(x-1)^2,\ \ k=1`, 1500, 330, 70, '601', 'w30', { al: 'c', c: NEWC });
  wr(A`أين يستقرّ؟ وكم تزيد الخسارة القديمة؟`, 960, 930, 68, '602', 'w1', { al: 'c', c: AN }); wr(A`وإن كان الانحناء {m|h} صغيرًا جدًّا أو كبيرًا جدًّا؟`, 960, 1035, 62, '602', 'w8', { al: 'c', c: AN }); };
const go = () => { page(P, null); rig(330, on('603', 'w19') ? .25 * q('603', 'w19', 1) : 0, 1, 14, 14);
  wr(M`3x=1\cdot(1-x)`, 960, 680, 84, '603', 'w12', { al: 'c' }); wr(M`x=\tfrac14`, 960, 790, 90, '603', 'w19', { al: 'c', c: AN });
  wr(M`x^*=\frac{k}{h+k}`, 1450, 950, 84, '604', 'w3', { al: 'c', c: NEWC }); wr(M`\Delta\mathcal{L}_{\rm old}=\tfrac12\cdot3\cdot\big(\tfrac14\big)^2=0.094`, 620, 950, 72, '604', 'w13', { al: 'c', c: OLDC }); wr(A`والنزول التدرّجيّ: {m|x=0.25}`, 960, 1050, 56, '604', 'w30', { al: 'c', c: K.s }); };
const ends = () => { page(P, null); wr(A`النهايتان`, 1820, 220, 80, '605', 'w1', { c: AN });
  wr(M`h\to0`, 360, 420, 72, '605', 'w3', { al: 'r', c: OLDC }); rig(420, .97, pop('605', 'w3'), 30, 14, false); wr(A`يذهب إلى المهمّة الجديدة بلا نسيان`, 960, 600, 60, '605', 'w7', { al: 'c', c: NEWC });
  wr(M`h\to\infty`, 360, 790, 72, '605', 'w17', { al: 'r', c: OLDC }); rig(790, .03, pop('605', 'w17'), 4, 14, false); wr(A`لا يتحرّك، ولا تُتعلَّم المهمّة`, 960, 980, 60, '605', 'w22', { al: 'c', c: K.r }); };
const sum6 = () => { page(P, null); rig(450, .25, 1, 14, 14, false); sumUp(A`التعلّم يمشي حيث الانحناء صغير`, A`وحيث الانحناء كبير يُحفظ القديم`, '606', 'w3', 'w14'); };
export const s6 = [{ n: 'task6', from: '601', f: task }, { n: 'go6', from: '603', f: go }, { n: 'ends6', from: '605', f: ends }, { n: 'sum6', from: '606', f: sum6 }];
