import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.grain1], [2, a.device, .2], [3, a.young, .2], [90, a.paper, .25], [101, a.pairs, .25], [102, a.light, .2], [103, a.xray, .2], [104, a.guess, .25], [201, b.table, .25], [202, b.path, .2], [203, b.sum, .2], [204, b.turn, .2], [301, b.first, .25], [302, b.next2, 0], [303, b.dist, .2], [304, b.corner, .2], [305, b.kinds, .2], [401, c.swap, .25], [402, c.vanish, .2], [403, c.six, .2], [404, c.chess, .25], [501, c.helix, .25], [502, c.key, .2], [503, c.mars, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
