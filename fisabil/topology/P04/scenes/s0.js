// s0.js: lines 001-005, the seven problems, the four steps of the method, three surfaces and one row, how a pause is used
import * as B from 'board'; import { K, M, A, put, q, at, on, ss, lin, cl, lerp, line, arrow, dot, ring, alpha, TAU, PI, num, rrect } from 'board';
import { pg, opening, steps, pausePage, wr, pop, fade, view, football, ball3, curve3, sph, ant, curvMap, row2, linT, w } from './kit.js';
const open = () => opening(A`سبع مسائل من المحاضرتين السابعة والثامنة، سطرًا سطرًا`, '001', 'w7');
const way = () => steps(A`نريد: طريقة واحدة لكلّ مسألة`, '002', ['w1', 'w7', 'w10', 'w13'], 600, 1.05);
// ---- 003: three surfaces ----
const three = () => {
  const t = B.T; pg(4, 0, A`نريد: الانحناء على ثلاثة أسطح`); alpha(fade('003', 'w2'), () => { football(view(1560, 520, 215, t * .3, .3)); put(A`كرة القدم`, 1560, 880, 100, { al: 'c' }); });
  alpha(fade('003', 'w10'), () => { const V = view(960, 520, 215, t * .1, .75); ball3(V, [0, 0, 0], 1, { skin: ['#9fd8e8', '#1f5f78'] }); curve3(V, Array.from({ length: 61 }, (_, i) => sph(.5, i / 60 * TAU)), { col: K.o, w: 8, c0: [0, 0, 0] }); const p = V.p(sph(.5, -t * .5 - 1)); ant(p[0], p[1], .9, .2, t * .5); put(A`الأرض`, 960, 880, 100, { al: 'c', c: K.c }); });
  alpha(fade('003', 'w13'), () => { curvMap(360, 520, 400, -1, { max: .5 }); put(A`صفحة الزخم`, 360, 880, 100, { al: 'c', c: K.g }); });
};
// ---- 004: a row, and one number that stays ----
const rows = () => {
  const t = B.T; pg(4, 0, A`نريد: عددًا لا يتغيّر`); const k = i => i % 2 ? .75 + .22 * Math.sin(t * .8 + i) : .35 + .16 * Math.sin(t * 1.1 + i * 2); alpha(fade('004', 'w4'), () => { const X = row2(180, 173, 10, 430, 42, k); if (on('004', 'w7')) for (let j = 0; j < 5; j++) rrect(X[2 * j] - 62, 340, 297, 180, 26, null, { s: K.d, w: 5 }); });
  wr(A`ذرّتان في كلّ خليّة`, 1850, 660, 104, '004', 'w4', { c: K.c }); wr(A`كلّ جسر يتغيّر`, 1850, 830, 104, '004', 'w16'); wr(A`والعدد لا يتغيّر`, 1850, 990, 112, '004', 'w13', { c: K.y }); { const p = pop('004', 'w13', .5); if (p > 0) num(1, 480, 960, 330 * p, { al: 'c', c: K.y }); }
};
export const s0 = [{ n: 'open', from: '001', f: open }, { n: 'way', from: '002', f: way }, { n: 'three', from: '003', f: three }, { n: 'rows', from: '004', f: rows }, { n: 'pause', from: '005', f: () => pausePage(A`نريد: أن نحلّ معًا، لا أن نتفرّج`, '005', ['w1', 'w4', 'w6']) }];
