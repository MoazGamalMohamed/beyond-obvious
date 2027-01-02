import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.seat], [2, a.around, .2], [3, a.why, .2], [90, a.paper, .25], [101, a.fast, .25], [102, a.high, .2], [103, a.pull, .2], [104, a.east, .25], [105, a.west, 0], [106, a.guess, .25], [201, b.inside, .25], [202, b.tiny, .2], [203, b.money, .2], [204, b.routes, .25], [301, b.home, .25], [302, b.eastM, .25], [303, b.westM, 0], [304, b.theory, 0], [305, b.drift, .2], [306, b.again, .2], [401, c.gps, .25], [402, c.daily, .2], [403, c.wrong, .2], [404, c.tune, .2], [501, c.lift, .25], [502, c.body, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, i === 90 ? .5 : i === 101 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
