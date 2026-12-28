// s5.js: lines 501-505: low-rank adaptation: W (d x d) plus B (d x r) A (r x d); added 2 d r; share 2 r / d: 512 of 65 536 = 0.78 % (d = 256, r = 1), 65 536 of 16 777 216 = 0.39 % (d = 4096, r = 8) (check.py: torch counts the weights; rank of B A = 1)
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, AN, LO } from './kit.js';
const P = 4, WG = '#4a5a63';
// the picture W + B A: a big square, a tall thin B and a wide thin A
const pic = (x, y, s, k, kb) => { if (k <= 0) return; alpha(cl(k), () => { rrect(x - s, y, s, s, 12, WG, { s: K.s, w: 4 }); put(M`W`, x - s / 2, y + s / 2 + 30, 90, { al: 'c', c: K.w }); put(M`+`, x - s - 70, y + s / 2 + 30, 90, { al: 'c', c: K.w }); });
  if (kb > 0) alpha(cl(kb), () => { const bx = x - s - 150; rrect(bx - 50, y, 50, s, 10, LO); put(M`B`, bx - 25, y + s + 70, 70, { al: 'c', c: LO }); rrect(bx - 70 - s, y + s / 2 - 25, s, 50, 10, LO); put(M`A`, bx - 70 - s / 2, y + s / 2 - 50, 70, { al: 'c', c: LO }); }); };
const task = () => { page(P, null); head(5, A`التكيّف منخفض الرتبة`, '501'); pic(1500, 330, 380, pop('501', 'w7'), pop('501', 'w14'));
  wr(M`d\times d`, 1310, 790, 64, '502', 'w5', { al: 'c', c: K.s }); wr(M`d=256,\ r=1`, 1300, 920, 72, '502', 'w10', { al: 'c', c: AN }); wr(M`d=4096,\ r=8`, 600, 920, 72, '502', 'w16', { al: 'c', c: AN });
  wr(A`كم وزنًا نضيف؟ وما نسبتها؟`, 960, 1040, 64, '502', 'w25', { al: 'c', c: AN }); };
const go = () => { page(P, null); wr(M`A:\ r\times d,\qquad B:\ d\times r`, 960, 260, 84, '503', 'w2', { al: 'c', c: LO }); wr(A`المضاف: {m|2dr}`, 1820, 440, 80, '503', 'w11', { c: K.w }); wr(M`\frac{2dr}{d^2}=\frac{2r}{d}`, 600, 440, 90, '503', 'w22', { al: 'c', c: AN });
  wr(M`d=256,\ r=1:\quad \frac{512}{65\,536}=0.78\%`, 960, 640, 80, '504', 'w1', { al: 'c', c: AN }); wr(M`d=4096,\ r=8:\quad \frac{65\,536}{16\,777\,216}=0.39\%`, 960, 900, 80, '504', 'w15', { al: 'c', c: AN }); };
const sum5 = () => { page(P, null); pic(1300, 280, 300, 1, 1); sumUp(A`النسبة {m|2r/d} تصغر كلّما كبرت {m|d}`, A`فهذا التكيّف ينفع النماذج العملاقة أكثر`, '505', 'w3', 'w13'); };
export const s5 = [{ n: 'task5', from: '501', f: task }, { n: 'go5', from: '503', f: go }, { n: 'sum5', from: '505', f: sum5 }];
