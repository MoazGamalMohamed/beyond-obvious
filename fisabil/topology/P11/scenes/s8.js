// s8.js: lines 801-806, what the seven solutions have in common (three habits), and what comes next
import * as B from 'board'; import { K, M, A, put, line, arrow, dot, alpha, PI, TAU } from 'board';
import { pg, wr, fade, done, habits, notebook, INK } from './kit.js';
const small = () => { const P = []; for (let i = 0; i <= 120; i++) { const a = TAU * i / 120, r = 66 + 28 * Math.cos(6 * a); P.push([r * Math.cos(a), r * Math.sin(a)]); } line(P, { c: '#c4470f', w: 11 }); };
const H = [['802', A`زوجيّ أم فرديّ؟`, () => put(M`(-1)^{\nu}`, 0, 30, 128, { al: 'c', c: INK }), [[A`الأنبوب والإشارات`, 0, 'w9', K.y], [A`والحلقتان`, 1, 'w14', K.c]]],
  ['803', A`هل انغلقت الفجوة؟`, () => { line([[-140, -60], [0, 0], [140, -60]], { c: '#1f7fa3', w: 11 }); line([[-140, 60], [0, 0], [140, 60]], { c: '#c4470f', w: 11 }); }, [[A`قبل الجمع نسأل`, 0, 'w3', K.y], [A`{m|0+0=1}`, 1, 'w9', K.c]]],
  ['804', A`نسأل التناظر أوّلًا`, small, [[A`كتب الحدّ الثالث`, 0, 'w9', K.y], [A`وأعطانا النجمة`, 1, 'w13', K.c]]]];
const end = () => done(A`سبع مسائل، وثلاث عادات`, '801'), hab = () => habits(A`ثلاث عادات نأخذها معنا`, H);
const note = () => notebook(A`نريد: أن تحاولوا وحدكم`, '805', 12, [[A`اثنتا عشرة مسألة`, 'w4', K.y], [A`وحلولها معها`, 'w8', K.g], [A`في دفتر المحاضرتين`, 'w1', K.s]], 1);
const next = () => { pg(4, 8, A`الجلسة القادمة`); const u = .5 + .5 * Math.sin(B.T * .8), a = fade('806', 'w4'); alpha(a, () => { for (const [x, c, s] of [[960 - 160 - 240 * u, K.y, 1], [960 + 160 + 240 * u, K.c, -1]]) { for (let i = 0; i < 8; i++) { const h = TAU * i / 8, r0 = s > 0 ? 46 : 130, r1 = s > 0 ? 130 : 46; arrow(x + r0 * Math.cos(h), 520 + r0 * Math.sin(h), x + r1 * Math.cos(h), 520 + r1 * Math.sin(h), { c, w: 7, h: 24 }); } dot(x, 520, 28, c); } }); wr(A`نقطتان، ومجالان`, 960, 830, 108, '806', 'w10', { al: 'c' }); wr(A`حاولوا، وأخطئوا، ثمّ حاولوا مرّة أخرى`, 960, 1000, 96, '806', 'w16', { al: 'c' }); };
export const s8 = [{ n: 'done', from: '801', f: end }, { n: 'habits', from: '802', f: hab }, { n: 'note', from: '805', f: note }, { n: 'next', from: '806', f: next }];
