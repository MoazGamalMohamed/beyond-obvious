// s0.js: lines 001-007: an invented word, «زرمبوق», whose dual every Arabic speaker knows; our model of Lecture 24 answers «المسلمون»; the three questions of the lecture
import * as B from 'board'; import { K, M, A, put, q, at, on, lin, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, fade, page, card, tick, cross, machine, bubble, QU, ANS, OLD, BAD } from './kit.js';
const P = 9;
const word = () => { page(P, null); wr(A`زرمبوق`, 960, 360, 210, '001', 'w1', { al: 'c', c: QU });
  wr(A`كلمة ليست في أيّ معجم`, 960, 520, 72, '001', 'w2', { al: 'c' }); wr(A`اخترعناها اليوم`, 960, 620, 58, '001', 'w7', { al: 'c', c: K.s });
  wr(A`مثنّاها عند أيّ عربيّ، بلا تردّد:`, 1820, 850, 64, '002', 'w8'); const k = pop('002', 'w12'); bubble(A`زرمبوقان`, 560, 830, 96, k, ANS); if (k > 0) tick(170, 830, 80, q('002', 'w12', .5)); };
const asked = () => { page(P, null); machine(330, 1010, 300, 70, 6, () => pop('003', 'w2', .6)); wr(A`نموذج المحاضرة {m|24}`, 330, 330, 54, '003', 'w2', { al: 'c', c: K.c });
  wr(A`درّبناه على أكثر من {m|2\times10^{8}} حرف`, 1820, 210, 56, '003', 'w9', { c: K.s });
  wr(A`كتبنا له:`, 1820, 400, 60, '003', 'w15'); bubble(A`مثنّى زرمبوق هو`, 1180, 380, 80, pop('003', 'w17'), QU);
  wr(A`فكتب:`, 1820, 620, 60, '004', 'w1'); const k = pop('004', 'w2'); bubble(A`المسلمون`, 1180, 600, 80, k, K.c); if (k > 0) cross(860, 600, 70, q('004', 'w8', .5));
  wr(A`الكلمة صحيحة، وتشبه نصّه القديم`, 1820, 840, 58, '004', 'w3', { c: OLD }); wr(A`لكنّها ليست جوابًا`, 1820, 950, 66, '004', 'w8', { c: BAD }); };
const qs = () => { page(P, null); wr(A`أسئلتنا ثلاثة`, 960, 210, 80, '005', 'w1', { al: 'c', c: QU });
  [['005', 'w3', 1590], ['006', 'w1', 960], ['007', 'w1', 330]].forEach(([id, f, x]) => { const k = pop(id, f, .5); if (k <= 0) return; alpha(cl(k), () => { rrect(x - 285, 320, 570, 560, 26, '#122730', { s: QU, w: 6 }); }); });
  wr(A`لماذا لا يجيب؟`, 1590, 620, 66, '005', 'w3', { al: 'c', c: QU }); wr(A`كيف نعلّمه أن يجيب،`, 960, 575, 60, '006', 'w1', { al: 'c', c: QU }); wr(A`بأقلّ تغيير ممكن؟`, 960, 675, 60, '006', 'w5', { al: 'c', c: QU });
  wr(A`وماذا يخسر`, 330, 575, 64, '007', 'w1', { al: 'c', c: QU }); wr(A`حين يتعلّم؟`, 330, 675, 64, '007', 'w3', { al: 'c', c: QU }); };
export const s0 = [{ n: 'word', from: '001', f: word }, { n: 'asked', from: '003', f: asked }, { n: 'qs', from: '005', f: qs }];
