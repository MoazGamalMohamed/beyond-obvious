// s7.js: lines 701-705: one thread (the cost of improvement, the honesty of numbers), each answer by a second way, the problems of the notes, and the end of the course
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, box, tick, scale, AN, MOD, TRUE } from './kit.js';
const thread = () => { page(5, null); wr(A`ستّ مسائل، وخيط واحد`, 960, 200, 104, '701', 'w1', { al: 'c', c: AN });
  box(A`ثمن التحسّن`, 1420, 380, 640, 150, 72, pop('701', 'w8'), MOD); [[A`قاع الوادي`, 'w11'], [A`توازن الأواني`, 'w13'], [A`قفزة صنعتها المسطرة`, 'w15']].forEach(([m, w], i) => wr(m, 1700, 540 + i * 80, 54, '701', w, { c: MOD }));
  box(A`صدق الأرقام`, 500, 380, 640, 150, 72, pop('702', 'w4'), TRUE); [[A`ميزان يكافئ الحقيقة`, 'w7'], [A`عدّ لما لم نره`, 'w10'], [A`توازن بين المكافأة والقديم`, 'w14']].forEach(([m, w], i) => wr(m, 780, 540 + i * 80, 54, '702', w, { c: TRUE }));
  const k = pop('702', 'w4'); if (k > 0) scale(500, 900, .38 * k, 0); };
const ways = () => { page(5, null); wr(A`كلّ جواب بطريق ثانٍ`, 960, 250, 120, '703', 'w3', { al: 'c', c: AN }); [[A`بالبحث عن أدنى نقطة`, 'w8'], [A`وبالقرعة مئات الآلاف من المرّات`, 'w12'], [A`وبالصعود على الميل`, 'w17']].forEach(([m, w], i) => { const y = 480 + i * 200; wr(m, 1560, y, 100, '703', w); if (on('703', w)) tick(330, y - 34, 90, q('703', w, .5)); }); };
const end = () => { page(5, null); if (!on('705', -.02)) { wr(A`في ملفّ كلّ محاضرة`, 960, 420, 124, '704', 'w1', { al: 'c' }); wr(A`مسائل أخرى، وحلولها كاملة`, 960, 640, 110, '704', 'w5', { al: 'c', c: AN }); return; }
  wr(A`من عصبون واحد`, 1450, 450, 96, '705', 'w4', { al: 'c', c: K.c }); arrow(1080, 430, 860, 430, { c: K.s, w: 10, h: 34, p: q('705', 'w7', .5) }); wr(A`إلى نموذج يكتب ويجيب`, 470, 450, 96, '705', 'w7', { al: 'c', c: AN });
  wr(A`نعرف ثمنه، ونسأل عن صدقه`, 960, 760, 100, '705', 'w11', { al: 'c' }); };
export const s7 = [{ n: 'thread7', from: '701', f: thread }, { n: 'ways7', from: '703', f: ways }, { n: 'end7', from: '704', f: end }];
