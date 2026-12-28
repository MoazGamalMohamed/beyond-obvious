// s7.js: lines 701-705: one thread (reasoning, then search), each answer by a second way, the problems of the notes, and the question of Lecture 31
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, box, tick, AN, RIGHT, ONE } from './kit.js';
const thread = () => { page(5, null); wr(A`ستّ مسائل، وخيط واحد`, 960, 200, 104, '701', 'w1', { al: 'c', c: AN });
  box(A`الاستدلال`, 1420, 400, 640, 160, 84, pop('701', 'w10'), RIGHT); [[A`أخطاء تتراكم`, 'w12'], [A`تصويت يقوّي الأرجح`, 'w14'], [A`خطّ أساس يزيل الضجيج`, 'w17']].forEach(([m, w], i) => wr(m, 1700, 610 + i * 135, 66, '701', w, { c: RIGHT }));
  box(A`البحث`, 500, 400, 640, 160, 84, pop('702', 'w4'), ONE); [[A`كلمات تجد الصفحة`, 'w10'], [A`متّجه له سعة`, 'w13'], [A`سؤال له تكلفة`, 'w16']].forEach(([m, w], i) => wr(m, 780, 610 + i * 135, 66, '702', w, { c: ONE })); };
const ways = () => { page(5, null); wr(A`كلّ جواب بطريق ثانٍ`, 960, 250, 120, '703', 'w3', { al: 'c', c: AN }); [[A`مليون لعبة`, 'w8'], [A`مئتا ألف تصويت`, 'w11'], [A`مليون متّجه`, 'w15']].forEach(([m, w], i) => { const y = 480 + i * 200; wr(m, 1360, y, 110, '703', w); if (on('703', w)) tick(520, y - 34, 90, q('703', w, .5)); }); };
// a little picture of n x n squares that goes from noise (u = 0) to a simple house (u = 1); fixed noise, no picture of a model is shown
const rnd = [...Array(256)].map((_, i) => { const v = Math.sin(i * 127.1 + 11.7) * 43758.5453; return v - Math.floor(v); });
const house = (i, j) => (j > 7 && j < 14 && i > 3 && i < 12) ? (i > 6 && i < 9 && j > 10 ? .15 : .95) : (j > 2 && j <= 7 && Math.abs(i - 7.5) < j - 1.8 ? .6 : .08);
const pic = (x, y, s, u, k) => { if (k <= 0) return; alpha(cl(k), () => { for (let j = 0; j < 16; j++) for (let i = 0; i < 16; i++) { const v = Math.round(255 * (rnd[j * 16 + i] * (1 - u) + house(i, j) * u)); rrect(x - s / 2 + i * s / 16, y - s / 2 + j * s / 16, s / 16 + .5, s / 16 + .5, 0, `rgb(${v},${v},${v})`); } }); };
const end = () => { page(5, null); if (!on('705', -.02)) { wr(A`في ملفّ كلّ محاضرة`, 960, 420, 124, '704', 'w1', { al: 'c' }); wr(A`مسائل أخرى، وحلولها كاملة`, 960, 640, 110, '704', 'w5', { al: 'c', c: AN }); return; }
  wr(A`المحاضرة الحادية والثلاثون`, 960, 230, 104, '705', 'w2', { al: 'c', c: K.p }); [0, .35, .7, 1].forEach((u, i) => { pic(1560 - i * 400, 540, 280, u, pop('705', 'w9', .5 + i * .3)); if (i) arrow(1730 - i * 400 + 25, 540, 1730 - i * 400 - 15, 540, { c: K.s, w: 8, h: 22, p: q('705', 'w11', .4) }); });
  wr(A`كيف يرسم النموذج صورة جديدة من ضجيج خالص؟`, 960, 900, 86, '705', 'w10', { al: 'c' }); };
export const s7 = [{ n: 'thread7', from: '701', f: thread }, { n: 'ways7', from: '703', f: ways }, { n: 'end7', from: '704', f: end }];
