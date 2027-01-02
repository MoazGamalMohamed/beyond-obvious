import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.hand], [2, a.life, .2], [3, a.clocks, .2], [90, a.paper, .25], [101, a.born, .25], [102, a.heavy, .2], [103, a.short, .2], [201, b.mount, .25], [202, b.iron, .2], [203, b.scope, .2], [301, b.lines, .25], [302, b.sweep, 0], [303, b.down, .2], [304, b.got, .15], [305, b.nine, .25], [401, c.curve, .25], [402, c.shrink, .2], [403, c.again, .2], [501, c.pyr, .25], [502, c.hole, 0], [503, c.rock, .25], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
