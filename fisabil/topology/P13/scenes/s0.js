// s0.js: lines 001-005, the seven problems, the four steps of the method, a pair and a junction, a tank that boils, how a pause is used
import * as B from 'board'; import { K, M, A, put, on, alpha } from 'board';
import { pg, opening, steps, pausePage, fade, duo, electron, tankOf, dots2, junction, mixed, braidOf } from './kit.js';
const open = () => opening(A`سبع مسائل من زوج كوبر إلى الحالة السحريّة`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const col = (id, L) => L.forEach(([m, c], i) => put(m, 1850, 420 + 185 * i, 104, { c: [K.y, K.c, K.o, K.g][i], a: fade(id, c) }));
const first = () => { pg(4, 0, A`نريد: ما يفعله إلكترون أو اثنان`); if (on('003', 'w18')) junction('pairs'); else if (on('003', 'w14')) dots2(.5, -.3); else if (on('003', 'w8')) mixed(620, 620, 150, .5, {}); else alpha(fade('003', 'w2'), () => duo(620, 620, 100, {})); col('003', [[A`متى يصيران زوجًا؟`, 'w5'], [A`إلكترون بلا شريك`, 'w9'], [A`نقطتان كمّيّتان`, 'w15'], [A`وصلة تعدّ`, 'w18']]); };
const last = () => { pg(4, 0, A`نريد: ما يفعله التبادل`); if (on('004', 'w14')) braidOf([2, 1, 2], 1, 380, 880, 160, 500); else alpha(fade('004', 'w5'), () => tankOf(620, 640, 1, .62, { boil: fade('004', 'w8') })); col('004', [[A`إشارة ناقص`, 'w5'], [A`خزّان يتبخّر`, 'w8'], [A`أقصر ضفيرة`, 'w16'], [A`حالات ننقّيها`, 'w18']]); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
