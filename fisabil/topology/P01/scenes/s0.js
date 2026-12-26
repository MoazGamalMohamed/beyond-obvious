// s0.js: lines 001-004, the seven problems, the four steps of the method, how a pause is used
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, io, cl, lerp, line, arrow, dot, ring, arc, poly, alpha, TAU, PI, num, group, back, rrect } from 'board';
import { pg, card, wr, pop, fade, tick, cross, screen, sheet, INK, PAPER, WOOD, linT, w } from './kit.js';
// ---- 001: seven cards ----
const PLACE = k => k < 4 ? [1668 - k * 472, 420] : [1432 - (k - 4) * 472, 838];
export const seven = (s, o = {}) => { for (let k = 0; k < 7; k++) { const [x, y] = PLACE(k); card(k, x, y, s(k), { hot: o.hot === k }); } };
const open = () => { pg(-1, 0, A`سبع مسائل من المحاضرتين الأولى والثانية، سطرًا سطرًا`); const t = B.T, a = w('001', 7) - .2; seven(k => 1.08 * back(lin(0, .5, t - a - k * .42))); };
// ---- 002-003: the four steps, and the three ways to doubt an answer ----
const SIGN = [A`ما نعرف`, A`ما نريد`, A`نحلّ`, A`نشكّ`];
const DO = [() => { ['R', 'd', 'λ'].forEach((_, i) => line([[-60, -46 + i * 46], [70, -46 + i * 46]], { c: '#8a6a4c', w: 9 })); for (let i = 0; i < 3; i++) dot(98, -46 + i * 46, 11, '#1f7fa3'); },
  () => { ring(0, 0, 76, { c: '#c0392b', w: 13 }); ring(0, 0, 42, { c: '#c0392b', w: 11 }); dot(0, 0, 15, '#c0392b'); },
  () => { const g = B.g; for (let i = 0; i < 3; i++) line([[-90, -34 + i * 40], [30 - i * 34, -34 + i * 40]], { c: '#8a6a4c', w: 8 }); g.save(); g.translate(20, 34); g.rotate(-.9); rrect(0, -13, 104, 26, 4, '#e0a92e'); rrect(104, -13, 20, 26, 6, '#c9543c'); poly([[0, -13], [0, 13], [-32, 0]], '#f0d9b0'); poly([[-20, -5], [-20, 5], [-32, 0]], INK); g.restore(); },
  () => { ring(-14, -12, 58, { c: INK, w: 13 }); line([[28, 32], [82, 84]], { c: INK, w: 20 }); put(M`?`, -14, 22, 104, { al: 'c', c: '#c0392b' }); }];
const way = () => {
  const s3 = on('003', -.02), yy = lerp(560, 430, io(lin(at('003') - .1, at('003') + .7, B.T))), n = s3 ? 3 : ['w3', 'w6', 'w9', 'w11'].filter(c => on('002', c)).length - 1; pg(n, 0, A`نريد: طريقة واحدة لكلّ مسألة`);
  ['w3', 'w6', 'w9', 'w11'].forEach((c, i) => { const s = pop('002', c, .5), x = 1650 - i * 460, hot = i === n; if (s <= 0) return; alpha(s3 && i < 3 ? 1 - .55 * fade('003', .02) : 1, () => group(x, yy, s, () => { sheet(0, 0, 390, 390, { s: hot ? K.y : WOOD }); group(0, -52, 1.25, DO[i]); put(SIGN[i], 0, 158, 80, { al: 'c', c: INK }); })); if (i < 3 && on('002', ['w6', 'w9', 'w11'][i])) arrow(x - 205, yy, x - 255, yy, { c: K.y, w: 8, h: 28 }); });
  if (!s3) return; const Y = 850, C = [[1560, 'w3', A`الوحدات`], [960, 'w5', A`حالة نعرف جوابها`], [360, 'w9', A`الحاسوب`]];
  C.forEach(([x, c, m], i) => { const s = pop('003', c, .5); if (s <= 0) return; group(x, Y, s, () => { if (i === 0) { rrect(-170, -42, 340, 84, 8, '#e0a92e', { s: '#8a6212', w: 5 }); for (let k = 0; k <= 16; k++) line([[-152 + k * 19, -40], [-152 + k * 19, k % 4 ? -18 : 2]], { c: '#5b3f0a', w: 4 }); } else if (i === 1) { line([[-150, 10], [150, 10]], { c: K.s, w: 7 }); dot(-120, 10, 22, K.g); tick(-120, -42, 50, 1); dot(120, 10, 22, K.o); arrow(-86, 10, 84, 10, { c: K.o, w: 7, h: 28 }); } else screen(0, -52, 210, 122, () => line(Array.from({ length: 41 }, (_, k) => [-90 + k * 4.5, -52 + 34 * Math.sin(k * .3)]), { c: K.c, w: 7 })); }); wr(m, x, Y + 160, 78, '003', c, { al: 'c', c: [K.y, K.g, K.c][i] }); });
};
// ---- 004: the pause ----
const pause = () => {
  pg(4, 0, A`نريد: أن نحلّ معًا، لا أن نتفرّج`); const t = B.T, p = pop('004', 'w4', .6), run = lin(at('004', 'w4'), at('004', 'e') + .8, t), X = 470, Y = 560; if (p > 0) group(X, Y, p, () => { ring(0, 0, 232, { c: K.d, w: 22 }); ring(0, 0, 232, { c: K.y, w: 26, a0: -PI / 2, p: 1 - run }); rrect(-86, -96, 58, 192, 12, K.y); rrect(28, -96, 58, 192, 12, K.y); });
  wr(A`أوقفوا الفيديو`, 1850, 400, 128, '004', 'w6', { c: K.y }); wr(A`وحاولوا وحدكم`, 1850, 580, 128, '004', 'w8'); wr(A`ما نحلّه بأيدينا لا ننساه`, 1850, 850, 118, '004', 'w10', { c: K.c }); const u = q('004', 'e', .8); if (u > 0) line([[1850, 896], [1850 - B.wd(A`ما نحلّه بأيدينا لا ننساه`, 118), 896]], { c: K.c, w: 6, p: u });
};
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: way }, { n: 'pause', from: '004', f: pause }];
