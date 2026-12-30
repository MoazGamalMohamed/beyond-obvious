// s0.js: lines 001-005, the seven problems, the four steps of the method, seats, the hole round an electron, rain, circles, clusters, the cube, a patch, how a pause is used
import * as B from 'board'; import { K, M, A, put, on, alpha, q } from 'board';
import { pg, opening, steps, pausePage, fade, bus, around, rain, orbit, cluster, cube, patch, w, linT } from './kit.js';
const open = () => opening(A`سبع مسائل من الحافلة المستديرة إلى الشفرة السطحيّة`, '001', 'w9');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const col = (id, L) => L.forEach(([m, c], i) => put(m, 1850, 420 + 185 * i, 104, { c: [K.y, K.c, K.o, K.g][i], a: fade(id, c) }));
const first = () => { pg(4, 0, A`نريد: السائل الذي فيه ثُلث شحنة`); if (on('003', 'w21')) orbit({ small: 1 }); else if (on('003', 'w18')) rain(); else if (on('003', 'w14')) around('g3'); else bus(620, 620, 210, 12, [0, 3, 6, 9].map(i => i + Math.floor(B.T / 1.5) % 3), {}); col('003', [[A`نعدّ الحالات`, 'w7'], [A`كم يقتربان؟`, 'w15'], [A`ماذا يخفي الضجيج؟`, 'w18'], [A`دائرة أكبر`, 'w22']]); };
const last = () => { pg(4, 0, A`نريد: الأنيونات، والشفرة التي تحفظ`); if (on('004', 'w18')) patch(620, 620, 480, 7); else if (on('004', 'w13')) cube({ bits: 1 }); else cluster(620, 620, 5, 62, { p: linT(w('004', 6), w('004', 11)) }); col('004', [[A`خمسة أشباه ثقوب`, 'w6'], [A`شفرة على مكعّب`, 'w13'], [A`كم بتًّا لبتّ واحد؟`, 'w20']]); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
