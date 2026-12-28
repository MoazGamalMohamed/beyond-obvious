// s8.js: lines 801-806, what the seven solutions have in common (three habits), and what comes next
import * as B from 'board'; import { K, M, A, put, line, dot, alpha } from 'board';
import { pg, wr, fade, done, habits, notebook, INK, cone4, glow } from './kit.js';
const H = [['802', A`نعدّ قبل أن نحسب`, () => put(M`6=4+2`, 0, 26, 112, { al: 'c', c: INK }), [[A`اتّجاهات عموديّة`, 0, 'w6', K.y], [A`إلكترونات، وحالات ناقصة`, 1, 'w9', K.c]]],
  ['803', A`نبحث عن الشريك`, () => put(M`\mathbold k,\,-\mathbold k`, 0, 26, 104, { al: 'c', c: '#c4470f' }), [[A`مخروط مع مخروط`, 0, 'w10', K.y], [A`ومن بقي وحده هو الجواب`, 1, 'w13', K.c]]],
  ['804', A`ماذا يبقى؟`, () => put(M`1,\,5,\,-3`, 0, 26, 100, { al: 'c', c: INK }), [[A`زوجيّ أم فرديّ`, 0, 'w8', K.y], [A`الكسر، وباقي القسمة`, 1, 'w11', K.c]]]];
const end = () => done(A`سبع مسائل، وثلاث عادات`, '801'), hab = () => habits(A`ثلاث عادات نأخذها معنا`, H);
const note = () => notebook(A`نريد: أن تحاولوا وحدكم`, '805', 14, [[A`أربع عشرة مسألة`, 'w4', K.y], [A`وحلولها معها`, 'w8', K.g], [A`في دفتر المحاضرتين`, 'w1', K.s]], 1);
const next = () => { pg(4, 8, A`الجلسة القادمة`); alpha(fade('806', 'w4'), () => { B.rrect(420, 340, 1080, 330, 50, '#143747', { s: '#8fb3c4', w: 5 }); [0, 1, 2].forEach(i => { const u = B.T * .5 + i * 2.1, x = 960 + (i - 1) * 330 + 60 * Math.sin(u), y = 505 + 70 * Math.sin(u * 1.4); glow(x, y, 120, 120, .7, '255,210,74'); dot(x, y, 58, ['#ffd24a', '#5cc8ea', '#ff9fc6'][i]); put(M`\frac{e}{3}`, x, y + 18, 60, { al: 'c', c: '#0c1a21' }); }); }); wr(A`ثُلث شحنة يتحرّك وحده`, 960, 830, 100, '806', 'w4', { al: 'c' }); wr(A`حاولوا، وأخطئوا، ثمّ حاولوا مرّة أخرى`, 960, 1000, 92, '806', 'w13', { al: 'c' }); };
export const s8 = [{ n: 'done', from: '801', f: end }, { n: 'habits', from: '802', f: hab }, { n: 'note', from: '805', f: note }, { n: 'next', from: '806', f: next }];
