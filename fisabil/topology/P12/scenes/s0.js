// s0.js: lines 001-005, the seven problems, the four steps of the method, points and an orbit, a pion, how a pause is used
import * as B from 'board'; import { K, M, A, put, on, alpha } from 'board';
import { pg, opening, steps, pausePage, fade, point, slab, twoPhotons } from './kit.js';
const open = () => opening(A`سبع مسائل من نقطة فايل إلى البيون`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const first = () => { pg(4, 0, A`نريد: ما يحدث حول نقطة فايل`); if (on('003', 'w13')) slab(560, 640, 270, { u: B.T * .16 }); else { alpha(fade('003', 'w4'), () => point(360, 640, 170, 1)); alpha(fade('003', 'w7'), () => point(790, 640, 170, -1)); } put(A`منبع أم مصبّ؟`, 1850, 440, 108, { c: K.y, a: fade('003', 'w5') }); put(A`تنقسم نقطتين؟`, 1850, 640, 108, { c: K.c, a: fade('003', 'w10') }); put(A`مدار بوجهين`, 1850, 850, 108, { c: K.g, a: fade('003', 'w13') }); };
const last = () => { pg(4, 0, A`نريد: ما يفعله المجالان معًا`); alpha(fade('004', 'w13'), () => twoPhotons({ p: .5 + .5 * Math.sin(B.T * .8) })); [[A`نعدّ ما ينتقل`, 'w4'], [A`مقياس يخدعنا`, 'w8'], [A`كم لونًا للكواركات؟`, 'w16']].forEach(([m, c], i) => put(m, 1850, 440 + 200 * i, 104, { c: [K.y, K.o, K.p][i], a: fade('004', c) })); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
