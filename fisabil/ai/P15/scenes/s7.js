// s7.js: lines 701-705: one thread (drawing, then lower cost), each answer by a second way, the last problem video of the course
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, pop, page, box, tick, AN, ONE, NOISE } from './kit.js';
const thread = () => { page(5, null); wr(A`ستّ مسائل، وخيط واحد`, 960, 200, 104, '701', 'w1', { al: 'c', c: AN });
  box(A`نموذج يرسم`, 1420, 400, 640, 160, 84, pop('701', 'w8'), NOISE); [[A`تقدير يعطي الاتّجاه`, 'w10'], [A`طلب يشدّ`, 'w13'], [A`تكرار يدفع إلى النسخ`, 'w15']].forEach(([m, w], i) => wr(m, 1700, 610 + i * 135, 66, '701', w, { c: NOISE }));
  box(A`تكلفة أقلّ`, 500, 400, 640, 160, 84, pop('702', 'w4'), ONE); [[A`بتّات أقلّ`, 'w6'], [A`خبراء يتقاسمون العمل`, 'w8'], [A`مسوّدة توفّر القراءات`, 'w11']].forEach(([m, w], i) => wr(m, 780, 610 + i * 135, 66, '702', w, { c: ONE })); };
const ways = () => { page(5, null); wr(A`كلّ جواب بطريق ثانٍ`, 960, 250, 120, '703', 'w3', { al: 'c', c: AN }); [[A`نعدّ النقاط العشوائيّة`, 'w8'], [A`نحرّك الجسيمات`, 'w11'], [A`ننفّذ القواعد حرفًا حرفًا`, 'w13']].forEach(([m, w], i) => { const y = 480 + i * 200; wr(m, 1460, y, 100, '703', w); if (on('703', w)) tick(420, y - 34, 90, q('703', w, .5)); }); };
const end = () => { page(5, null); if (!on('705', -.02)) { wr(A`آخر فيديو للمسائل`, 960, 420, 124, '704', 'w2', { al: 'c', c: AN }); wr(A`وفي ملفّ كلّ محاضرة مسائل أخرى وحلولها`, 960, 640, 90, '704', 'w7', { al: 'c' }); return; }
  wr(A`لا تصدّقوا جوابًا، ولو كان جوابكم`, 960, 400, 108, '705', 'w5', { al: 'c' }); wr(A`حتّى تصلوا إليه بطريق ثانٍ`, 960, 600, 108, '705', 'w11', { al: 'c', c: AN }); wr(A`إلى اللقاء`, 960, 860, 120, '705', 'w16', { al: 'c', c: K.p }); };
export const s7 = [{ n: 'thread7', from: '701', f: thread }, { n: 'ways7', from: '703', f: ways }, { n: 'end7', from: '704', f: end }];
