import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.burst], [2, a.both, .2], [3, a.trip, .2], [90, a.paper, .25], [101, a.bounce, .25], [102, a.rows, .2], [103, a.broglie, .2], [104, a.guess, .25], [201, b.gun, .25], [202, b.sweep, .2], [203, b.crash, .2], [204, b.heat, .2], [301, b.v40, .25], [302, b.v48, 0], [303, b.v54, 0], [304, b.v68, 0], [305, b.calc, .2], [401, c.oxford, .25], [402, c.beams, .2], [403, c.rings, .2], [404, c.family, .2], [501, c.scale, .25], [502, c.micro, .2], [503, c.chip, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
