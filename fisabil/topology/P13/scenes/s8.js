// s8.js: lines 801-806, what the seven solutions have in common (three habits), and what comes next
import * as B from 'board'; import { K, M, A, put, line, dot, rrect, alpha } from 'board';
import { pg, wr, fade, done, habits, notebook, INK } from './kit.js';
const H = [['802', A`نعدّ الحالات`, () => put(M`3+1=4`, 0, 26, 112, { al: 'c', c: INK }), [[A`كثافتها صنعت الزوج`, 0, 'w7', K.y], [A`وثلاث بخّرت السائل`, 1, 'w10', K.c]]],
  ['803', A`نتتبّع الإشارة`, () => put(M`(-1)`, 0, 30, 130, { al: 'c', c: '#c4470f' }), [[A`بروتونان، وضفيرة`, 0, 'w4', K.y], [A`وإلكترون من الخارج`, 1, 'w10', K.c]]],
  ['804', A`الخطأ حاصل ضرب`, () => put(M`p\cdot p\cdot p`, 0, 26, 100, { al: 'c', c: INK }), [[A`خطآن في نقطتين`, 0, 'w6', K.y], [A`وثلاث نسخ معًا`, 1, 'w9', K.c]]]];
const end = () => done(A`سبع مسائل، وثلاث عادات`, '801'), hab = () => habits(A`ثلاث عادات نأخذها معنا`, H);
const note = () => notebook(A`نريد: أن تحاولوا وحدكم`, '805', 14, [[A`أربع عشرة مسألة`, 'w4', K.y], [A`وحلولها معها`, 'w8', K.g], [A`في دفتر المحاضرتين`, 'w1', K.s]], 1);
const next = () => { pg(4, 8, A`الجلسة القادمة`); alpha(fade('806', 'w4'), () => { for (let i = 0; i < 8; i++) for (let j = 0; j < 4; j++) { const k = (i * 5 + j * 3) % 7; rrect(560 + 100 * i, 330 + 100 * j, 88, 88, 12, k < 2 ? '#c99a2c' : k < 4 ? '#2b86b4' : '#1d3b47', { s: '#8fb3c4', w: 4 }); } }); wr(A`جدول للمواد، وبلّورات يحميها تناظرها`, 960, 850, 96, '806', 'w4', { al: 'c' }); wr(A`حاولوا، وأخطئوا، ثمّ حاولوا مرّة أخرى`, 960, 1000, 92, '806', 'w10', { al: 'c' }); };
export const s8 = [{ n: 'done', from: '801', f: end }, { n: 'habits', from: '802', f: hab }, { n: 'note', from: '805', f: note }, { n: 'next', from: '806', f: next }];
