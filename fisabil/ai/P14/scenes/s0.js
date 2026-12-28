// s0.js: lines 001-003: a chain of steps with an error, a library with one wrong page in three; the list of the problems; the rule of the game
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, box, chain, pg, AN, RIGHT, WRONG, ONE, RARE } from './kit.js';
const start = () => { page(-1, null); chain(1800, 330, 15, 118, [6], q('001', 'w2', 2)); wr(A`يخطئ في خطوتين من كلّ مئة`, 960, 470, 70, '001', 'w2', { al: 'c', c: K.s }); wr(A`كم مرّة يصحّ جوابه بعد {m|30} خطوة؟`, 960, 590, 86, '001', 'w8', { al: 'c', c: AN });
  [0, 1, 2].forEach(i => { const k = pop('001', 'w16', .5 + i * .2); if (k > 0) pg(1500 - i * 200, 840, 150, 200, k, { c: i === 1 ? WRONG : RIGHT, s: 5 + i }); });
  wr(A`مكتبة تخطئ في صفحة من كلّ ثلاث`, 900, 800, 60, '001', 'w15', { c: K.s }); wr(A`هل نسألها؟`, 900, 930, 86, '001', 'w22', { c: AN }); };
const L = [A`الأخطاء في سلسلة الخطوات`, A`كم محاولة للتصويت؟`, A`خطّ الأساس`, A`أيّ الكلمات تجد الصفحة؟`, A`كم حقيقة في متّجه؟`, A`متى نسأل المكتبة؟`];
const list = () => { page(-1, null); L.forEach((m, i) => { const y = 240 + i * 150, k = cl(pop('002', 'w4') * 6 - i * .9); if (k <= 0) return; alpha(k, () => { dot(1640, y, 52, i < 3 ? RIGHT : ONE); num(i + 1, 1640, y + 26, 76, { al: 'c', c: '#22303a' }); put(m, 1540, y + 28, 88, {}); }); });
  wr(A`الاستدلال`, 420, 400, 96, '002', 'w8', { al: 'c', c: RIGHT }); wr(A`البحث`, 420, 850, 96, '002', 'w13', { al: 'c', c: ONE }); };
const game = () => { page(-1, null); [[A`أوقفوا الفيديو`, 'w4', K.y], [A`حاولوا وحدكم`, 'w6', K.o], [A`ثمّ نحلّ معًا`, 'w8', K.g]].forEach(([m, w, c], i) => { const y = 300 + i * 270; box(m, 960, y, 900, 200, 110, pop('003', w), c); if (i) arrow(960, y - 160, 960, y - 110, { c: K.s, w: 9, h: 28, p: q('003', w, .4) }); }); };
export const s0 = [{ n: 'start', from: '001', f: start }, { n: 'list', from: '002', f: list }, { n: 'game', from: '003', f: game }];
