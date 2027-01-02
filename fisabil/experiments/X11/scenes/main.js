import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.weigh], [2, a.tiny, .2], [3, a.note, .2], [90, a.paper, .25], [101, a.all, .25], [102, a.two, .2], [103, a.compare, .2], [104, a.guess, .25], [201, b.arm, .25], [202, b.big, 0], [203, b.twist, .2], [204, b.hut, .2], [301, b.swing, .25], [302, b.shift, .2], [303, b.sand, .2], [304, b.dots, .2], [305, b.result, 0], [401, c.core, .25], [402, c.tons, .2], [403, c.slip, .2], [404, c.close, .2], [501, c.people, .25], [502, c.grace, .2], [503, c.planets, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
