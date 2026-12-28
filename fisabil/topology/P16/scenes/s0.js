// s0.js: lines 001-005, the seven problems, the four steps of the method, two sheets, two lines, the ring, the ocean, a planet, a gap, a row, how a pause is used
import * as B from 'board'; import { K, M, A, put, on, alpha, q } from 'board';
import { pg, opening, steps, pausePage, fade, two1, lines2, ring4, water4, planet, cross6, row7, w, linT, GOLD, CY } from './kit.js';
const open = () => opening(A`سبع مسائل من نمط مواريه إلى الحالات عند الجدار`, '001', 'w10');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const col = (id, L) => L.forEach(([m, c], i) => put(m, 1850, 420 + 185 * i, 104, { c: [K.y, K.c, K.o, K.g][i], a: fade(id, c) }));
const first = () => { pg(4, 0, A`نريد: الكسور بلا مجال`); if (on('003', 'w21')) ring4({ v: 1 }); else if (on('003', 'w13')) lines2([[.6, .6, GOLD, linT(w('003', 13), w('003', 19))]]); else two1(.06 + .05 * Math.sin(B.T * .5)); col('003', [[A`أكبر نمط ممكن`, 'w6'], [A`خطّ واحد`, 'w15'], [A`جهد بعيد`, 'w21']]); };
const last = () => { pg(4, 0, A`نريد: المحيط والمغناطيس والجدار`); if (on('004', 'w16')) row7({ lab: 0 }); else if (on('004', 'w13')) cross6(70 * linT(w('004', 13), w('004', 15))); else if (on('004', 'w8')) planet(620, 620, 230, B.T * .5, -1, { wave: 1 }); else water4((B.T * .12) % 1); col('004', [[A`موجة تعبر الهادي`, 'w5'], [A`كوكب يدور بالعكس`, 'w9'], [A`مغناطيس له فجوة`, 'w13'], [A`قفز إلى اليمين فقط`, 'w17']]); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
