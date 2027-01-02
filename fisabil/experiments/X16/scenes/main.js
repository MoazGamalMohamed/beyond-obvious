import { film } from 'film'; import { S, E, DUR } from './clock.js'; import * as a from './a.js'; import * as b from './b.js'; import * as c from './c.js'; import * as d from './d.js';
const gap = (i, j, k = .5) => E(i) + (S(j) - E(i)) * k;
const L = [[1, a.shake], [2, a.crash, .2], [3, a.ears, .2], [90, a.paper, .25], [101, a.bend, .25], [102, a.stretch, .2], [103, a.tiny, .2], [201, b.ruler, .25], [202, b.laser, .2], [203, b.hang, .2], [204, b.two, .2], [301, c.both, .25], [302, c.over, .2], [303, c.theory, 0], [304, c.hear, .2], [305, c.chirp, .25], [401, d.masses, .25], [402, d.missing, 0], [403, d.waves, .2], [404, d.proton, .2], [501, d.many, .25], [502, d.gold, .2], [503, d.ring, .2], [601, d.final, .25], [602, d.next, .25]];
const SH = L.map(([i, f, d], k) => [k ? gap(L[k - 1][0], i, S(i) - E(L[k - 1][0]) > 2 ? .9 : .5) : 0, f, d ?? 0]);
export const { dur, shots, cover, ready, init, frame } = film(SH, DUR, a.cover);
