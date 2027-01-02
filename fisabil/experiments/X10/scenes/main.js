import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.duel], [2, a.how, .2], [3, a.ten, .2], [90, a.paper, .25], [101, a.wave, .25], [102, a.grains, .2], [103, a.stone, .2], [104, a.guess, .25], [201, b.sodium, .25], [202, b.shop3, .2], [203, b.cup, .2], [204, b.hill, .2], [301, b.green, .25], [302, b.uv, 0], [303, b.ruler, 0], [304, b.slope, 0], [305, b.zero, 0], [401, c.verdict, .25], [402, c.late, .2], [403, c.nobel, .2], [404, c.photon, .2], [501, c.camera, .25], [502, c.solar, .2], [503, c.skin, .2], [601, c.final, .25], [602, c.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
