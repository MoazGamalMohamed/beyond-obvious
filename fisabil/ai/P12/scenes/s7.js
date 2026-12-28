// s7.js: lines 701-704: one thread (how we sample from a fixed model, how we change the model), each answer by a second way, and the scaling laws of the next lecture
import * as B from 'board'; import { K, M, A, put, q, at, on, cl, lerp, line, arrow, dot, ring, rrect, poly, alpha, group, num } from 'board';
import { wr, fade, pop, page, head, sumUp, box, spring, die, tick, AN, HOT, OLDC, NEWC } from './kit.js';
const thread = () => { page(5, null); wr(A`ستّ مسائل، وخيط واحد`, 960, 220, 104, '701', 'w1', { al: 'c', c: AN });
  box(A`النموذج ثابت: نختار كيف نأخذ العيّنات`, 1340, 480, 900, 170, 64, pop('701', 'w5'), HOT); const k = pop('701', 'w14'); if (k > 0) die(560, 480, 1.1 * k, 4, .2);
  box(A`نغيّر النموذج نفسه`, 1340, 760, 900, 170, 64, pop('701', 'w18'), NEWC); [[A`بقناع الخسارة`, 'w22'], [A`بأوزان قليلة`, 'w23'], [A`بانحناء يحفظ القديم`, 'w25']].forEach(([m, w], i) => wr(m, 1700 - i * 470, 960, 60, '701', w, { c: NEWC })); };
const ways = () => { page(5, null); wr(A`كلّ جواب بطريق ثانٍ`, 960, 250, 120, '702', 'w3', { al: 'c', c: AN }); [[A`درجة الحرارة بصيغتين`, 'w8'], [A`والعملة بكتابة السلاسل كلّها`, 'w10'], [A`والنابض بالنزول التدرّجيّ`, 'w14']].forEach(([m, w], i) => { const y = 480 + i * 200; wr(m, 1560, y, 100, '702', w); if (on('702', w)) tick(330, y - 34, 90, q('702', w, .5)); }); };
const next = () => { page(5, null); if (!on('704', -.02)) { wr(A`في ملفّ كلّ محاضرة`, 960, 420, 124, '703', 'w1', { al: 'c' }); wr(A`مسائل أخرى، وحلولها كاملة`, 960, 640, 110, '703', 'w5', { al: 'c', c: AN }); return; }
  wr(A`المحاضرة السابعة والعشرون`, 960, 230, 104, '704', 'w2', { al: 'c', c: K.p }); [0, 1, 2].forEach(i => { const k = pop('704', 'w6', .5 + i * .2); if (k > 0) { const s = 90 + i * 90; rrect(1250 - i * 330 - s / 2, 760 - s, s, s, 14, ['#2f6f8f', '#3f8f6f', '#c4772f'][i]); } });
  wr(A`كيف تكبر النماذج العملاقة، وكم يكلّف كلّ تحسّن؟`, 960, 930, 84, '704', 'w6', { al: 'c' }); };
export const s7 = [{ n: 'thread7', from: '701', f: thread }, { n: 'ways7', from: '702', f: ways }, { n: 'next7', from: '703', f: next }];
