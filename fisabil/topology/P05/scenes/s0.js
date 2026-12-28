// s0.js: lines 001-005, the seven problems, the four steps of the method, the end of a row and the pump, how a pause is used
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, cl, lerp, line, arrow, dot, alpha, TAU, PI, num, rrect } from 'board';
import { pg, opening, steps, pausePage, wr, pop, fade, row2, bars, plane, way, pot, atom, w } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين التاسعة والعاشرة، سطرًا سطرًا`, '001', 'w7');
const method = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
// ---- 003: the end of a row ----
const edge = () => {
  const t = B.T; pg(4, 0, A`نريد: ما الذي يحدث عند الطرف؟`); const X = Array.from({ length: 11 }, (_, i) => 160 + i * 160); alpha(fade('003', 'w4'), () => bars(X, 480, X.map((_, i) => i % 2 ? 0 : .37 ** (i / 2) * (.92 + .08 * Math.sin(t * 2))), 270, 60)); row2(160, 160, 11, 540, 44, i => i % 2 ? .95 : .42);
  wr(A`إلى أين تمتدّ؟`, 1850, 740, 108, '003', 'w7'); wr(A`متى تتغيّر طاقتها؟`, 1000, 740, 108, '003', 'w10'); wr(A`شحنة أقلّ من شحنة الإلكترون`, 1850, 930, 112, '003', 'w13', { c: K.y });
};
// ---- 004: the pump ----
const pump = () => { const t = B.T; pg(4, 0, A`نريد: ما الذي تنقله المضخّة؟`); plane(480, 580, 260); way(480, 580, 260, s => [.75 * Math.cos(TAU * s), .75 * Math.sin(TAU * s)], (t - at('004')) * .22 % 1, K.p); alpha(fade('004', 'w1'), () => { const Y = x => 470 + 70 * Math.cos(TAU * (x - 1000 - t * 70) / 270); line(Array.from({ length: 101 }, (_, i) => [1000 + i * 8.5, Y(1000 + i * 8.5)]), { c: K.g, w: 10 }); for (let k = -2; k < 5; k++) { const x = 1000 + ((t * 70) % 270) + 270 * k; if (x > 1010 && x < 1840) dot(x, 562 - 48, 0, K.o); } for (let k = -1; k < 4; k++) { const x = 1135 + ((t * 70) % 270) + 270 * k; if (x > 1010 && x < 1840) dot(x, 540 - 28, 27, K.o); } }); wr(A`المضخّة`, 1850, 760, 120, '004', 'w1', { c: K.g }); wr(A`ثمّ نعود إلى المسألة الرابعة`, 1850, 920, 96, '004', 'w5'); };
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: method }, { n: 'edge', from: '003', f: edge }, { n: 'pump0', from: '004', f: pump }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w7']) }];
