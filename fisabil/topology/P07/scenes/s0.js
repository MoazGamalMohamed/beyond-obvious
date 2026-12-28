// s0.js: lines 001-005, the seven problems, the four steps of the method, the crystal and its number, the butterfly and the two layers, how a pause is used
import * as B from 'board'; import { K, M, A, put, on, arrow, alpha } from 'board';
import { pg, opening, steps, pausePage, fade, crystal, ladder, fly, layers } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين الثالثة عشرة والرابعة عشرة`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const first = () => { pg(4, 0, A`نريد: عدد تشيرن في البلّورة`); alpha(fade('003', 'w7'), () => crystal(150, 330, 130, 6, 4, B.T * .35)); [[A`كم تيّارًا يعطي؟`, 'w10'], [A`متى يكون صفرًا؟`, 'w13'], [A`متى يتغيّر؟`, 'w16']].forEach(([m, c], i) => put(m, 1850, 420 + 210 * i, 118, { c: [K.y, K.c, K.o][i], a: fade('003', c) })); };
const last = () => { pg(4, 0, A`نريد: البلّورة في المجال المغناطيسيّ`); alpha(fade('004', 'w9'), () => { fly(1010, 260, 820, 520); put(A`صفوف من الفراشة`, 1420, 930, 108, { al: 'c', c: K.y }); }); alpha(fade('004', 'w13'), () => { layers(490, 520, 260, 26, .1); put(A`ثمّ المختبر`, 490, 930, 108, { al: 'c', c: K.o }); }); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
