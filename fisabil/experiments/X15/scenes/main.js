import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.secret], [2, a.three, .2], [3, a.found, .2], [90, a.paper, .25], [101, a.weigh, .25], [102, a.swap, .2], [103, a.howmany, .2], [201, b.train, .25], [202, b.fire, .2], [203, b.plate, .2], [301, b.stairs, .25], [302, b.number, 0], [303, b.order, .2], [304, b.linep, .25], [305, b.gap, 0], [401, c.letter, .25], [402, c.war, .25], [403, c.fill, .25], [501, c.bones, .25], [502, c.gold, .2], [503, c.mars, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
