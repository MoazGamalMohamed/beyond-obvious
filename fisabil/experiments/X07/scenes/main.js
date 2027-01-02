import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.bounce], [2, a.swallow], [3, a.why, .2], [90, a.paper, .25], [101, a.ramp, .25], [102, a.stairs, .2], [103, a.bohr, .2], [104, a.guess, .25], [201, b.glass, .25], [202, b.wire, 0], [203, b.volt, .25], [204, b.sill, 0], [301, b.rise, .25], [302, b.drop, 0], [303, b.twice, 0], [304, b.steps, .2], [305, b.ladder, .2], [401, c.wrong, .25], [402, c.spectrum, .2], [403, c.same, .2], [404, c.cry, .25], [501, c.above, .25], [502, c.coat, 0], [503, c.colours, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
