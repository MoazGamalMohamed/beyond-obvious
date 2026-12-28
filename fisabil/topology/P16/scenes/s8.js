// s8.js: lines 801-806, what the seven solutions have in common (three habits), and the end of the sessions
import * as B from 'board'; import { K, M, A, put, line, TAU } from 'board';
import { pg, wr, fade, done, habits, notebook, INK } from './kit.js';
const H = [['802', A`نغيّر شيئًا واحدًا`, () => put(M`\theta,\;\;\varphi,\;\;f`, 0, 26, 96, { al: 'c', c: INK }), [[A`الزاوية، ثمّ المجال`, 0, 'w9', K.y], [A`ودوران الكوكب`, 1, 'w13', K.c]]],
  ['803', A`أين تنقلب الإشارة؟`, () => put(M`+\;\big|\;-`, 0, 26, 120, { al: 'c', c: '#c4470f' }), [[A`عند خطّ الاستواء`, 0, 'w9', K.y], [A`وفي سائل الثُلثين`, 1, 'w15', K.c]]],
  ['804', A`الداخل يحدّد الحافّة`, () => line(Array.from({ length: 81 }, (_, i) => { const k = i / 80 * TAU; return [-14 + 62 * (.5 * Math.cos(k) + Math.cos(2 * k)), 62 * (.5 * Math.sin(k) + Math.sin(2 * k))]; }), { c: '#0b7fa5', w: 10 }), [[A`منحنى يعدّ حالات الجدار`, 0, 'w8', K.y], [A`وجانبان يحدّدان الموجات`, 1, 'w13', K.c]]]];
const end = () => done(A`سبع مسائل، وثلاث عادات`, '801'), hab = () => habits(A`ثلاث عادات نأخذها معنا`, H);
const note = () => notebook(A`نريد: أن تحاولوا وحدكم`, '805', 15, [[A`خمس عشرة مسألة`, 'w4', K.y], [A`وحلولها معها`, 'w8', K.g], [A`في دفتر المحاضرتين`, 'w1', K.s]], 1);
const last = () => { pg(4, 8, A`آخر جلسة`); wr(A`خذوا ورقة من المحاضرة {m|32}`, 1850, 400, 108, '806', 'w4', { c: K.y }); [[A`ما نعرف`, 'w13'], [A`ما نريد`, 'w15'], [A`نحلّ`, 'w18'], [A`نشكّ`, 'w20']].forEach(([t, c], i) => { const x = 1640 - 455 * i, a = fade('806', c); B.alpha(a, () => { B.rrect(x - 195, 500, 390, 230, 26, '#f3e9d0', { s: '#c9b98d', w: 6 }); put(t, x, 655, 110, { al: 'c', c: ['#0b5fa5', '#c4470f', '#17845a', '#7a4fa3'][i] }); }); }); wr(A`شكرًا لكم`, 960, 930, 150, '806', 'w21', { al: 'c', c: K.w }); };
export const s8 = [{ n: 'done', from: '801', f: end }, { n: 'habits', from: '802', f: hab }, { n: 'note', from: '805', f: note }, { n: 'last', from: '806', f: last }];
