// s0.js: lines 001-005, the seven problems, the four steps of the method, the anomalous Hall effect and the plateau without a field, how a pause is used
import * as B from 'board'; import { K, M, A, put, line, alpha, arrow } from 'board';
import { pg, opening, steps, pausePage, fade, win, walled, UP, LOW } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين السابعة عشرة والثامنة عشرة`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const first = () => { pg(4, 0, A`نريد: تأثير هول الشاذّ`); alpha(fade('003', 'w5'), () => win(510, 620, 760, 620, { kind: 'alter', n: [0, 0, 1] })); [[A`كم السرعة إلى الجانب؟`, 'w9'], [A`كم الإزاحة؟`, 'w14'], [A`ما سببه في الحديد؟`, 'w17'], [A`أين لا يظهر؟`, 'w21']].forEach(([m, c], i) => put(m, 1850, 390 + 185 * i, 104, { c: [K.y, K.c, K.o, K.p][i], a: fade('003', c) })); };
const last = () => { pg(4, 0, A`نريد: هضبة بلا مجال`); alpha(fade('004', 'w4'), () => walled(170, 430, 820, 330)); [[A`كم طابقًا؟`, 'w7'], [A`إلى أيّ درجة نبرّد؟`, 'w10'], [A`ماذا عند الجدار؟`, 'w14']].forEach(([m, c], i) => put(m, 1850, 420 + 210 * i, 112, { c: [K.y, K.c, K.o][i], a: fade('004', c) })); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'first', from: '003', f: first }, { n: 'last', from: '004', f: last }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
