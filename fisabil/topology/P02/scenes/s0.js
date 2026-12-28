// s0.js: lines 001-005, the seven problems, the four steps of the method, two balls and one vector, how a pause is used
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, alpha, TAU, PI, rrect, group } from 'board';
import { pg, opening, steps, wr, pop, fade, term, view, ball3, arrow3, curve3, sph, linT, w } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين الثالثة والرابعة، سطرًا سطرًا`, '001', 'w7');
const way = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w4', 'w7', 'w10', 'w13'], 600, 1.05);
// ---- 003-004: one vector, two balls ----
const O = [0, 0, 0];
const tip = t => sph(PI / 2 - .55 * Math.sin(.5 * t) - .2, .55 * t);
const two = () => {
  const t = B.T, s4 = on('004', -.02), u = io(linT(at('004') - .2, at('004') + .9)); pg(4, 0, s4 ? A`نريد: كرتان، وفكرة واحدة` : A`نريد: الشيء الذي يتكرّر في كلّ المسائل`);
  const t0 = at('003', 'w7'), T = Math.max(0, t - t0), P = Array.from({ length: 90 }, (_, i) => tip(T * i / 89)), draw = (X, Y, s, a, c) => { if (a <= 0) return; const V = view(X, Y, s, .25, .3); ball3(V, O, 1, { a, grid: .6 * fade('003', 'w10'), shadow: 1, front: () => { curve3(V, P, { col: K.y, w: 5, back: .3, a: .8 * a }); arrow3(V, O, tip(T), 1, { foot: 1, w: .32, c, a }); } }); };
  const X1 = lerp(560, 1400, u); draw(X1, 610, lerp(330, 270, u), fade('003', 'w4'), K.c); if (!s4) { wr(A`طوله واحد`, 1850, 420, 110, '003', 'w8', { c: K.c }); wr(A`وطرفه على كرة`, 1850, 580, 110, '003', 'w10', { c: K.y }); term(A`متّجه الوحدة`, M`\text{unit vector}`, 1850, 800, 100, '003', 'w14', { id2: '9003', f2: 0 }); return; }
  draw(500, 610, 270, fade('004', 'w10'), K.o); wr(A`كرة الجهات`, 1400, 270, 80, '004', 'w1', { al: 'c', c: K.c }); wr(A`عزم مغناطيسيّ لذرّة`, 1400, 1000, 80, '004', 'w5', { al: 'c' }); wr(A`كرة بلوخ`, 500, 270, 80, '004', 'w10', { al: 'c', c: K.o }); wr(A`حالة كمّيّة`, 500, 1000, 80, '004', 'w13', { al: 'c' });
};
const pause = () => {
  pg(4, 0, A`نريد: أن نحلّ معًا، لا أن نتفرّج`); const t = B.T, p = pop('005', 'w1', .6), run = lin(at('005', 'w4'), at('005', 'e') + .8, t), X = 470, Y = 600; if (p > 0) group(X, Y, p, () => { ring(0, 0, 232, { c: K.d, w: 22 }); ring(0, 0, 232, { c: K.y, w: 26, a0: -PI / 2, p: 1 - run }); rrect(-86, -96, 58, 192, 12, K.y); rrect(28, -96, 58, 192, 12, K.y); });
  wr(A`بعد كلّ سؤال`, 1850, 420, 110, '005', 'w1', { c: K.s }); wr(A`أوقفوا الفيديو`, 1850, 610, 128, '005', 'w4', { c: K.y }); wr(A`وحاولوا وحدكم`, 1850, 800, 128, '005', 'w6');
};
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: way }, { n: 'two', from: '003', f: two }, { n: 'pause', from: '005', f: pause }];
