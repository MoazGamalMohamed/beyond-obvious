// s0.js: lines 001-005, the seven problems, the four steps of the method, time reversal and the sandwich, how a pause is used
import * as B from 'board'; import { K, M, A, put, alpha } from 'board';
import { pg, opening, steps, pausePage, fade, plate, sandwich, view } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين التاسعة عشرة والعشرين`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const first = () => { pg(4, 0, A`نريد: ما يفعله عكس الزمن`); alpha(fade('003', 'w1'), () => plate(120, 400, 860, 460, B.T * .05, { r: 19 })); [[A`متى تأتي الطاقات أزواجًا؟`, 'w8'], [A`أيّ حدّ مسموح؟`, 'w12'], [A`ماذا يفعل المغناطيس؟`, 'w16'], [A`الزوجيّ والفرديّ`, 'w20']].forEach(([m, c], i) => put(m, 1850, 390 + 185 * i, 96, { c: [K.y, K.c, K.r, K.p][i], a: fade('003', c) })); };
const last = () => { pg(4, 0, A`نريد: شطيرة الزئبق`); sandwich(view(560, 640, 150, .5, .5, .01), 5, 2.6, .5, .75, { street: 1, u: B.T * .12, lift: .5, a: fade('004', 'w4') }); [[A`أين تنغلق الفجوة؟`, 'w6'], [A`كم عرض الشريط؟`, 'w9'], [A`ماذا بين السلكين؟`, 'w14']].forEach(([m, c], i) => put(m, 1850, 420 + 210 * i, 108, { c: [K.y, K.c, K.o][i], a: fade('004', c) })); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
