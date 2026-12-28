// s0.js: lines 001-005, the seven problems, the four steps of the method, the levels, the turning cloud and the hill, the two ways to the plateau, how a pause is used
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, cl, lerp, line, arrow, arc, dot, alpha, TAU, PI, num, rrect } from 'board';
import { pg, opening, steps, pausePage, wr, pop, fade, shelves, table, hill, loop, bar, EL } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين الحادية عشرة والثانية عشرة`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
const five = () => { const t = B.T; pg(4, 0, A`نريد: الإلكترون في المجال، ثمّ الشوائب`);
  alpha(fade('003', 'w4'), () => { shelves(1330, 470, 660, 130, 3, 7, 9, { r: 24 }); put(A`مستويات لانداو`, 1565, 810, 88, { al: 'c', c: K.y }); });
  alpha(fade('003', 'w12'), () => { table(930, 510, 210, t * .8, { atoms: 1 }); put(A`بلا مغناطيس`, 930, 860, 92, { al: 'c', c: K.o }); });
  alpha(fade('003', 'w16'), () => { hill(320, 500, 420); const f = t * .7; dot(320 + 109 * Math.cos(f), 500 - 109 * Math.sin(f), 22, EL); put(A`ثمّ الشوائب`, 320, 860, 92, { al: 'c', c: EL }); }); };
const two = () => { const t = B.T; pg(4, 0, A`نريد: هضبة هول من طريقين`); alpha(fade('004', 'w7'), () => { loop(1480, 520, 260, (t * .35) % 1); put(A`من الطاقة`, 1480, 910, 108, { al: 'c', c: K.y }); }); alpha(fade('004', 'w10'), () => { bar(550, 520, 600, 380, 2, 2, t); put(A`من الحافّة`, 550, 910, 108, { al: 'c', c: K.o }); }); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'five', from: '003', f: five }, { n: 'two', from: '004', f: two }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
