import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.split], [2, a.needles, .2], [3, a.three, .2], [90, a.paper, .25], [101, a.compass, .25], [102, a.blob, .2], [103, a.doubt, .2], [104, a.guess, .25], [201, b.oven, .25], [202, b.slit, .2], [203, b.poles, .2], [204, b.wait8, .2], [301, b.blank, .25], [302, b.smoke, .2], [303, b.black, .2], [304, b.photos, .2], [305, b.gap, 0], [401, c.post, .25], [402, c.wrong, .2], [403, c.spin, .2], [404, c.seen, .2], [501, c.hard, .25], [502, c.body, .2], [503, c.qubit, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
