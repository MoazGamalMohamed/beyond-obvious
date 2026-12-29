// s8.js: lines 801-806, what the seven solutions have in common (three habits), and what comes next
import * as B from 'board'; import { K, M, A, put, line, dot, ring, rrect, alpha, PI, TAU } from 'board';
import { pg, wr, fade, done, habits, notebook, electron, volt, INK } from './kit.js';
const H = [['802', A`نعدّ الشحنة كلّها`, () => put(M`1+1=2`, 0, 26, 112, { al: 'c', c: INK }), [[A`تنتقل وتنقسم`, 0, 'w4', K.y], [A`وحاصل الجمع ثابت`, 1, 'w8', K.c]]],
  ['803', A`لا نكتفي بواحد`, () => { volt(-70, 0, 56, -.7, { c: '#1f7fa3' }); volt(70, 0, 56, .6, { c: '#c4470f' }); }, [[A`نقطتان، ومقياسان`, 0, 'w5', K.y], [A`التيّار، والمقاومة`, 1, 'w11', K.c]]],
  ['804', A`نضع الأرقام`, () => put(M`2\times10^{-5}`, 0, 26, 100, { al: 'c', c: INK }), [[A`اثنان يكفيان`, 0, 'w8', K.y], [A`والألوان ثلاثة`, 1, 'w15', K.c]]]];
const end = () => done(A`سبع مسائل، وثلاث عادات`, '801'), hab = () => habits(A`ثلاث عادات نأخذها معنا`, H);
const note = () => notebook(A`نريد: أن تحاولوا وحدكم`, '805', 13, [[A`ثلاث عشرة مسألة`, 'w4', K.y], [A`وحلولها معها`, 'w8', K.g], [A`في دفتر المحاضرتين`, 'w1', K.s]], 1);
const next = () => { pg(4, 8, A`الجلسة القادمة`); alpha(fade('806', 'w4'), () => { rrect(460, 480, 1000, 80, 40, '#4f7f96', { s: '#cfe6f0', w: 5 }); for (const s of [-1, 1]) { const g = B.g, x = 960 + s * 500; g.save(); g.beginPath(); g.rect(s < 0 ? x - 90 : x, 400, 90, 240); g.clip(); electron(x, 520, 74, {}); g.restore(); } }); wr(A`سلك في طرفيه نمطا مايورانا`, 960, 830, 104, '806', 'w7', { al: 'c' }); wr(A`حاولوا، وأخطئوا، ثمّ حاولوا مرّة أخرى`, 960, 1000, 96, '806', 'w11', { al: 'c' }); };
export const s8 = [{ n: 'done', from: '801', f: end }, { n: 'habits', from: '802', f: hab }, { n: 'note', from: '805', f: note }, { n: 'next', from: '806', f: next }];
