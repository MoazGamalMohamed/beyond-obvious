import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.dance], [2, a.years, .2], [3, a.atoms, .2], [90, a.paper, .25], [101, a.doubt, .25], [102, a.hits, .2], [103, a.double, .2], [201, b.gum, .25], [202, b.spin, .2], [203, b.scope, .2], [301, b.route, .25], [302, b.ask, .2], [303, b.law, .2], [304, b.target, .25], [401, c.air, .25], [402, c.layers, .2], [403, c.count, .2], [404, c.ostwald, .2], [501, c.blood, .25], [502, c.laser, .2], [503, c.money, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
