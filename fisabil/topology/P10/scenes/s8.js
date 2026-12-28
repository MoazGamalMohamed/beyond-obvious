// s8.js: lines 801-806, what the seven solutions have in common (three habits), and what comes next
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, alpha, rrect, num, PI } from 'board';
import { pg, wr, fade, done, habits, notebook, box, view, ring3, INK } from './kit.js';
const H = [['802', A`نعدّ الناقص`, () => { put(M`(-)(-)=+`, 0, 20, 92, { al: 'c', c: INK }); }, [[A`أيّ حدّ مسموح؟`, 0, 'w4', K.y], [A`والمحدّد صفر`, 1, 'w10', K.c]]],
  ['803', A`زوجيّ أم فرديّ؟`, () => { [[-90, 2], [90, 3]].forEach(([x, n]) => { for (let i = 0; i < n; i++) { const y = (i - (n - 1) / 2) * 52; line([[x - 62, y], [x + 62, y]], { c: n === 2 ? '#c4470f' : i === 1 ? '#1d6b45' : '#b9ad8c', w: 14 }); } }); }, [[A`زوجان: قد يعود الجميع`, 0, 'w8', K.y], [A`ثلاثة: يبقى مسار`, 1, 'w13', K.c]]],
  ['804', A`أبسط أداة`, () => { rrect(-150, -34, 300, 80, 8, '#e6cf98', { s: '#8a6a3c', w: 6 }); for (let i = 0; i < 9; i++) line([[-124 + 31 * i, -34], [-124 + 31 * i, i % 4 ? -10 : 6]], { c: '#4b3a1c', w: 5 }); }, [[A`المسطرة: {m|6.2}`, 0, 'w9', K.y], [A`والجواب أصغر: {m|6.1}`, 1, 'w13', K.c]]]];
const end = () => done(A`سبع مسائل، وثلاث عادات`, '801'), hab = () => habits(A`ثلاث عادات نأخذها معنا`, H);
const note = () => notebook(A`نريد: أن تحاولوا وحدكم`, '805', 9, [[A`تسع مسائل أخرى`, 'w4', K.y], [A`وحلولها معها`, 'w7', K.g], [A`في دفتر المحاضرتين`, 'w1', K.s]], 1);
const next = () => { pg(4, 8, A`الجلسة القادمة`); alpha(fade('806', 'w4'), () => { ring3(1420, 560, 190, { f: .5, u: B.T * .14 }); }); alpha(fade('806', 'w9'), () => { const V = view(560, 640, 150, .6 + B.T * .1, .5, .02); box(V, 2, 2, -1, 1, '#4c93b0', { rim: '#ffd24a', w: 8 }); }); wr(A`حاولوا، وأخطئوا، ثمّ حاولوا مرّة أخرى`, 960, 1000, 100, '806', 'w13', { al: 'c' }); };
export const s8 = [{ n: 'done', from: '801', f: end }, { n: 'habits', from: '802', f: hab }, { n: 'note', from: '805', f: note }, { n: 'next', from: '806', f: next }];
