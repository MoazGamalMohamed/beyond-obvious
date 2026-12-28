// s0.js: lines 001-005, the seven problems, the four steps of the method, sheets and a crystal, how a pause is used
import * as B from 'board'; import { K, M, A, put, on, alpha } from 'board';
import { pg, opening, steps, pausePage, fade, plate, cube8 } from './kit.js';
const open = () => opening(A`سبع مسائل من الصفيحة إلى البلّورة`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const first = () => { pg(4, 0, A`نريد: ما يحدث على حافّة الصفيحة`); alpha(fade('003', 'w1'), () => plate(120, 400, 860, 460, B.T * .05, { r: 19 })); put(A`شارعان لا يزولان؟`, 1850, 440, 108, { c: K.y, a: fade('003', 'w6') }); put(A`فجوة بينهما؟`, 1850, 640, 108, { c: K.c, a: fade('003', 'w11') }); put(M`0+0=1\,?`, 1850, 850, 132, { al: 'r', c: K.o, a: fade('003', 'w16') }); };
const last = () => { pg(4, 0, A`نريد: ما يحدث في البلّورة كلّها`); alpha(fade('004', 'w4'), () => cube8(540, 660, 190, [1, -1, -1, -1, -1, -1, -1, -1], { az: -.5 + .2 * Math.sin(B.T * .5) })); [[A`إشارات ثمانٍ`, 'w5'], [A`كفاف فيرمي`, 'w7'], [A`المقاومة`, 'w9'], [A`نجمة`, 'w16']].forEach(([m, c], i) => put(m, 1850, 390 + 180 * i, 108, { c: [K.y, K.o, K.c, K.p][i], a: fade('004', c) })); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
